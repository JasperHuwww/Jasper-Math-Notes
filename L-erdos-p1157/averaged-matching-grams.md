# Local Gram tests for arbitrary matching laws over a base

[PROOF, provisional, independent audit wanted] This requires no eight-coordinate gap, common letter profile, or dense count on the internal Latin tables. It uses [one part counting (C)](one-part-counting.md) on the base, and a comparison with independent one-coordinate transitions. Only the latter comparison uses randomness in the application. In particular the laws in [independent internal tables](independent-internal-tables.md) can vary **from cell to cell** under the tests below.

## 1. Statement

Use a partial Latin base of order $m\to\infty$ with matchings $H_s$. Use uniform probability throughout, including on holes. Assume the diagonal cut estimate
$$
 \mathbb E_{s,i,j} f(i,j)\,g(H_s^{-1}j,j)\,h(i,H_s i)\,
                    k(H_s^{-1}j,H_s i)=o(1)
                  \quad\text{if}\quad \|f\|_{\rm cut}=o(1)          \tag{1}
$$
for real unit-bounded arrays, with normalized cut norm. Undefined moves have value zero. The test on the first input is on the full grid. All sequential assumptions apply also on subsequences. For example base (H) suffices by the box Cauchy argument of [one-step signs](one-step-signs.md). An independent coincidence bound is unnecessary.

At each occupied $e=(i,j)$ take a possibly partial Latin block of order $r$, with actual matchings $K_t^e$, in the construction of [matching profiles §1](matching-profiles.md). Order $r$ may vary with $m$. Let $M_{ijt}$ be any prescribed nonnegative doubly substochastic matrices on the two internal vertex sets, acting from column functions to row functions. Use zero matrices on holes. Let $W$ denote the actual rectangle operator. In $\mathcal V$ make the same base moves at common $s$ and average over common $t$, replacing every internal pullback by $M_{ijt}$ and every inverse pullback by $M_{ijt}^*$. Use their **product** also at repetitions. Suppose
$$
      \sup_{|X|,|Y|\le1}|\langle X,(W-\mathcal V)Y\rangle|=o(1).   \tag{2}
$$

Form at every base row its local positive operator
$$
                        A_i=\mathbb E_{j,t} M_{ijt} M_{ijt}^* .
$$
Let $\lambda_k$ be eigenvalues in decreasing order, padded with zero. Assume
$$
                \lim_{k\to\infty}\limsup_m\mathbb E_i
                                  \lambda_{k+1}(A_i)=0.            \tag{3}
$$
Alternatively use the transpose condition at the columns, or the split variant in §4.

Then the lifted partial table satisfies (H). Every mark of density at least a fixed $\kappa>0$ among the $(mr)^2$ possible cells, supported on occupied cells, contains $\Omega((mr)^3)$ ordered boxes with four distinct triples on exactly seven vertices.

In particular, for $\log r=o(m^2)$ draw the possibly partial Latin tables independently with **any** laws at the base cells. Use $M_{ijt}=\mathbb E[(K_t^{ij})^*]$, where the star on a matching denotes pullback. If (3) holds the conclusions hold with probability tending to one, simultaneously for arbitrary marks after sampling. There is no common distribution hypothesis on the matching matrices. See §5.

## 2. Common finite-dimensional approximations at the two ends

Fix $k$ and choose $P_i$ the projection on at most $k$ leading directions of $A_i$. At each $j$ choose $Q_j$ of rank at most $l$ on the leading directions of
$$
                C_j=\mathbb E_{i,t} M_{ijt}^* P_i M_{ijt}.
$$
The trace is at most $k$. Replace $M$ by $\widetilde M=P_i M Q_j$ and the inverse by its adjoint in any desired slots of $\mathcal V$. In a pairing against $|X|,|Y|\le1$ the price per slot is at most
$$
       \big(\mathbb E_i\lambda_{k+1}(A_i)\big)^{1/2}
                             +\sqrt{k/(l+1)} .                     \tag{4}
$$
To see this, fix $s,t$ before applying Cauchy. Every base move in another slot is a partial permutation with contraction on the internal variables. In a forward slot for $(1-P_i)M$, take the adjoint of this factor on the source test $X$. All other factors can be put on $Y$ with norm at most one. After Cauchy in $s,t$, the squared cost is bounded by the quadratic form on $X$ of the direct sum in $i$ of $(1-P_i)A_i(1-P_i)$ on this slot, identity elsewhere. Indeed as $s$ varies the columns $H_s i$ run once through the occupied row. The squared section norm of $X$ at each $i$ is at most one. For $P_i M(1-Q_j)$ put this factor on $Y$ instead. Now average at a fixed column to use $(1-Q_j)C_j(1-Q_j)$, of norm at most $k/(l+1)$. Inverse slots exchange the two roles. These estimates apply while telescoping because all replacements are contractions. They use the unit bounds only on the original input pair.

## 3. Reduction to the base counting form

Let $X=B_f$ and $Y=B_g$ be rectangle products, with real $|f|,|g|\le1$ on the full grid and $b(f)=\mathbb E B_f=o(1)$. In particular the full cut norm of $f$ tends to zero by two Cauchy inequalities. We show $\langle X,\mathcal V Y\rangle=o(1)$.

Use (4) only on the slots of the first row and first column of $X$, at base positions $i,j$. Their target columns and rows have base indices $H_s i,H_s^{-1}j$. Fix $t$ and the **other** full source row and column. The two remaining unprojected transition probabilities on those other slots are nonnegative, depend on $s$ and the fixed data only, and sum over those target coordinates to at most one for each $s$. To avoid a loss from summing over these last coordinates, sample a whole list of them, one pair for each $s$, using these probabilities with an extra cemetery value. A cemetery value makes the term zero. Keep the two first internal target coordinates free.

Expand the two compressed matrices in the real orthonormal bases of $P_i,Q_j$, with fixed index ranges padded by zeros. Each of at most $(kl)^2$ terms has two scalar coefficients of modulus at most one, depending only on its matched base edge and $t$. The internal source and target integrals separate. In particular the source integral $F(i,j)$ depends on the frozen source row and column but is **independent of $s$**. It is unit bounded with normalized cut norm $o(1)$ uniformly in the frozen variables and the basis indices. Indeed we integrate $f((i,x),(j,y))$ times a test on $(i,x)$ and a test on $(j,y)$, up to a fixed factor of modulus at most one. The tests are bounded by the chosen basis functions of $x$ or $y$ at the corresponding base vertices. Truncating them at height $K$ costs at most $2/K$ by their section $L^2$ norms, their $L^1$ bounds and independence of the variables. The rest costs at most $4K^2\|f\|_{\rm cut}$ against any real cut test on the base.

Write $i'=H_s^{-1}j,\ j'=H_s i$. The target integral has the form
$$
   c_s\,\mathbb E_{x',y'} g((i',x'),(j',y'))\,
              a_s(i',x') b_s(j',y') ,
$$
where $|c_s|\le1$ and the last two functions have section $L^2$ norms at most one. The other two corners of $B_g$ only supply **separate** functions, since the opposite target row and column were sampled for each $s$ already. Sample independently one $x'_{u}$ at each base row $u$ and one $y'_v$ at each base column $v$, uniformly and **the same for all $s$**. Before doing so truncate $a_s,b_s$ at height $K$ with error at most $2/K$ as above. The new opposite diagonal test
$$
                   k_0(u,v)=g((u,x'_u),(v,y'_v))
$$
is fixed across $s$. All remaining factors depend on $s,i'$ or $s,j'$ alone, including the two matrix coefficients. Absorb them into the tests on $(i',j)$ and $(i,j')$, respectively, since either cell specifies $s$. The letter factor $c_s$ is absorbed in either test. By (1) the contribution for fixed samples is $o_K(1)$ uniformly, at fixed ranks $k,l$. Integrate over the samples. Thus every term tends to zero after $K\to\infty$ at fixed ranks. Finally take $k$ large in (3), then $l$ sufficiently large relative to $k$ in (4), to make the original error arbitrarily small.

By (2) we have the same conclusion for $W$. This suffices directly for the lifted (C) via the box Cauchy inequality. It also implies (H) by [one-step signs, Theorem B](one-step-signs.md), taking $g=f$ on balanced signs. Apply [one part counting](one-part-counting.md), with the original mark zero on holes. For partial squares a prescribed diagonal cell and second row have at most one completion, and the final square sum in that proof still holds by summing only over defined letters at each row. Repeated rows cost at most $(mr)^2$. To check the coincidences, put independent random signs on the **base letters**, test (1) with these signs on the two diagonals, zero on holes, and ones at the two other positions. The expected fourth box norm of the sign array is $O(1/m)$ because a repeated letter in an independent rectangle costs $O(1/m)$ by Latin uniqueness. Its cut norm thus tends to zero in probability. Equation (1) gives a vanishing expected count in full normalization. This expectation is exactly the mass of boxes with both diagonals occupied and of the same letter. Each costs at most $r^3$ lifts. Thus the remaining boxes have exactly seven vertices.

## 4. Variants of the local test

We can split the triples $(i,j,t)$ arbitrarily into two disjoint classes. Apply (3) just to the first, with zeros elsewhere, and the column version of (3) to the second. Use (4) on each piece, with the original other slots left alone in each telescoping step. For precision, the sum of the two separately compressed factors need not be a contraction but has norm at most two at every fixed edge and letter. Thus for the two slots used in §3 the cost is at most three times the sum of the two per-slot bounds. Then expand into the four choices of classes, including each class indicator with its own matched coefficient. No spectral compatibility between the two approximations is required.

In (3) one may instead ask that some projections $P_i$ of rank at most $k$ give vanishing iterated upper limit of
$$
          \mathbb E_i\sup_{|v|\le1}
                \langle (1-P_i)v,A_i(1-P_i)v\rangle .
$$
Indeed in §2 one can fix the other coordinates of $X$ for this first estimate. The second projection estimate still uses the trace. Both variants apply simultaneously.

As another consequence, take $r=1$ and the actual partial matching kernel, so (2) is exact and (3) automatic. We recover that (1) implies (H) on partial Latin squares. In this application the essential line of §3 is that the two remaining corners of the target test are allowed to depend on $s$ separately. For the reverse implication the normalized box mean of a bounded array is bounded by four times its cut norm by freezing the second row and column. The box Cauchy test then gives (1) from (H).

## 5. Verifying (2) in the independent model

The comparison here is with the **cell-specific** expectation. Use [block moments §1](block-moments.md) as in [independent internal tables §3](independent-internal-tables.md). We give the details to check the scope. Restrict on both sides to distinct base rows and distinct base columns, costing $O(1/m)$ in bounded pairings of either operator by their marginal bounds. Skip moves using a base block twice. At a fixed eligible source each such move imposes one of four values of $s$ by Latin uniqueness. The same holds in reverse. This costs $O(1/m)$ more.

Telescope the four tensor factors on the remaining moves. In each term one factor is the actual matching pullback minus its matrix mean or the adjoint difference. Colour occupied base cells independently and uniformly in four colours. The operator is $4^4$ times its average with the ordered colours prescribed. Condition on colours and all samples outside the colour of the distinguished factor. Group source and target by the base source and target of this one slot. Their pair specifies a single base block and at most one base letter. Hence the resulting matrix of blocks, divided by two, has independent centred blocks of norm at most $1/m$. For the norm bound fix $t$ first. The other base indices move by a partial permutation with internal contractions. Then average over $t$. The sum of domain dimensions is at most $(mr)^4$. No independence across different $t$ in one sample is used.

The moment bound of block moments (2) and Jensen over the auxiliary colours give the exponential tail there with changed constants, for each fixed norm tolerance, since $\log r=o(m^2)$. Sum the four errors and restore the omitted positions in bounded pairings. This gives (2) on events of probability tending to one with deterministic error tending to zero. The result on each such event is simultaneous over all marks, by the sequential argument. Conditions (1),(3) are on the original base and prescribed laws only.

## 6. Examples and a deterministic reference check

* Uniform integrability of the densities $r M_{ijt}(x,y)$ under uniform $(i,j,t,x,y)$ suffices **in place of** (3). Truncate the densities at $K$ and discard the whole tail in the product of four transitions. In a bounded pairing the cost is at most four times the mean discarded mass, by substochasticity and the uniform marginal on each active base edge before imposing other slots. For the truncated operator, $\operatorname{tr} A_i\le K$ everywhere, so at each fixed $K$ the proof in §§2–3 applies. Then let $K$ increase. In particular at every block one can start with an arbitrary Latin table and randomize the output independently by an arbitrary permutation law with each one-symbol image probability at most $C/r$, or satisfying the stated integrability test on average. A prescribed bounded number of classes with comparable sizes may be preserved, with the classes, orderings and laws varying by block.

* As a separate sufficient test, if for each $\epsilon>0$ the mean over $i,j,t$ of the squared $(k+1)$-st singular value of $M_{ijt}$ is below $\epsilon$ for large enough fixed $k$, (3) follows. Truncate the singular decomposition in each matrix. The leading part of $A_i$ has trace at most $k$, and the positive residual has operator norm bounded by the conditional mean of those squared singular values. Thus one may first use this $k$ and then a common larger cutoff in (3). No pointwise bound on a matching probability is needed here.

* There are sparse examples where the preceding test of individual matrices fails. Take $r=q_0^2$ for a prime $q_0\to\infty$ and a vector space of dimension two over that prime field. In the block at $(i,j)$ use $y-x-z_{ij}$ with independent shifts uniform on a line $L_{ij}$ through zero. Choose the lines so at every $i$ the maximum fraction of columns assigned any one line tends to zero, with the full denominator. Each $M_{ijt}$ has $q_0$ singular values one. Yet on a nonconstant Fourier mode $A_i$ has eigenvalue at most the maximum fraction, since at most one line is annihilated. The example works also in a split as in §4, where on one half of a board lines spread only at rows and on the other only at columns.

There is a related deterministic use on [matching profiles §4](matching-profiles.md) and [column actions §4](column-actions.md). For their internal reference $U$ put
$$
              A=\mathbb E_{s,t} d_s^4 M_{st} M_{st}^* ,
$$
with $d_s=1$ for a complete base. If the eigenvalues after bounded rank tend uniformly to zero in the iterated sense of (3), then matching profiles (3) holds without an internal count. Indeed by Jensen on the internal product leave only the slot mapping an input row to an output column in the norm of $U B_f$. This gives the quadratic form of $A$ in that input slot, with identity elsewhere. The reduced Gram of $B_f$ in this slot has trace at most one and Hilbert-Schmidt norm at most $\sqrt{b(f)}$. To see this, pair two rows $x,x'$ and hold the other row $X$ fixed. The two column integrals multiply to
$$
              \left|\mathbb E_y f(x,y)\overline{f(x',y)}
                                      |f(X,y)|^2\right|^2 .
$$
The average over $x,x'$ is at most $b(f)$ by expanding in $y,y'$ and bounding the two nonnegative weights by one. The Gram entries have modulus at most one. Hence the squared Hilbert-Schmidt norm is at most $b(f)$. Cutting the spectrum of $A$ at rank $k$ gives the explicit estimate
$$
              \|U B_f\|_2^2\le \sqrt{k b(f)}+\lambda_{k+1}(A).      \tag{5}
$$
This suffices by the sequential version of the reference test. The opposite side works as well. If the density tails are uniformly integrable, direct truncation as above gives the same qualitative conclusion by controlling the bounded test and its squared norm. This use only assumes the reference comparison of the cited notes. The hypotheses on the original base and the local Gram tests in §§1–5 are separate.

# A8. Opposite matching and the quarter certificate

Audit of [matching quarter](../../ramsey/matching-quarter.md), [completed arms](../../ramsey/completed-arms.md), and the cited interfaces, 2026-12-29. **The continuous certificate passes independently. The implication from the probability and counting inputs passes the checks below. The entire chain from a finite Latin host remains conditional in this audit.** In particular one needs the half regime, subcubic count and vanishing occupied sign. This is about deleting occurrences in the original host. The result uses the scale $v_*=n/(1+N/n^2)$.

## 1. Completing the atom

Assume [arm symmetry (3), (4), (10)](../../arm-symmetry.md) with a random coupling retained, and the absence of a *row-mean* atom at $m=1$. Fix one lift $(d,\rho,x,b)$. Draw an independent second pair $(p,s)$ from the very same $\rho$. The two identities $u(x,s)=u(p,b)$ and $w_*(s)=v_d(p)$ identify the law of $(w_x,w_*)$ under uniform $s$ with the $(1-v_d)$-tilt of the law of $(v_b,v_d)$ under uniform $p$. Divide by $1-C$ on $C<1$ by monotone truncation. This gives a submeasure $J_x^0$ of an actual probability with both marginals $P$. The difference of its first marginal from $P$ is nonnegative in the order $P-(J_x^0)_1$. It must all go to $C=1$. This proves existence, uniqueness and measurability of the stated completion. Passing from lifted rows to uniform rows is legitimate precisely because $(1-m)\mu$ and $\mu$ are equivalent. A positive atom of the column law at one is allowed.

Under uniform $x$ the mean of $J_x^0$ is $P\otimes P|_{C<1}$ by Fubini, hence the completed average is $P\otimes P$. Apply (10) to the truncated quotient $(f(t)-f(1))/(1-t)$ with value zero at one. The product weights bound the integrands by a constant depending on $\|f\|_\infty$, even at an atom. Equal marginals cancel the terms without a cross. Thus $E_x Bf(C)=E_x Cf(B)$ for the conditional pair $(B,C)$. Full exchangeability is unnecessary.

In particular $E_x BC=-m$ and $E_x B|C|=E_x C|B|=-g$. With $U=\int |t|\,dP$ and $A=E_x|BC|$, the nonnegative same-sign masses give $A-m\ge 2|g|$, and $|m|\le A$. Also $g=E_x B(1-|C|)$ gives $|g|\le\min(1-U,U-A)$. The average of $A$ is $U^2$. Under the lifted law the two label coordinates are independent uniform after forgetting the row. Therefore
$$
 \int(1-m)A=\int(U+g)^2,\qquad \int(mA+g^2)=0 .
$$
These are exactly the four cancellations in (9), including $\int g=\int m=0$. No unweighted assertion about the lift was substituted for the uniform average.

For finite-to-limit transfer, the cutoff implication uses [arm caps (4)](../../ramsey/arm-caps.md) only on the aggregate row-pair distribution. Continuous upper cutoffs tending to the indicator of one have limiting averages tending to zero. Nonnegativity and bounded convergence then exclude the row atom for almost every empirical limit point. This does not give a pointwise guarantee at an arbitrarily selected exceptional base. The argument uses a common diagonal for finitely many continuous price tests. Section 3 on opposite endpoints is unnecessary for (9).

## 2. Matching payment and the shift

On a directed triangle of the original cycle law at least one of the three rotated agreements occurs. For weights $R_1,R_2,R_3$ between zero and one the weighted sum of agreements dominates $R_1R_2R_3$. Averaging over the original rotations gives the factor $1/3$. Conditioning on retention here would corrupt this factor. With matching at $t$ the corresponding initial vertex is $t$ on the other axis, and the same mask must be used. The analogous identity holds at $r$ in reverse.

The finite triangle bound in [cycle surplus §1](../../ramsey/cycle-surplus.md) checks out. At a maximizer of the excess, every positive vertex has $s_x\ge0$. Since $\sum w_xs_x\ge 2p-1$ and $\sum w_x\le1$, the common-neighbour estimate gives $t\ge\sum w_xs_x^2\ge(2p-1)^2$ for $p>1/2$. The union bound gives the other term. A bounded cut approximation of the retained arcs can be clipped at $1/2$ at vanishing cost at any fixed partition complexity when the original arcs are cut-close to $1/2$. Telescoping the directed triangle works by fixing the third vertex of the changed pair. Dividing by the original triangle density cancels the scale $2^{-3}$. Thus the conditional lower bound, given the matching-law approximation in the draft, gives
$$
 B(d)=d-\tfrac13+\tfrac13\max\{(1-2d)_+^2,1-3d\}.
$$
At $d=1/4,1/2$ the expressions agree. Maximizing $pd-\beta B(d)$ gives $p/4$ until $p=\beta/3$, then $(\beta+3p)^2/(48\beta)$ through $p=\beta$. Adding the two orientations before pricing is essential.

For the shifted price let $X=g-m$ with mean zero up to the stated average errors. Under the two cut replacements and the first-product inequality of [arm baselines](../../ramsey/arm-baselines.md), splitting off $U+b^*$ gives
$$
 (U+b^*)/2 + E(X-b^*)_+
   = (U+E|X-b^*|)/2+EX/2.
$$
Only the negative branch of the product is needed. A bounded shift can depend on the base vertex. Differentiating $u(4-u)/(2(4+u))$ at $z_0$ gives slope $-1/2+16/(4+z_0)^2$ and intercept $4z_0^2/(4+z_0)^2$. The high-score posterior uses only the capped part of mass $p'$ and costs at most $2.738p'\sqrt\gamma$ in the limit, given the cited posterior theorem. The low-score contribution is bounded by $(1-e-p')\kappa$. This explains the maximum in (1).

In [arc transfer §2](../../ramsey/arc-transfer.md) the retained part of the linear bound and the omitted part combine the coefficient of $y$ to exactly $H(m)$, independent of $o$. Only then may one transpose to $H(-m)(U+g-w)$. The complementary piece is nonnegative because $H(m)\le1-m$. With $3K=1-\lambda-\beta$, the available budget after the matching charge is $3K(\epsilon+u)$. The arc charge spends $K(3\epsilon+u)$, leaving $2Ku$. Subtraction gives the signs in (8) and the unused term of (10). The average of $mw$ vanishes by skew. The coefficient of $e$ is $.117+1-.616=.501$.

For a fixed row use the endpoint maximum in $o$ **inside** its average, then minimize over the finite menu of price pairs. The containing interval supplies one legal pair. Its right side in (9) is independent of $o$ and averages to zero. This also covers a shared interval endpoint. No weak convergence of the mask itself or of discontinuous choices of intervals is needed. The limit operation still uses the simultaneous empirical convergence asserted in the cited notes.

## 3. Independent exact computation

[round4-quarter.py](round4-quarter.py) reads only the [seven-column table](../../ramsey/matching_quarter_prices.txt). It imports no checker, polynomial generator or optimization solver. Input SHA-256 was 0f8ccc902526134295be71180e6e9fbad3929fa1bf3ec7a25fd4700489ddb154.

1. Work with $z=|g|$, $w=|m|$ and both signs. The lower endpoint for $A$ is $w+2z$ for positive $m$, and $\max(w,2z-w)$ for negative $m$. The common upper endpoint is $U-z$. Check both endpoints of $A,o$ and both affine alternatives for the absolute value. Split at $f=0$ and all bends of $H(\pm w)$. Every residual is a homogeneous quadratic in $(1,U,z,w)$ after homogenization.
2. Enumerate vertices by intersections of three independent bounding planes. Bound a quadratic first by all polarized vertex pairs. If these are nonpositive the expansion on convex combinations proves the claim. When this fails, inspect the full polytope, each facet and each edge in its actual affine span. Faces with no positive polarized pair already pass. In dimension at most three, intersections with at most two of the constraints suffice for all positive-dimensional faces. Vertices are checked directly.
3. Solve the stationarity equations on each remaining face exactly by determinants. A singular restricted Hessian at a stationary point admits a constant line reaching a smaller face. If there is no stationary point the maximum is on the boundary. All feasibility checks use homogeneous integers. No tolerance enters the computation.

The run passed 116 intervals and 35,496 pieces. Of those, 1,975 required stationary checks. There were 13,922 face tests and 5,597 feasible stationary candidates. All eight displayed parameter rows, the two reserve rows and the numerical edge-deletion implication passed by rational comparisons. The input coefficient $2.738$ itself is not a conclusion of this calculation.

## 4. Decision and remaining dependencies

The scalar calculation and the stated deductions support the reserve $>.000019$ in original occurrence units after quarter deletion, subject to the upstream estimates. Capping deletes at most the specified excess, padding is possible for fractional masks, and a unit of deleted mass can reduce excess by at most one. If the liminf were at most the claimed fraction, take a subsequence realizing it before capping. No claim follows for deleting a quarter of the edges.

The next independent checks should descend to the original finite arm and cycle counts, the empirical common diagonal in [rotated arms §3](../../ramsey/rotated-arms.md), the proof of the cutoff in arm caps via product columns, the posterior nets of arm baselines and [balanced columns (7)](../../ramsey/balanced-columns.md). The older coefficient 2.867 avoids the last sharpening only. The earlier quadratic endpoint audit is unnecessary for this proof.

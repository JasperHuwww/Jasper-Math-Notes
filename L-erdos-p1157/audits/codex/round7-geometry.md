# Round 7 • geometric and spectral checks for Ramsey 1206–1208

2027-01-01 CET. Independent local hand audit, with [a separate arithmetic checker](round7-checks.py) and the [earlier spectral and common-row review](round7-bottlenecks.md). The source notes remain unchanged. I used the shortest route through [polar pairs](../../ramsey/horizontal-polar-pairs.md) for the large-prime spatial step.

| Claim | Scope of this review |
|---|---|
| 1206, finite exclusions at 17, 19, 23 | Incidence proof checked. Recomputed discriminants, missing-point budgets and exclusions. Relies on the published Kakeya bound and reported finite arc tables. |
| 1207, limiting spectral bounds for those primes | Checked the two-step cap, centering, scalar inequalities and palette arithmetic, using the fixed-prime sign rule and density Hales–Jewett. The actual group-table application still requires its separate transfer. |
| 1208, finite large-prime alternative and recursion | No blocking gap found on the route through the planar envelope, polar pairs and finite spectral estimate. The matched conic step uses Weil. The recursion uses density Hales–Jewett. |
| Common-row extension | Checked the proof of (A) again. The new dimension $K$ matters. No conclusion with the original denominator for general $j$. |

These verdicts are local and unrefereed. I did not reconstruct the external arc classification, rerun its original search, check the separate medium-prime argument for $29\le p<10^7$, or audit [horizontal product](../../horizontal-product.md) or [conditional record matching](../../horizontal-coupling.md) in this pass.

## 1. Large primes • rational envelope

Use [percent §§1–2](../../ramsey/horizontal-percent.md) at prime $p\ge10^7$, [parity §§2–5](../../ramsey/horizontal-parity.md) and [envelope §3](../../ramsey/horizontal-envelope.md). Let $h$ denote the weight of the original set when giving upper bounds. It can only decrease on pruning. The local excess $e_a$ on rich joins satisfies $\sum e_a\le3h$ since $k(k-2)\le3\binom{k-1}{2}$ for $k\ge3$. Removing the points with $e_a>p/5$ therefore leaves $s\ge .9878p$, $t=p+2-s\le.0122p$ and all remaining excesses at most $p/5$.

**Mask, cancellation and signs.** The binary determinant numerator on a pencil has all rational directions as simple roots. A $k$-fold join gives pole order $k-2$. At an ordinary join the sign change for common vector representatives is $(-1)^{s-2+t}=-1$. The order $3k-5$ for the mask costs $\binom{3k-4}{2}\le10\binom{k-1}{2}$ conditions. After multiplication by the squared rational form the prescribed order is at least $k-1$. When $j$ previous lines go through this point, a lowest nonzero term of degree below $j$ would vanish on $j$ directions, impossible. This justifies interpolation with the full intersection multiplicity. There is a nonzero interpolant since at least one pencil is outside the mask components.

For a pencil dividing the mask, use its ordinary intersections with unmasked pencils. The test polynomial $PM_a^2-QN_a^2$ vanishes there even at common zeros of the reduced pair. There are at least $s-1-l-2e_a>D+2e_a$ such distinct points. This verifies the missing restriction identities. Coprimality then excludes every pencil from either divisor.

On a pencil the common divisor of the restrictions has degree $r-2e_a$. At a common zero with multiplicities $\alpha,\beta$, $k$ selected pencils through it force $k\le2\beta$ by the lowest-term argument for $Q$ when $k\ge3$. The ordinary directions cost at most $2\alpha\beta$. For the $j\le\min(k,\alpha)$ exceptional directions with common orders $c_i$, restriction of the local quotient to the truncated lines has image dimension at least $\sum_i(c_i-i+1)_+$. The preceding line equations provide triangular independent vectors. Since $\binom j2\le\alpha\beta$, the total cost is at most four times the local intersection number. Bézout gives $(s-4D)r\le6h$. Using $l=\lceil .041p\rceil$ gives successively $r/p\le .000662,.000542$, hence $D/p\le.025$ and $f/p\le .0255$.

If the odd factor product $F$ of $PQ$ had degree $f=0$, a square root of the reduced quotient would impose a two-colouring with opposite signs on at least $\binom{s}{2}-3h-Dr>s^2/4$ pairs. This also handles the zero-denominator-degree case. Thus $f>0$ and all pencil contacts of $F$ have even order.

## 2. Contact count and the Frobenius determinant

I checked the two lower bounds with the same $N$ counting distinct rational contacts including singular ones. The first bound can count just smooth contacts. For a squarefree $F$ with $f<p$, a generic first polar is coprime to it. This bounds $\sum_{\rm sing}m(m-1)$ by $f(f-1)$, including intersections of different components. Splitting pencils of multiplicity at most two from the others costs at most $2f^2+3\sqrt{2h}f$ in the baseline singular incidences by Cauchy.

For a nonlinear irreducible component $G$ of degree $d$, the tangent second derivative polynomial in parity §3 has degree at most $3d-4$. In a smooth graph chart its leading term is nonzero because the tangent order lies between 2 and $d<p$. On a line of order $w$ the polynomial has order at least $w-2$. The same truncated-line argument charges all exceptional orders $(w-2)_+$ to $d(3d-4)+\binom d2\le4d^2$. The extra unit per exceptional component direction at singular points costs at most $f^2$. Every nonrational smooth contact uses a common zero of $P,Q$ and is on just one pencil. Intersect each component with the opposite form to bound their total by $fD$. These estimates give the first lower bound. For the second, on each pencil the order of $PQ$ is twice the order of $Q$ plus twice the signed order of $H_a$. The positive part of the latter consists of rational simple tangencies with only one incident pencil. Summing yields
$$
  2N\ge \max\{sf-7f^2-3\sqrt{2h}f-2fD,\ sf-2sr\}.
$$

**Upper bound.** For a geometric irreducible component of degree $d\ge3$, the six quadratic germs in the rational affine chart are independent over the constants. Their distinct leading orders after elimination lie in $[0,2d]$ by Bézout. Since $2d<p$, their ordinary Wronskian is nonzero by Vandermonde. The derivation along the curve is a unit multiple of local differentiation at a smooth point. If the Frobenius row were a combination of the first five derivative rows, differentiating would force the highest coefficient to vanish using the sixth row. Iteration contradicts the constant coordinate. At a smooth rational affine point Taylor cancellation modulo the fifth power of the parameter gives order at least five. At a singular point the derivation preserves the maximal ideal and the four differentiated rows vanish. The determinant has multiplicity at least four there, giving local intersection at least eight. This argument also covers components defined over an extension since the Frobenius row uses the original rational coordinates.

The point bound including infinity is $d(2p+10d-10)/5+d$. A line component has contacts only at component intersections. A conic with five distinct rational contacts equals its Frobenius conjugate by Bézout. Away from the other components the tangent pencils identify distinct points on the dual conic. Thus without a conic carrying $.72p$ retained points the upper bound is $2N\le(.8p+4f)f$. For $v=f/p\le .0085$ the first lower bound contradicts it. Above this value use convexity of $4v+2(1+2\cdot10^{-7})\cdot.000542/v$ up to $.0255$. The [rational checks](round7-checks.py) verify both endpoints. A retained point outside the conic would have more than $p/5$ secants between retained conic points. Each original outside point then costs at least $.9878p-(p+3)/2$ secants and a line with $k$ points can pay for $k-2$ such incidences. This proves the claimed $2.06h/p$ bound.

## 3. From sections to the finite horizontal graph

In [polar pairs §§2–4](../../ramsey/horizontal-polar-pairs.md), the polar involution fixes the isotropic lines. An ordered perpendicular pair accounts for at most $p+1$ directed nonfixed lines. This gives the support bound on occupied lines, with the factor two for unordered pairs. The identity for the rich-line weight follows from $1_{k>0}=k-\binom{k}{2}+w(k)$. A random polar section has variance at most its mean because $(p+1)N_{\rm pts}\le(p^2+p+1)^2$. The record count uses only outside poles. Applying Chebyshev and Markov with the displayed thresholds leaves over $.11p^3$ good poles. The section conic contains the pole, since otherwise the chosen points would force more than $.1p$ perpendicular pairs through it.

Two distinct poles sharing a record key determine their line and its unique other conic point. They thus contribute at most one ordered record pair. Cauchy gives over $.009p^5$ such pairs. In [ovoids §4](../../ramsey/horizontal-ovoids.md), quotienting the two planes by their opposite centres gives a perfect bilinear pairing, hence a projectivity between the two pencils. The shared line is a secant at infinity in both. Each discriminant has two distinct geometric roots and nonzero square leading coefficient, so normalize it to a monic quadratic.

**Citation correction.** The linked [Weil notes, p. 5](https://www.math.toronto.edu/swastik/courses/rutgers/finitefields-F13/weil.pdf#page=5) give a big-O estimate there. For the explicit coefficient use [§4.1.3, p. 11](https://www.math.toronto.edu/swastik/courses/rutgers/finitefields-F13/weil.pdf#page=11). For unequal quadratics the product has at least one root of odd multiplicity, even if they share one root. The bound is $3\sqrt p$. For equal quadratics the product sum is nonnegative. Subtracting at most four root parameters and both missing lists leaves more than $.22p$ common usable parameters. Each directed line occurs at most $(p+1)^2$ times. The final contradiction follows, giving the asserted $10^{-5}p^3$ lower threshold for unordered perpendicular pairs.

In dimension two $(1,u,z)$ identifies distinct perpendicular points in the affine chart with horizontal edges. The clique count for $s>(1+10^{-5})p^2$ and the spatial bound below it give $e\ge .0009p(s-.99p^2)_+$. Averaging over left cosets gives exactly the factor $.0018/(p^2-1)$ in polar pairs (4). In [finite §3](../../ramsey/horizontal-finite.md) the two independent step vectors, conditional on linear independence, give a uniform nonzero sum and independent nonzero wedge in their plane. For each such pair of prescribed outputs there are $p$ choices of the first vector. Deleting one endpoint per edge in the sampled chart costs at most $e$. Its conditional mean has $L^2$ norm at most $p^5\sqrt{\nu}$ by Jensen and $e\le p^5$. These justify the chart normalization and error in (4) there.

The [previous audit](round7-bottlenecks.md) checks the finite product rule, residuals and increment. I also checked the clipping step and the final absorption. The line conditional expectation is $f+(p-1)A'f$, with $A'$ the nonloop walk. Multiplication by $C$ dominates $pAf$. The ordered-pair moment of the line count controls its clipped excess. In the first variance identity the mixed coefficient on the mark is $C-r=2a(C+r)$ and the off-mark coefficient is $W_*$. This yields the common budget in (8). The negative term in $\Delta$ absorbs the square-root cost since $2r\sqrt{\Delta}-.48\Delta\le r^2/.48$. The remaining numerical sign is strict at $p=10^7$ and above. For the dimension recursion I use the [density Hales–Jewett theorem](https://arxiv.org/abs/0910.3926) as an external input. This proves neither a small dimension bound nor the transfer to actual group-table marks.

## 4. Small primes • independent reconstruction

For [defects §§1–4](../../ramsey/horizontal-defects.md), write $n=p^2+1-b$. Over outside poles, direct point-plane incidence gives
$$
 \sum m_z=n(p^2+p),\qquad \sum m_z^2=\sum m_z+n(n-1)(p+1).
$$
A polar of a rich line is disjoint from the chosen set. The exact support bound is $\sum_L w(k_L)\le\binom b2$. Summing deficits on the polar of a $k$-secant gives $b-(k-2)p$, so $k\le4$ in the four cases. For a four-secant at least $3p+1-b$ poles there have zero deficit. Weighting by line incidences handles intersecting polars without a disjointness assumption.

For a nonarc with $B$ nonclean points, the interpolation on clean pencils in [pencils §1](../../ramsey/horizontal-pencils.md) gives $p+2-3t\le B+6h/B\le3h+2$ on $3\le B\le3h$. At zero deficit, the projected dual lines supply all directions exactly once. Their union has size $p(p+1)/2+h_z$, so [Blokhuis–Mazzocca, Proposition 7](https://arxiv.org/pdf/0911.4370#page=4) gives $h_z\ge(p-1)/2$. I checked the inequalities paying the extra four-secant term from these poles.

**External data.** [Sticker §5.3, PDF pp. 130–131](https://backoffice.biblio.ugent.be/download/4337100/8642807#page=130) counts projective equivalence classes including incomplete arcs. The entries are one at sizes 15–18 for 17, 17–20 for 19 and 21–24 for 23. Conic subsets exist at each size, which is enough here. I checked the table and did not repeat the underlying classification.

For the matched conics I counted roots of $y^2=(x-c)^2-d$ directly, for every $c\in\mathbb F_p$ and $d\in\mathbb F_p^\times$. Bit masks record at least one and exactly two roots. The minima of summed overlaps are 3, 4 and 6 over 446,984 ordered profile pairs. Every pair has a simultaneous full secant. A missing point can pay for a tangent only at its unique partner, and a pair of missing points can pay for a lost secant only at the intersection of its join with the shared line. This gives (6) on every subset. The checker enumerates all subsets of each deficit multiset. The following are the incidence margins and the independently recomputed scalar bounds.

| $p$ | $b$ | Maximum line score | Margin over the line budget | Upper estimate scaled by $p^2$, rounded |
|---:|---:|---:|---:|---:|
| 17 | 38 | 9 | $9804/5$ | $-0.000473601$ |
| 19 | 46 | 6 | $14390$ | $-0.020121644$ |
| 23 | 56 | 3 | $17028$ | $-0.026423891$ |
| 23 | 61 | 4 | $1440/7$ | $-0.020957795$ |

For §5 the two-step region excludes both the origin and its neighbours, so the origin and the point at infinity may be added simultaneously. The exclusion of size $n$ gives cap $n-3$. In the residual term subtract the midpoint $px-C/2$ of the actual range of $D$. Orthogonality kills $[(TJ)P]$ and $|[(TJ)J]|\le r n_J$ bounds the remaining midpoint term. The replacement tail is
$$
 Cr^2(1-x_0+N)/4+(C/2-px_0)rN.
$$
I used [joint §3](../../ramsey/horizontal-joint.md) and [residual §5](../../ramsey/horizontal-residual.md) with $d=U-L_0$. The off-mark mean uses the denominator $b_{\rm spectral}-Cx=C(1-px)$, positive in the trial range. Expanding the affine difference directly in $\Delta,V$, substitute $\Delta=(\sigma+\eta V)/E$. Both resulting negative slope magnitudes are positive. Completing the two squares gives the exact rational tests in the checker. The displayed decimal values are only for reporting. For the fixed-prime product rule the diffuse-pencil input follows by restricting high rows in cosets as in [match §2](../../ramsey/horizontal-match.md), before taking the limit.

## 5. Remaining separation of claims

The three strongest trials reproduce the palettes $(34,1156,39310)$, $(38,1445,54948)$ and $(46,2119,97557)$ **conditional** on the stated product theorem. No palette for arbitrary Steiner systems follows. In the independent [common-row proof](round7-bottlenecks.md) the scalar maximum is attained at a corner of the box in the $a_h$. Jensen applies conditional on the row translation and injection, averaging the centre and the Bernoulli selection. Each edge has two distinct endpoints, so that selection has the required product expectation. The extra affine restriction dimension and the different conditioning in the actual table application remain essential qualifications.

# Weighted shadows and the pinned path test

[HAND CHECK, 2026-12-30 through §12.705] I found no gap in the weighted matching argument through [pinned columns](../../pinned-columns.md). Sections 1–5 below give the dependency checks. Section 6 gives an independent finite certificate improving the permissible \(c_*\) from \(10^{-30}\) to \(10^{-20}\). The change is numerical. The unsolved step is to force a useful distribution with small relative loss and a sufficiently spread path family, or treat the alternative.

## 1. Discrete and continuous losses

In [one-mark chains §§1–5](../../one-mark-chains.md) allow even repeated underlying matchings, but distinguish sample positions. A reciprocal pair requires one removal, an empty internal pair one addition, and a missing external entry one addition. The missing entries then orient a tournament. The deficiency in the sum of squared degrees against the transitive score list is twice the number of cyclic triples, by counting pairs of out-neighbours. Partition at a vertex and recurse. Each wrong arc between its two sides charges a distinct cycle through it, disjoint from subsequent charges. This gives the stated edit bound. For the quadratic there the increments range from \(2m-4\) to \(4m-8\), because the own entry is retained. The successful-pair coefficient is valid even at \(m=3\), since \(3(4m-7)<16(m-2)\). Expanding the quadratic and reversing edges gives the claimed mean loss.

After editing, the suffix differences telescope. Reversal before editing gives the operator \(A\), and each edit contributes a mixed difference because it never flips the own entry. The integral formula for the reference measure gives inclusion moment \(2\sum_{i\in U}d_i/(r(r+1))\) for \(r=|U|>0\). Under \(A+J\) its value becomes one. For the correction the mixed difference survives thinning with factor \(t^2\), so integrating against \(dt/t\) costs at most half the coefficient norm. The series converges and solves the equation on zero mass and first moments by triangularity. Signed reference measures are permissible. In the support test one only needs the positive part in the Hamming balls. The lower bound on middle layer sizes follows from \(\binom{m}{k}\ge(m/k)^k\) at \(k=\lfloor m/4\rfloor\) and monotonicity to the middle. Sampling a list of positions independently preserves the target moments **with** the underlying diagonal.

For [triangle coupling](../../triangle-coupling.md) the two missing-incidence charges bound \(w^2-P_v\) even for a sublist of mass \(w\). The superlevel sets in decreasing endpoint order occupy exactly the top intervals. Integrating gives the cross term in the squared error bound. Edge reversal changes the mean weighted endpoint square to \(b\). Thus the conditional mean square error is at most \(\delta/d\). The update \(s\mapsto 1-Us\) has contraction \(1/\sqrt3\) and sends the size-biased target to itself with the desired triangular joint density. The joint constant is \(1+2/(\sqrt3-1)=2+\sqrt3\). The side versions use equal total edge masses. For §5 the pure square expansion gives the bracket
\((w+1)d-(w+5/2)a-2(w-2)b/3+wP\).
The residual coefficient \((5/2+8/3)/(1-1/\sqrt3)\) is below 13. At \(w\sqrt{\delta/d}=1/3000\), \(2/3000^2+26/3000<1/100\), verifying the contradiction.

## 2. Pair identities on one ground set

In [weighted shadow](../../weighted-shadow.md), counting the two directed overlaps along their matchings gives \(2(c_X+c_Z)-d_i-d_j+U\). At the common starts the same quantity is \(c_X-B_X+Q_X\). Averaging the two sides gives
\(3c=d_i+d_j-U-B+Q\) and \(4c=d_i+d_j-U+L\).
The diagonal case has \(U=B=0,\ Q=c=d_i,\ L=2d_i\). It must stay in the averaged loss.

On one ground set a covered pair with a different common neighbour supplies three distinct blocks on six points. A cross then supplies a fourth, unless the starting vertex was the completing point of the covered pair, in which case both tests are loops. A fixed witness is charged at most \(2\cdot7^3\) times. For distinct columns with two reciprocal crosses the two new blocks cannot coincide since they would contain four distinct points. Hence at zero count \(L=0\) on covered pairs and \(Q=0\) off the diagonal. The cost in (4) follows from \(d_i+d_j=U+4B+3L-4Q\), with another \(2\kappa\) for balancing individual degrees.

For the odd cycle test the band estimate uses the single test \(2(J-1/4)-(2J-1)I\). Its absolute value is at most \(3/2\). The displaced biased mass is at most \(24\delta/(dh^2)\le h/2\). The error coefficient \(1/32+1/64+1/128=7/128<1/16\) leaves strict slack even at the minimum band mass. This is a per-edge statement under one distribution of cuts. The newer zero-count path result is stronger.

## 3. Older matching proof and extremal example

In [matching shadow §§1–4](../../matching-shadow.md), the tilt bound \(\Gamma'\le8\Gamma\) uses nonnegativity on **each** three-position list. Comparing only the four individual moment terms would not suffice. The centered tilt cancels both additive parts of the Gram matrix. Its mean square error is at most \(\Gamma/3\). The two endpoint replacements and triangular coupling cost at most \((2/\sqrt3+(2+\sqrt3)4/\sqrt3)K\sqrt\Gamma<10K\sqrt\Gamma\). Taking the two signs gives the claimed individual-column estimate. The triangular difference has density \(1-|u|\), by slicing parallel to the diagonal. The corner at \(s=t\) in the predictor is covered by its tent term. The retained failure coefficient is \(257(4/256^2+19\cdot10^{-6})<0.021\), yielding incompatible overlaps \(0.688>(2+2\cdot10^{-6})/3\).

For §5 the signed swap is an involution, including the sign flips at the other coordinates. The two ranks split all remaining coordinates into three sets. These data and the signs determine the port type. The integer Boolean-lattice flows of [extreme rectangles §5](../../extreme-rectangles.md) preserve each such marginal because the chosen distinguished element uses just one prefix arc on its side of zero. The least common multiple bound follows by factoring each multinomial into two linear factors and two binomial coefficients. Each binomial divides the stated least common multiple by prime powers. Only opposite **sets**, not entire opposite rank orders, are used by the port pairing. Nonmates have distinct absolute ranks and hence distinct opposite set sizes, since the sole tie is between the ranks \(-1,1\). Two active mates have neither cross. This also excludes the three-edge alternating path required by one extra private block. With two such blocks already six vertices are used and any transversal block adds two more. The resulting perfect matching lives on the sampled support only. Adding the isolated triple in pinned columns §6 costs exactly the smallest of its three vertex masses to reduce its degree to one. This proves sharpness in order when combined with the upper estimate.

## 4. The specified column

For the distinguished position, summing the signed reference measure on each layer, split according to its presence, gives precisely \(A_a,B_p\) in (3). At a correct start the opposite sizes are \(w-a+1,\ldots,w\), once each. The distinguished bit is absent exactly below its own size \(T\). At a correct terminal vertex with this bit inactive, every opposite list contains it. Reversal therefore proves the tail identity (4) for \(a+p>w\), with zero at \(p=w\). Differencing includes the separate boundary correction from \(A_a\) at \(b=w+1-a\). In particular the boundary term \(2e/w\) in (2) is needed.

For a concrete total absolute error, write \(E\) for the mean edit count. The two counts of the tails change by at most \(4wE\) in total over bins, since the opposite lists and their replacement at a bad vertex have at most \(w\) entries each. Replacing the inactive layer law costs at most \(4wE\) more, since each layer is used in at most \(w\) tails. Differencing doubles this. The active layer law costs \(4E\), and the actual mass below the triangle plus its boundary correction costs at most \(2E\). Thus \((16w+6)E\le20w^4\Gamma_{\rm list}\). The same bound covers the separate marginal laws. The average deficit on a pinned list is the mixture \((3/w)G_i+(1-3/w)\Gamma\), since a random triple either uses the pin or misses it. This argument puts no lower bound on \(d\).

The limiting signed coefficient \(u=d_i/d-1\) is at most one by the inactive layer, and nonnegative by the first active layer as \(w\) increases. Conditional on an active start the empirical endpoint error is \(O(w^{-1/2})\) in each coordinate even though the same random list is used at both ends. In units of \(d\) it stays bounded by this order since \(d_i/d\) is bounded. This proves the triangular and antidiagonal mixture. For the unconditional measure one divides the biased limit only away from zero. At an arm, lowering the band threshold slightly below \(1/2\) makes (7) impossible if \(u_i+u_j>0\). Thus both vanish. The predictor then uses the excess of the positive part of \(s-t\) over \(F_j(s-t)\). Its triangular mean budget is \(1/6\), exactly \(2(5/12)-2/3\). The triangle has no mass at ties. Applying the same predictor to both neighbours yields the contradiction \(3/4>2/3\).

## 5. Original finite proof

The common fresh list is essential. For the unweighted grid at \(a\ge2\) it has width \(w-1\), giving mass \(2/w\) in units of \(d\). There is no such rule at \(a=1\). With a pin active, both endpoints see that extra active bit. Reversal for fixed fresh list is valid. In each direction the error term is its own directed overlap, together costing \(L_{ih}/d\). Thus \(V_{ih}+V_{hi}+4C_{ih}\le Z_i+Z_h+L_{ih}/d\). The two arms use the **same** \(s,t\) at \(i\). At an active central column a disagreement between the neighbours forces at least one predictor error. At an inactive central column in the high band it charges at least \(1/2\) to the sum of the two \(C\)'s. I checked the original bounds with the exact script below and also the coarser original strip bound, whose right side is below 0.042. The original \(10^{-30}\) is valid.

## 6. A shorter grid and a larger absolute constant

[NEW DEDUCTION, hand proof with rational arithmetic] Take
\[
 c_*=10^{-20},\quad w=2001,\quad W=w+1,\quad R=22,\quad
 \zeta=4\cdot10^{-6},\quad \epsilon=1/25 .
\]
Under a putative failure of pinned columns (1), \(20w^4 c_*<\zeta\). The first active bin forces \(u_h>-.005\). In the enlarged band the sum of the two marginal lower bounds minus the ambient mass, less the upper bound \((2+u)/4+4\zeta\), is increasing in \(u=u_i+u_h\) and strictly positive at \(u=.046\). Thus each \(u_h<.051\). Summing grid rows gives \(Z_h<.000412\), including \(8\zeta\) error, and \(\langle JF_h\rangle>.748\).

Keep the tent instead of bounding it by a rectangle. For \(j=a-b\), set
\[
 n_j=\big[\min(w,w+j)-\max(1,1+j,\lceil(W+j)/2\rceil)+1\big]_+,
 \qquad e_j=1_{\{W+j\ {\rm even}\}}
\]
for \(1-w\le j\le w-1\). These count the cells on the upper triangle and its boundary, respectively, on that difference line. The normalized expected tent is bounded by
\[
 \epsilon\zeta+
 \sum_j (\epsilon-|j|/W)_+
 \left(\frac{2(1.005)n_j}{wW}+\frac{2(.051)e_j}{w}\right)<.0017.
\]
Only the signed coefficient bounds are used, so no positivity of an approximate reference law is required. For the neighbour overlap we obtain
\[
 \frac{c_{jk}}d >
 .748-\frac{4(.000412)+2c_*+.0017}{2\epsilon}
 > .706 > \frac{2.102+c_*}3 ,
\]
contradicting the upper pair equation. All decimal thresholds are terminating rationals.

[Exact checker](round6-pins.py) independently sums the rank formulas, band comparisons and difference-line counts for both widths. It verifies the scalar bounds with fractions. The finite proof still relies on the hand argument above. No necessity of loss this small is asserted.

For example, under zero count the original deletion proof now allows cost \(8\cdot10^{20}\Gamma/d\) and (9) gives \(\Gamma\ge10^{-20}d/(1+C)\) for any shadow path law of vertex load at most \(C\pi\). This only helps when the hypotheses occur for the **same** law. Positive global density alone has not supplied them.

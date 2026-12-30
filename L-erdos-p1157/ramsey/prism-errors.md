# Directed errors on a prism and stopping the row transcript

[JOINT CONSEQUENCE, provisional] This note builds on [square bias](../square-bias.md) and [cycle overlaps](../cycle-overlaps.md), especially the latter's three-slot contractions and activated information inequality. Use the half regime of [half cap §7](../half-cap.md). For an order $n$ partial Latin square $E$ with $(1/2+o(1))n^2$ cells let $N=o(n^3)$ count four-cell sets on at most seven vertices. Let $F,G,H$ be the shadows on $XY,XZ,YZ$, lower case their signs, $P_j$ the matching from rows to symbols on label $j$, and $T_j$ its inverse. Take any moving $S\subseteq Y$ of density $\rho\ge\rho_0>0$. Put
$$
 d_{jo}=2\mathbb E_x F(x,j) f(x,o)h(o,P_jx),\qquad
 R=1+N/n^2,\qquad v_*=n/R.
$$
Undefined summands are zero. With $K(S)$ as in [probe gains §1](probe-gains.md), the conclusions are
$$
 \boxed{\mathbb E_{j,o\in S}|d_{jo}|\le6/7+o(1),}                 \tag{1}
$$
$$
 \boxed{N=O(n^{2+1/7001})\quad\Longrightarrow\quad
      \liminf_n\inf_{|S|\ge\rho_0n}K(S)>0.}                       \tag{2}
$$
Only (2) uses the polynomial rate. The absolute first moment in (1) improves the consequence $\sqrt{3/4}$ of the second moment in cycle overlaps. It leaves the second moment estimate in force. Both estimates concern dense squares. A dense graph of bad pairs, the two separate centre bits and the strict half gap remain distinct questions.

## 1. Count wedges with the root retained

Take the classes $C$ of rows with weights $m_C$ and the reciprocal-weighted six-cycle of square bias §§2–3. Use the iterated limits there, first $n$, then the partition depth, then the reciprocal cutoff $\delta\downarrow0$. At class $C$ take three independent uniform real cells of $E$ with rows in $C$ and labels in $S$. Use arbitrary laws on empty classes of vanishing total weight. For a cell $e=(x,j,z)$ put
$$
     u_e(o)= f(x,o)h(o,z),\qquad
     P(e,l)=1_{\{u_e(j_l)u_l(j_e)=1\}},
$$
where $j_l$ is the label of $l$. Write $p,W,T$ for class averages of the probabilities of a positive pair, two positive pairs at a specified common cell, and all three pairs positive, respectively. All three are computed with independent cells conditional on the class.

On the six-cycle of actual cells the positive comparisons between nonadjacent slots form a subgraph of a triangular prism. It has odd size $m$ off vanishing mass by the angle flips and the full sign product. Let $w$ count unordered pairs of incident positive edges. Let $t$ count the two alternating faces which have exactly two positive edges. Then
$$
                         9(m-1)\ge4w+6t.                          \tag{3}
$$
A finite verification runs through odd subsets of $(i,i+2)$ for $i=0,\ldots,5$ modulo six and $(i,i+3)$ for $i=0,1,2$. For $m=1,3,5,7,9$ the minima of the slack are $0,0,0,2,0$. See [the certificate](check_prism_errors.py).

Divide cycle integrals by $(\rho/2)^3$. Each of the nine pair terms has integral $p+o(1)$ in the indicated limits. Each of the eighteen wedges has integral at least $W-o(1)$. Indeed keep the root cell $e$ fixed after the three-edge replacement in cycle overlaps §1. In its notation, with $\nu_C$ of mass $a_C$, Jensen at a common row, or weighted Cauchy at a common symbol including the unused-symbol factor, gives at least
$$
       \int \left(\int P(e,l)\,d\nu_C(l)\right)^2\,d\nu_C(e)
                 - O(\delta)
$$
in the replaced class integral. For three disjoint slots this holds with equality up to the cutoff. Stop before Jensen over $e$. The displayed term without the cutoff is exactly $a_C^3 W_C$ for the conditional wedge probability $W_C$, and $a_C=\rho/2+o(1)$ in class mean at fixed depth.

Each alternating face has the joint comparison law of the independent triple up to the same limiting errors. Keeping its three labels contracts the six-cycle to a simple triangle. For fixed labels any of the eight sign pattern indicators is a bounded sum of products of three separate cell functions. Thus the cut replacements in cycle overlaps §1 apply to each pattern. Each kept symbol has one replaced incidence, cancelling the reciprocal apart from the cutoff. In particular the integral of $t$ is $6(W-T)+o(1)$. Integrating (3) gives
$$
                   1\le 9p-12W+4T+o(1).                         \tag{4}
$$
There is no assumption of independence between the two faces.

## 2. Three directed error pairs

At fixed depth we may use the following law for the independent cells, at $o(1)$ cost in class mean. Take the three labels independently uniform on $S$, then sample real cells independently and uniformly at their respective labels inside $C$. Indeed the label degrees divided by $|C|$ are $1/2+o_{L^1(S)}(1)$ by the cut of $F$ on every class of positive limiting mass. Empty label fibres can be completed arbitrarily. If $\mu_{jo}$ is the conditional mean of $u_e(o)$ on label $j$ in this law, then
$$
 \mu_{jo}=d^C_{jo}+o_{L^1}(1),\qquad
 d^C_{jo}=2\mathbb E_{x\in C} F(x,j) f(x,o) h(o,P_jx).
$$
By square bias (3), $b_{jo}=(\mu_{jo}-\mu_{oj})/2$ also equals $d^C_{jo}$ up to vanishing mean absolute error. Choose a skew orientation $s_{jo}=\operatorname{sign} b_{jo}$ off the diagonal, breaking ties antisymmetrically, and set $q_{jo}=(1-|b_{jo}|)/2$.

At each cell flag an error if its test of another label disagrees with $s$. For three distinct labels each positive comparison is precisely the exclusive-or of the two opposite errors. Label collisions have negligible probability. Each directed error rate equals the symmetric $q_{jo}$ up to vanishing mean error. For calculations on the triple we can make these marginals exact by flipping a minimal amount of each error bit separately, keeping independence across cells. This changes every bounded statistic by $o(1)$ in mean. Jensen below uses the original law before this adjustment.

Fix the labels $1,2,3$ for the moment. Write $x,y,z$ for $q_{12},q_{13},q_{23}$, $Q=x+y+z$, and $a,b,c$ for the probabilities of both errors at cells $1,2,3$ respectively. Define
$$
 J = 3\sum_{\rm pairs}\Pr(P=1)
       -4\sum_{\rm roots}\Pr(\text{both incident pairs positive})
       +4\Pr(\text{all three positive}).
$$
The following pointwise inequality is proved in §3,
$$
                    J + 2(a+b+c)\le \frac{26}7 Q+\frac{23}{98}.    \tag{5}
$$
Now average over the classes and the three labels. In the original law, given a real cell, its two other test labels are independent and uniform. The mean joint error at one cell is the second moment of its error frequency. Jensen and the negligible adjustment give
$$
     \mathbb E(a+b+c)\ge (\mathbb E Q)^2/3-o(1).
$$
Since $\mathbb E J=9p-12W+4T+o(1)$, (4) and (5) imply
$$
            1\le (26/7)\mathbb E Q+23/98-(2/3)(\mathbb E Q)^2+o(1).
$$
The right hand polynomial is increasing on $[0,3/2]$ and takes value one at $3/14$. Therefore $\mathbb E Q\ge3/14-o(1)$, giving $\mathbb E |b_{jo}|\le 1-2(3/14)/3+o(1)=6/7+o(1)$. Now use $d=\sum_C m_C d^C$ and convexity to prove (1).

## 3. Certificate for the local polynomial

For fixed labels the three cells are independent. Inside cell 1 the two error bits have distribution
$$
             (00,10,01,11)\ \sim\ (1-x-y+a,x-a,y-a,a).
$$
Use $(x,z,b)$ and $(y,z,c)$ at the other two cells. The three pair probabilities are $2x(1-x),2y(1-y),2z(1-z)$. The rooted wedge probability at cell 1 is
$$
       (3-2x-2y)xy+(1-2x)(1-2y)a.
$$
The probability of three positives is a sum over orientations of the triangle, orienting from the erroneous endpoint. The two cycles contribute
$$
 (x-a)(z-b)(y-c)+(y-a)(x-b)(z-c).
$$
The two transitive orientations with source 1 contribute
$$
 a[(1-x-z+b)(z-c)+(1-y-z+c)(z-b)].
$$
Sum the latter expression over all three possible sources. This derives the polynomial in the function `evaluate` of the certificate.

Relabel so $0\le x\le y\le z\le1/2$. By separate affinity it suffices to set $(a,b,c)=(ix,jx,ky)$ with $i,j,k\in\{0,1\}$. These are the endpoints of the admissible intervals because all marginal sums are at most one. For the zero endpoint,
$$
 J=6Q-6Q^2+8Q(xy+yz+zx)-16xyz
            \le6Q-6Q^2+(56/27)Q^3 .
$$
For $Q>0$, set $t=x/Q\le1/3$. The quantity $(xy+yz+zx)/Q^2-2xyz/Q^3$ is at most $t(1-t)+(1-2t)(1-t)^2/4=(1+t^2-2t^3)/4\le7/27$. The slack in (5) at this upper bound is
$$
                  (Q-3/14)^2(46/9-56Q/27)\ge0 .
$$
The formula includes $Q=0$.

For each remaining endpoint let $D$ be right minus left in (5), a polynomial of degree at most three. On a tetrahedron it is sufficient to check that
$$
  27D((p+q+r)/3)-8\!\!\sum_{\text{three pairs}} D((p+q)/2)
                         +D(p)+D(q)+D(r)\ge0
$$
for the twenty unordered triples of its vertices with repetition. The expression is six times the symmetric polar form, affine in each entry, with diagonal $6D$. This follows by expansion on monomials of degrees zero through three. Averaging over three independent vertices with the prescribed barycentric probabilities proves sufficiency.

Begin with the ordered vertices $(000),(001),(011),(111)$ scaled by $1/2$. If the test fails, bisect the longest edge in Euclidean distance, breaking ties by the first pair of vertex indices in lexicographic order. Replace one endpoint by the midpoint in each of two children, keeping the indices. These children cover the parent. [Exact rational recursion](check_prism_errors.py) terminates as follows.

| $ijk$ | terminal tetrahedra | maximum depth |
|---|---:|---:|
| 001 | 8 | 7 |
| 010 | 36 | 14 |
| 011 | 7 | 6 |
| 100 | 36 | 14 |
| 101 | 7 | 6 |
| 110 | 36 | 14 |
| 111 | 7 | 6 |

This is a finite computer-assisted part of the proof. A separate 64-state expansion on 300 rational distributions checks the formulas as a diagnostic only.

## 4. A stopped uniform-probe calculation

The randomized tree in [rare reports](rare-reports.md) gives a stronger exponent. We keep this separate argument to check the activated information calculation without choosing a probe according to the terminal label. Under the list assumptions in [cycle overlaps §3](../cycle-overlaps.md), take $e=.1428<1/7$. Use that note's $A$ for the input row, $T=(b,c)$ for the terminal pair, and $M$ for the maximum own tip multiplicity. In particular $I(A;T)\le\log M+O(1)$. Logs are natural.

Take independent uniform probe symbols, independent of the occurrence. Stop revealing row signs as soon as the observed prefix has probability below $v_*^{-\alpha}$ under the actual row marginal for the given probes, $\alpha=.999$. Cap the number at $m=\lceil1000\log v_*\rceil$. Given all coordinates, a live history has row atoms $O(v_*^\alpha/n)=o(1/R)$. The event that a step is live depends only on the row and preceding coordinates.

Write $D$ for expected length, and use bars for averaging over live steps, with denominator $D$. Let $\bar H$ be the average conditional entropy of the next row bit, $q$ its minority probability, and $\bar V$ the average conditional variance of $B_0=(X_0-\nu)/(2\max(q,\lambda))$, with $\lambda=1/232$ and $\nu$ the history mean of the next sign. The entropy of the stopped transcript conditional on coordinates is $D\bar H$ by padding after termination. A path reaching the probability threshold contributes surprisal at least $\alpha\log v_*$. All paths missing the threshold have length $m$. Therefore
$$
 D(\bar H+.001)\ge\alpha\log v_*,\qquad D=\Theta(\log v_*).         \tag{6}
$$

The uncertainty bound [probe gains (4)](probe-gains.md) gives $\overline{(s-q)_+}\le 3s^2/(2(1-s))+o(1)$ for fixed $s$. Indeed choose a step uniformly from $1,\ldots,m$ and condition on survival up to that step. This has positive lower probability by (6), keeps the current coordinate fresh and leaves the unconditional row atoms $O(1/n)$. Include the step, past coordinates and prior bits as the parameter. Future coordinates are unnecessary for this estimate.

Set $\ell=\overline{(1-q/\lambda)_+}$. We claim
$$
                \bar V+29(\bar H+.001)\le32.1-462\ell+o(1).       \tag{7}
$$
Put $z_0=1/12$. For $q\ge z_0$,
$$
  1/q-1\le 1.1+58(1/2-q)^2,\qquad
  \mathsf h(q)\le\log 2-2(1/2-q)^2.
$$
For the first inequality the cubic $q[2.1+58(1/2-q)^2]-1$ has positive Bernstein coefficients on the intervals with knots $1/12,1/4,2/5,9/20,1/2$ (minimum $1/240$). The second follows by the binary entropy second derivative. For $q<z_0$ bound the entropy by its value at $z_0$ and add $1/q-1/z_0$, continued by its tangent below $\lambda$. The additional term, zero above $z_0$, equals
$$
             (z_0-q)_+/z_0^2+\int_\lambda^{z_0}2(s-q)_+\,ds/s^3 .
$$
Below $\lambda$ the surplus of the tangent extension of $1/q-1$ over the true variance $q(1-q)/\lambda^2$ is
$$
  (\lambda-q)(2-\lambda-q)/\lambda^2\ge462(1-q/\lambda).
$$
The averaged additional term is at most $18/11+3\log21+o(1)$ by the uncertainty bound and integration on a fixed compact interval. Thus (7) follows from $29(.694)+1.1+18/11+3(3.05)+.029<32.1$, with the two logarithm tests checked by rational exponential sums.

Use the live history and the current probe as in cycle overlaps (8)–(9). The row-dependent survival mark can be included in both cut tests. The $10$ matching entries still give average $\bar J\ge e/8-o(1)$ since survival weights are bounded by one and the step-averaged probability of survival stays positive. Equivalently, at each step use the $L^1$ error on label pairs and the load bound before conditioning, then sum. In the chain rule condition on all coordinates and the padded prior transcript. On a live history the same binary relative entropy inequality holds. Summed conditional centering and Cauchy give
$$
 \log M+O(1)\ge I(A;T)\ge D\,\frac{(e/4-\ell/2-o(1))^2}{\bar V+o(1)} .
$$
Indeed the mean covariance is at least $e/4-\ell/2-o(1)$, the active second moment is $\bar V/2+o(1)$ and the mean squared output shift costs at most twice the information per live step. The covariance lower bound stays strictly positive by (7) and $462e/2>32.1$.

By (6)–(7) and $4\cdot29\bar V(\bar H+.001)\le(\bar V+29(\bar H+.001))^2$,
$$
   \liminf\frac{\log M}{\log v_*}\ge
     .999\cdot116\left(\frac{.0357}{32.1}\right)^2
            =\frac{410258331}{2862250000000}>\frac1{7000}.
$$
Here $(.0357-\ell/2)/(32.1-462\ell)$ is minimized at zero on the admissible interval.

## 5. Returning to the square

On the directed mask $d_{bs}\le1-e$, (1) gives a positive proportion of pairs with both directions retained, using the $L^1$ skew and the strict margin $1-e>6/7$. Skew also bounds simultaneous failures by $o(1)$. For (2) we have $R=O(v_*^{1/7000})$. If $K(S)=o(1)$ on a subsequence, apply §4 to a hypothetical positive-density sublist of own multiplicity at most $C v_*^{1/7000}$, for any fixed $C$, using [pair charts §2](../pair-charts.md) for the two active tests. Restriction cannot increase multiplicity. The contradiction gives escape past every fixed multiple of $R$ in occurrence probability. Apply [fresh flip (5)](../fresh-flip.md) as in pair charts to remove the activation. The two orders in square bias §4 supply the first path, and the remaining cuts and insertions are exactly square bias §5. This proves (2). The same transfer applies at any strictly smaller exponent than the multiplicity rate in rare reports.

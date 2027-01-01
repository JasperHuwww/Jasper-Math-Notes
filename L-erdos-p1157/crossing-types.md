# Exact two-sided tests for a fixed number of substitution types

[PROOF, provisional hand proof] This note uses the methods in [Ramsey crossed tensors §§2–5](ramsey/crossed-tensors.md) and checks their applicability to a converse for **one given assignment**. It relates the mixed test there to [pair overlap](crossing-overlap.md). A pair of types unused at any common pivot is harmless. No hypothesis that the entire coarse host has (H) is needed.

## 1. The test

At the chosen orientation write $D,\omega_{A,B}$ as in [crossed tensors (1)–(2)](ramsey/crossed-tensors.md). Explicitly, with uniform means, $\nu_A=n1_A$, $|a|\le\nu_A, |b|\le\nu_B$, take
$$
 D(a,b;f,g)=\mathbb E_{s,x,y,u,v} a(x,y,s)b(u,v,s) f(x,v)g(u,y).
$$
The modulus $\omega_{A,B}(z)$ is the supremum of its absolute value for real unit-bounded crosses with $c(f)\le z$, where $c$ is the cut norm with unit-bounded unary tests. Write
$$
 p(A,B)=D(\nu_A,\nu_B;1,1)=\mathbb E_s d_A(s)d_B(s)
$$
using normalized matching sizes. Thus $\omega_{A,B}\le p(A,B)$ and $p(A,B)^2\le p(A,A)p(B,B)$.

Partition an outer partial Latin table into $k$ types $M_i$ and put the same inner table $U_i$ over every entry of type $i$. Use a fixed $k$, outer order $n\to\infty$ and arbitrary inner order $m$. Let
$$
               T=\bigcup_i M_i\times U_i .
$$
Then $T$ has (H) at the given orientation **if and only if** for every ordered pair $i,j$,
$$
 \lim_{z\downarrow0}\limsup
  \left(p(M_i,M_j)\,\omega_{U_i,U_j}(z)
           +p(U_i,U_j)\,\omega_{M_i,M_j}(z)\right)=0.              \tag{1}
$$
In particular, on a subsequence where all overlaps converge one need test only pairs whose two limits are positive, and then one needs both factor tests in both orders. The result holds at any list of orientations by testing each separately.

For necessity lift a mixed test on either factor, imposing the ordered types on the two arms and using the full arms of the other factor. Cut norm is preserved because the additional endpoint variables can be averaged in the two cut tests independently. The value multiplies by the corresponding overlap of the other factor. Both terms in (1) are therefore at most $\omega_{T,T}(z)$, which tends to zero in the required order by [crossed tensors §2](ramsey/crossed-tensors.md).

## 2. Sufficiency and the compactness input

Work on a subsequence where all overlaps converge. Split the two arms into their $k^2$ type pairs. The absolute integral for one pair is bounded by the product of the two overlaps. Discard vanishing pairs. In a remaining pair both diagonal products of overlaps also have positive limits by Cauchy. Thus (1) supplies the two self estimates **and** both mixed estimates for the pair of inner tables and for the pair of outer tables. Pass to a further subsequence with $m$ bounded or tending to infinity.

Here are details on the use of [crossed tensors §§3–4](ramsey/crossed-tensors.md). At each fixed accuracy $\eta>0$ the two inner arms admit simultaneous bounded comparisons for the displayed two-cross integral, with cap $B_\eta$ independent of both orders. For bounded $m$ use the actual arm densities. In the growing case the following points matter for this application.

* The endpoint partitions are private to the individual signed arm. The one-axis energy argument there gives orthogonal unit-bounded tests on that axis if arbitrarily many refinements are needed. Smoothing each opposite test against the signed arm and its own pivot test gives a Bessel family. Indeed the contraction used for this step is just the partial matching bound at fixed pivot followed by averaging over the pivot. The sine covariance argument against **two copies of the same arm** contradicts its self estimate. The diagonal tests supplied above are therefore sufficient.
* For both arms averaged on their private endpoint classes, the crossed integral equals the original integral with each cross separately averaged in its two incident classes. This follows by independence of the four resampled endpoints, with the pivot still fixed. Such rectangular conditional expectations contract the cut norm. Hence after approximating both crosses by cut steps, the same mixed moduli bound the errors for the unsmoothed and smoothed arms. A term of the expanded step tests leaves just a unary pivot function from the other arm, bounded by one. Thus the endpoint partition accuracy can be chosen **after** the step counts. Finally omitting endpoint classes of measure below $\beta$ costs at most the sum of omitted class measures by the one-endpoint bounds. The resulting cap is $1/\beta$, chosen last.

Apply the comparison to the two inner arms at every ordered pair of outer entries of types $i,j$. The error is at most $\eta$ on integration. The choice of each bounded kernel depends on its own outer entry but does not depend on the other arm. At fixed inner pivot and fixed inner endpoints $y',u'$ of the second cross, draw independent uniform inner values $X_x$ per outer row and $V_v$ per outer column. In the first cross use
$$
               F(x,v)=f((x,X_x),(v,V_v)).
$$
The two bounded arm weights divided by $B_\eta$ then satisfy the mixed outer test conditions, since either one is a function of its own outer triple. This sampling identity holds also when two outer arms coincide. In the sampled box of $F$, unless an outer row or column repeats, the law is the original box law on the product. The repeats have probability at most $2/n$, so $\mathbb E b(F)\le b(f)+4/n$ suffices. As $c(F)^4\le b(F)$, the resulting bound on the pair is
$$
       \eta+B_\eta^2\left(\omega_{M_i,M_j}(t)
                             +\frac{b(f)+4/n}{t^4}\right).
$$
For $c(f)\to0$ let orders tend along the subsequence, then $t\downarrow0$, then $\eta\downarrow0$. This gives the self estimate for $T$ and hence (H). The subsequence argument proves sufficiency as stated. In particular no error of size $\eta B_\eta^2$ is paid.

## 3. Interpretation of the support test

For fixed bounded $m$ the inner moduli automatically vanish uniformly. On any subsequence with fixed inner tables, (1) requires only the outer mixed tests for pairs sharing an inner pivot value of positive degree. At two different recipes a single shared value suffices. With growing $m$ the full normalized overlap takes its place, and the extra inner test can matter even for isomorphic group tables, as in [crossed tensors §6](ramsey/crossed-tensors.md).

For a coarse partial Latin table, the outer mixed tests in (1) have a useful equivalent form. Take an initial rectangle product on the pair of types' endpoints and move its rows by the first type and columns by the second. For all cut-small unit-bounded $f$ and arbitrary unit-bounded $g$, the average box power of $f$ times the moved $g$ must vanish. At fixed pivot the allowed row and column factors in the cut norm of that product are precisely the two independent arm masks in $D$. Thus the mixed cut supremum for given $f,g$ is the mean of these cut norms, including zero on missing endpoints. The comparison $c^4\le b\le c$ proves equivalence. This also explains why the disjoint masks of [crossing masks §3](crossing-masks.md) permit a bad outer mixed test without spoiling fine (H).

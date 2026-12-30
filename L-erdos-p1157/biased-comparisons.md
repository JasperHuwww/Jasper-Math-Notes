# Comparison criteria for partial Latin squares at biased density

[PROOF, provisional hand proof] This note considers a different hypothesis from [comparison parity](comparison-parity.md). The three shadows are cut-uniform at a common fixed density $p\in(0,1)$, possibly far below half. This is an extra assumption at general density. We use no spectral approximation, rate on the cuts or classification of the underlying Latin square.

## 1. Removing the signs

Let $E\subset X\times Y\times Z$ be a partial Latin square of order $n$, with indicator shadows $F,G,H$ and $f=2F-1,h=2H-1$. Each shadow minus $p$ has cut norm $o(n^2)$ in counting units. Write $P_i x=z$ on edges, $A_i$ for the domain and $B_i$ for the image. Suppose $p\ne1/2$. Suppose on a selection $D(i,k)$,
$$
          f(x,k)=c_i(x)s_{ik}h(k,P_i x)
                            \qquad(x\in A_i)                      \tag{1}
$$
apart from $o(n^3)$ errors. All three sign choices in this formula are as in comparison parity. Then on the same selection
$$
          F(x,k)=H(k,P_i x)                                        \tag{2}
$$
apart from $o(n^3)$ errors. The conclusion holds also for arbitrary auxiliary data at a uniform pivot, with probability denominators.

Indeed at each pivot let $d_i=\mathbb E_k D(i,k)$ and $a_i=\mathbb E_k D(i,k)s_{ik}$. Sum (1) on its selection, dividing by $n$. In mean absolute error over $x,i$ on the domain this gives
$$
                   (2p-1)d_i=(2p-1)c_i(x)a_i+o_{L^1}(1).
$$
The first replacement uses the cut of $F$ at each fixed $i$ with the test $D(i,\cdot)$. The second uses that of $H$ with $D(i,\cdot)s_{i\cdot}$ and injectivity of $P_i$. All bounds are uniform over those tests. The nonnegative difference $d_i-c_i(x)a_i$ equals twice the fraction of all probes selected there with negative combined multiplier. Since $|2p-1|>0$ the difference tends to zero in mean. This gives (2). In counting units the additional error bound is proportional to the sum of the comparison errors and $n$ times the two cut errors, divided by $|2p-1|$.

## 2. A local cap and an equality test

More generally assume (2) directly, allowing $p=1/2$. Put
$$
       C_{ik}=n^{-1}\sum_{x\in A_i}F(x,k)H(k,P_i x).
$$
Then $C$ has vanishing cut discrepancy from the constant $p^3$ in probability units, and $D(i,k)(C_{ik}-p^2)=o_{L^1}(1)$. Consequently, uniformly for all $I,K\subseteq Y$,
$$
 \frac1{n^2}\sum_{I\times K}\big(D(i,k)-p\big)
        =-\frac1{p^2 n^2}\sum_{I\times K}(1-D(i,k))C_{ik}+o(1).
                                                                     \tag{3}
$$
In particular the density of any comparison rectangle of fixed positive area is at most $p+o(1)$.

For the cut assertion replace $i\in I$ and the sum over its matching by $G_I(x,z)$, the shadow of the edges with label in $I$. This is an indicator by Latin uniqueness. The remaining integrand is $G_I(x,z)1_K(k)F(x,k)H(k,z)$. Fix $z$ and replace $F$ by $p$ by cut. Next replace $H$ by $p$ by summing first at fixed $x$. Finally $\mathbb E G_I=p|I|/n+o(1)$ by the domain cut. On the selection use (2), and then
$$
       \mathbb E_x F(x,i)F(x,k)=p^2+o_{L^1(i,k)}(1),
$$
by fixing $k$ for one cut and using its degree for the other. These are absolute-mean marginal estimates. They do not require any cut bound for the selection. Subtract the selected contribution to obtain (3).

If a rectangle approaches this cap, then on its two label slots, for all but $o(n^3)$ edge–probe pairs $((x,i,z),k)\in E\times K$ with $i\in I$, the three bits
$$
                        F(x,k),\quad H(k,z),\quad D(i,k)             \tag{4}
$$
are never exactly two ones. Here the count includes a probe as well as an edge, hence the $n^3$ scale. On selected pairs this follows from (2), on unselected pairs from the nonnegative deficit in (3). Conversely, the no-two-ones condition with the same error implies both (2) on this rectangle and saturation by the same calculation using only these indices. The selection restricted to a saturating rectangle has cut discrepancy $o(n^2)$ from $p$ by the complementary-rectangle argument.

This also gives a structural statement. At almost every $k\in K$, take the three vertex sets
$$
       X_k=\{x:F(x,k)=1\},\quad I_k=\{i\in I:D(i,k)=1\},\quad
       Z_k=\{z:H(k,z)=1\}.
$$
Among edges with $i\in I$, membership in any two of these sets forces membership in the third, up to $o(n^2)$ exceptions per typical $k$. Their sizes are $pn+o(n),p|I|+o(n),pn+o(n)$ respectively. The three conditional sets can also be intersected over any fixed number $r$ of typical probes, with corresponding powers $p^r$ in probability. For the sizes use the first and second moments of the common neighbourhood, replacing each factor by cut on the two stars or the complete bipartite graph with two centres. In the latter graph the two centres share probes but no edge is repeated in the formal graph. For closure use the union bound. This implication concerns actual edges only.

## 3. What the four-edge bound adds

Let $N=o(n^3)$ count four-edge sets spanning at most seven points. Under (2), $D$ is asymptotically oriented, in the sense that $\sum_{i,k}D(i,k)D(k,i)=o(n^2)$. Indeed on common rows of two such labels both opposite symbol tests must be positive, apart from the two comparison errors. Typical common-row counts are $(p^2+o(1))n$ by the domain cut. For distinct labels these give a witness at the row, with bounded multiplicity, proving the assertion.

If $D$ saturates on $I\times K$ with $I=K$, then for almost every pivot row $x$ and $i,k\in I$ active there,
$$
                   H(k,P_i x)=D(i,k)
$$
in the aggregate error convention. This follows at once from (4). In particular the directed graph of occupied opposite positions at the row is induced by a single graph on labels, restricted to those active there. The same holds at a fixed symbol with the direction adjusted according to which label supplies the row. When $2p<1$ the number of ordered unconnected pairs within $I^2$ is $(1-2p)|I|^2+o(n^2)$, so an argument requiring a tournament cannot be transferred directly.

For each fixed $\beta>0$ there is an absolute gap below $1/2$ on all rectangles with both sides of size at least $\beta n$, uniform over the possible fixed densities $0<p\le1/2$ **under these cut and witness hypotheses**. Otherwise choose a sequence with those densities tending to $1/2$ by (3) and §1 off the endpoint. At the endpoint or on that diagonal sequence the original flip (1) of comparison parity holds by the half cap, and [comparison saturation (1)](comparison-saturation.md) applies directly to the original signed comparison. This result is an upper bound on the available near-perfect comparisons. It does not show strictness below $p$ for every $p<1/2$, and the cut assumption is not proved here from subcubic witness counts at lower densities.

## 4. Finite accounting

Let $\delta_F,\delta_H$ be the two cut errors from the constant $p$ with set tests and denominator $n^2$. Let $\zeta,\zeta_0$ be the full fractions of failed selected tests in (1), (2) respectively. Write $e$ for the full selected fraction with $c_i(x)s_{ik}=-1$ (including the domain condition). Then
$$
   \zeta_0\le \zeta+e,\qquad
   |2p-1|e\le\zeta+2\delta_F+4\delta_H.
$$
After summing in $k$, the comparison errors cost $2\zeta$. Taking absolute values on the row side costs a factor two for the first cut and at most four for the second with the signed probe test. Multiplying by two for the signs of the shadows and dividing the whole inequality by two gives the displayed constants.

Let $T$ count the exactly-two-ones tests of (4) on $I\times K$, divided by $n^3$, and let $\zeta_0(I,K)$ be the restriction of $\zeta_0$ with the same full denominator. Then
$$
 T=\zeta_0(I,K)+n^{-2}\sum_{I\times K}(1-D(i,k))C_{ik}.
$$
Writing $m=n^{-2}\sum_{I\times K}D$ and $a=|I||K|/n^2$, we have
$$
  |T-\zeta_0(I,K)+p^2(m-pa)|
    \le \zeta_0(I,K)+(3+2p+p^2)\delta_F+p\delta_H.                \tag{5}
$$
Indeed the unselected contribution is the difference of the full rectangle and the selected term. The former has error at most $(1+p^2)\delta_F+p\delta_H$ in the cut calculation of §2. For the latter the error is bounded by the local comparison failures plus $2(1+p)\delta_F$ for the common domains. This proves (5). In particular $C$ only needs the two indicated cuts, with no error term for $G$.

[DATA, 2026-12-28] [Finite checks](code/check_codex_biased_comparisons.py) with seed 12225 verified the error accounting on 11,856 systems, including 35,568 rectangles and 188,669 bit tests. These checks do not infer cut uniformity for a general host.

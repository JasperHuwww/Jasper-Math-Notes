# Sharp dependence on the comparison cap for the common-label test

[PROOF, provisional hand proof] This improves the $C^4$ coefficient of [star integrals §4](crossing-integrals.md) to $C$. We use the comparison at two of four slots, keeping the other two entirely sparse. The improvement also applies to [triangle cubes §2](triangle-cubes.md). The example in §4 attains it at every integer cap.

## 1. Statement

Let $T$ be a partial Latin table on three $n$-sets with $\nu=n1_T$ and $0\le K\le C$ satisfying the catalogue comparison in star integrals §§1–3, for fixed $C\ge1$. Include all single-axis indicators in the catalogue. This adds at most $3\cdot 2^n$ tests. For any partial subtable $P$ and complex arrays of modulus at most one, use the alternating box fourth power $b$ with ambient probability measures, and $f_s$ for the array pulled through the two opposite directions of the matching of $P$ at $s$, zero where undefined. Then uniformly
$$
     \mathbb E_s b(g\overline{f_s})
        \le C\min\{b(f),b(g)\}+o(1),\qquad
                   \|W_P h_f\|_2^2\le C b(f)+o(1).                \tag{1}
$$
In the second conclusion $h_f$ is the alternating product on four corners and $W_P$ averages the simultaneous move on all four corners. We do not require that $K$ itself have endpoint marginals bounded by one. For a table with partial matchings but possible repetition of pairs between labels the argument works if the single-axis masses of $\nu$ are at most one. More generally one needs this only on the axis used in the last step.

## 2. Two sparse slots

Put $\rho=n1_P$. The integral on the left in (1) is
$$
 \mathbb E_{s,(x_i,y_i)_{i=1}^4}
    \prod_{i=1}^4\rho(x_i,y_i,s)
         \ h_g(x_1,x_2,y_3,y_4)\,
               \overline{h_f(x_3,x_4,y_1,y_2)} .
$$
By the separation and completion tests of star integrals §§2–3 we may replace **only** the last two densities by one $0\le R\le K$, at cost $o(1)$. Indeed select the splitting for $P,T\setminus P$. Telescope just these two slots. In each completion test the two unchanged slots have both one-endpoint averages at most one. The other companion is bounded in these averages by $C$ or one. This is precisely the class of tests approximated in that proof. There is no need to realize a second independent copy of the table.

At fixed $s,x_1,x_2,y_1,y_2$ integrate the last two slots. The result is a squared modulus
$$
 \left|\mathbb E_{u} \overline{f(u,y_1)} f(u,y_2)
                          B_{s,u}(x_1,x_2)\right|^2,\qquad
 B_{s,u}(x_1,x_2)=
       \mathbb E_y R(u,y,s)g(x_1,y)\overline{g(x_2,y)} .
$$
It is at most $\mathbb E_u |B_{s,u}(x_1,x_2)|^2$. The new bound has lost its dependence on $y_1,y_2$. Thus the sparse factors integrate out at cost at most one, using partial injectivity. Expanding the last square and integrating $x_1,x_2$ gives the more informative bound
$$
 \mathbb E_s b(g\overline{f_s})\le
    \mathbb E_{y,y'}\left|\mathbb E_x g(x,y)\overline{g(x,y')}\right|^2
               \mathbb E_{s,u} R(u,y,s)R(u,y',s)+o(1).           \tag{2}
$$
Use $R(u,y',s)\le C$ and $R(u,y,s)\le K(u,y,s)$. The positive excess over one of $\mathbb E_{s,u}K(u,y,s)$ has mean $o(1)$ by the unary comparison, since each $y$ of $T$ has degree at most $n$. This proves the bound $C b(g)+o(1)$. Interchange the two pairs of slots and conjugate for the other bound. The second assertion of (1) follows from the rectangle identity $\|W_P h_f\|_2^2=\mathbb E_{s,t} b(f_t\overline{f_s})$ by using the first estimate at each fixed $t$.

## 3. A coefficient depending on one pair of columns

In (2) we can retain the kernel
$$
                D(y,y')=\mathbb E_{s,u} K(u,y,s)K(u,y',s).
$$
Hence a bound $D\le D_0$ up to $o(1)$ in mean positive excess gives the coefficient $D_0$ on $b(g)$. For instance it suffices to have $\mathbb E_{s,u}K(u,y,s)^2\le D_0$ uniformly by Cauchy. The analogous row bound applies by writing the boxes with the two axes interchanged. This test remains meaningful for bounded references whose largest values occur on small sets.

For triangle cubes the pointwise marginal bound on the fractional model also follows directly. Specifying a triple on a forward cube specifies one of the flags in a determined position. The sum of its fractional weights is at most one. On the reverse use the two faces from the main flags at the two allowable pivots. These pointwise bounds bypass even the unary comparison. Thus if $K_*$ denotes the edge cap multiplier in triangle cubes §3, the coefficient in (3) there can be taken to be $K_*$ in place of $K_*^4$. On the sparse examples of [coverage loss §3](triangle-cube-loss.md) the **coefficient** must be at least of order $\epsilon^{-1/2}$.

## 4. Integer caps are attained by partial Latin tables

Fix $q\ge1$ and let $n$ grow through multiples of $q$. Split each axis into $q$ equal classes with tags in $\mathbb Z/q$. Write $i,j,k$ for the row, column and label tags. Use
$$
                    K(x,y,s)=q1_{\{i+j=k\}}.
$$
Build a hypergraph on the three types of vertex pairs, with an edge for each compatible triple of actual vertices. Give each such edge weight $q/n$. Every pair has load one and two distinct pairs have common load at most $q/n$. Apply [catalogue rounding §1](crossing-catalogue.md) on scale $n^2$, with the star catalogue at all three pivots. This gives a partial Latin table $T$ of density $1-o(1)$ agreeing with this $K$ on the catalogue. It contains only compatible triples.

Take $P=T$ and $f=g=\mathrm e(ij/q)$. Orthogonality gives $b(f)=1/q$. At any $s$ the moved array on its domain is $\mathrm e((k-j)(k-i)/q)$. Its ratio to $f$ factors into two unary phases. Thus the left side in (1) is exactly $\mathbb E_s (d_s/n)^4=1-o(1)$, with $d_s$ the matching size. Also $h_{f_s}$ equals $h_f$ on the active rectangles. Their average uncovered mass tends to zero, so $\|W_P h_f\|_2^2=1-o(1)$. Both coefficients are sharp at $C=q$, even for simultaneous comparisons at all three pivots. This does not claim existence of full Latin completions of the rounded tables.

## 5. From qualitative (H) and an upper box condition

There is a shorter route for the coefficient alone which needs no catalogue. Suppose $T$ has qualitative (H) at the given pivot and for some fixed $C>0$
$$
 r_n=\sup_{I,J,S}
        \left(\mathbb E(\nu-C)1_{I\times J\times S}\right)_+=o(1).
                                                                    \tag{3}
$$
This is the input in [crossed comparison §1](ramsey/crossed-comparison.md). Then (1) holds with the sharper coefficient
$$
                              \min(C,C^4) .                        \tag{4}
$$
Here and in §1 the errors are additive, so no division by very small box powers is implicit.

First, the left side in (1) for $P\subset T$ is bounded above by that for $T$. For each label, restricting a matching to a submatching restricts the product to a rectangle. Its box fourth power cannot increase, by contraction of Schatten norms on both sides. Work therefore with $T$.

Given arrays $f,g$, take common row and column partitions of at most $M_n\to\infty$ classes each, with $M_n^2 r_n=o(1)$, such that the two conditional averages $f_0,g_0$ have errors of cut norm $o(1)$. For clarity, if either residual has cut error above $\xi$, refine by the witnessing row and column sets. The sum of the two squared conditional norms increases by at least $\xi^2$ and is bounded by two. This yields the required partitions by a slow diagonal. Hence the errors also have box fourth power $o(1)$ by freezing two opposite coordinates and testing the remaining corner, with constant factors for complex tests.

Write $\mathcal B(f,g)=(\mathbb E_s b(g\overline{f_s}))^{1/4}$. It is a seminorm in either variable separately by the Schatten and $L^4$ triangle inequalities, and symmetric by the matching involution. If one array has vanishing box power and both are bounded, then $\mathcal B$ tends to zero by (H) and Cauchy applied to $\langle h_g,W_T h_f\rangle$. Thus replacing $f,g$ by $f_0,g_0$ costs $o(1)$, also in their individual box powers.

Keep $s$ exact. Replace $\nu$ on **all** four slots by $K=\mathbb E(\nu\mid\mathcal X,\mathcal Y,s)$ on these parts. This is an identity since both arrays are steps. Each of the two one-endpoint averages of $K$ is still at most one at each $s$. Clip $K$ at $C$. Its $L^1$ loss is at most $M_n^2 r_n$, by selecting on each pair of parts all labels where the cap was exceeded. The integral changes by at most four times this loss since the other slots have mass at most one per label. Apply the proof of (2) to this clipped model. It uses only one-endpoint bounds in the first two slots, giving the coefficient $C$. The direct four-weight proof in star integrals §4 on the very same model gives $C^4$. This proves (4), including the walk conclusion. The proof does not invoke trilinear compactness.

## 6. Exact characterization by bounded partitions

In fact at any prescribed coefficient $D\ge0$, the uniform inequality
$$
              \mathcal B(f,g)^4\le D\min(b(f),b(g))+o(1)           \tag{5}
$$
is equivalent to **both** of the following properties.

* The sequence has qualitative (H).
* For every fixed $M$, (5) holds uniformly for $f,g$ constant on a common grid with at most $M$ classes on each side.

The forward implication uses $g=f_t$ at fixed $t$ in (5), followed by averaging. Conversely choose $M_n$ growing slowly so that the second property has vanishing error there. Apply the first half of the proof of §5, stopping at $f_0,g_0$. This proof does not assume (3). The finite-grid test uses only the actual histograms of pairs of parts in each matching, with the label kept exact. For instance (2) on every such histogram kernel gives a sufficient criterion via the averaged column products in §3. This separates the qualitative small-input requirement from the best additive-error coefficient on nonvanishing inputs.

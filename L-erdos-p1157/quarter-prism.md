# A sharp quarter bound on ambient prisms

[PROOF, provisional hand proof] The new inputs are the two simultaneous rules of [grid switching §5](grid-switching.md) and the residual classes of its §1. The scalar estimate was proved in [switching moment §2](switching-moment.md) for a different hypothesis at half density.

## 1. Statement

Let $T$ be an arbitrary order-$m$ partial Latin table. Put $P(T)=m^{-4}\sum_\omega m_T(\omega)^2$ for the unrestricted triangle multiplicities in [two pivot prisms (1)](two-pivot-prisms.md). Suppose either

* $T$ has $o(m^4)$ grids, or
* a mark $E\subseteq T$ has $o(m^4)$ grids and in **each** vertex part the normalized marked degrees are at least $1/2$ in mean deficit.

Then
$$
                         P(T)\le 1/4+o(1).                         \tag{1}
$$
In the second case the moment still uses the entire table. In particular with fixed slack above $1/4$ this gives $\Omega(m^4)$ grids in any mark satisfying the degree requirement and hence the hereditary and simultaneous fixed-palette conclusions of [grid transfer](ramsey/grid-transfer.md) and [grid crosses](ramsey/grid-crosses.md). For just one cut lower bound use [two pivot prisms §1](two-pivot-prisms.md). The sharpness statement below concerns the grid-sparse whole-table case.

## 2. Two capacities per cell

In the first case take $E=T$. In each part $U$ use the signing and residual of grid switching. At a given vertex write $p$ for the proportion of signed cells and $t$ for the proportion of residual cells, always in units $m$. In the second case $t\le1/2$ in mean positive excess by the marked degrees. In the first case $t=0$.

For an actual cell $e$ incident to this vertex define $c_U(e)$ as follows. On signed cells it is the fraction of cells of its sign **among signed cells** there. On a residual cell use $c_U(e)=1/2$. Let $d_U^+(e),d_U^-(e)$ be the fractions in units $m$ of partners allowed at $e$ by the positive and negative rules respectively. On signed cells these are $p c_U(e),p(1-c_U(e))$. On residual cells both equal $t$. Consequently
$$
           d_U^+\le c_U,\qquad d_U^-\le 1-c_U                     \tag{2}
$$
in mean positive excess on actual cells with mass $m^{-2}$ per cell. For every $g$ with $xg(x)+(1-x)g(1-x)=0$ on $[0,1]$,
$$
                     \sum_{e\in T}g(c_U(e))=0                    \tag{3}
$$
exactly. Normalizing by the signed subset in the definition of $c_U$ is important to this cancellation.

Keep just the representations satisfying the negative rule at all three internal intersections. The ordered prism mass lost is $o(m^4)$ by grid switching, since violations were counted with every possible second representation. Write $m'$ for the remaining multiplicities. For a retained triangle $\tau$ let $e_U(\tau)$ be its cell containing the outer vertex in $U$. Let $\alpha_U(e)$ be the number of retained triangles having $e_U=e$. At fixed $e$ the other arm through either of its two internal vertices determines the entire triangle. Therefore if $\{U,V,W\}$ is the set of parts, we have
$$
            \alpha_U(e)/m\le\min(d_V^-(e),d_W^-(e)).
$$
At a fixed tip each choice of partner cell in role $U$ gives at most one partner triangle. Except for $o(m^4)$ ordered pairs, these cells must pass the positive rule. Thus in units $m^{-3}$ per retained triangle,
$$
        \sum_{\tau}m^{-3}
            \left(m'(\omega_\tau)/m-d_U^+(e_U(\tau))\right)_+
                   =o(1).                                        \tag{4}
$$
No degree or cut estimate on the unmarked portion is needed.

## 3. Bounding the moment

Write $\int_T$ for summation with cell masses $m^{-2}$. Then
$$
 \begin{split}
 3P(T) &\le \int_T\sum_U d_U^+\alpha_U/m+o(1)\\
       &\le \int_T\sum_U c_U\min(1-c_V,1-c_W)+o(1)\\
       &\le (3/4)|T|/m^2+o(1).                                   \tag{5}
 \end{split}
$$
In the last line use (3) and [switching moment (5)](switching-moment.md), which is the scalar inequality
$$
     \sum_U c_U\min(1-c_V,1-c_W)
        +\sum_U (1-c_U)(c_U-1/2)|c_U-1/2|\le 3/4 .
$$
Equality in the scalar inequality holds only at the triple $(1/2,1/2,1/2)$. This proves (1), including the density factor of (5).

## 4. What equality forces

Assume $P(T)\to1/4$. We have $|T|=(1-o(1))m^2$. By compactness in the scalar inequality and equality in (5), on actual cells in mean absolute error,
$$
            c_U=1/2+o(1),\qquad \alpha_U/m=1/2+o(1),\qquad
            d_U^+=1/2+o(1).                                      \tag{6}
$$
Indeed the upper estimates for the first two factors $d_U^+,\alpha_U/m$ both tend to $1/2$ in positive excess, and the sum of their three mean products tends to $3/4$. In the marked case at least half the cells at a typical vertex are signed in full units, up to $o(1)$. Applying $d_U^+=p c_U$ on the signed subset of that vertex gives $p=1+o(1)$ in mean. More explicitly $\int_T1_{\rm signed}|1-p|\le 2\int_T(|c_U-1/2|+|d_U^+-1/2|)$, and the left side equals $\mathbb E p(1-p)$. The whole-table case follows directly. Thus we can give all residual cells arbitrary signs at a cost of $o(m^2)$ cells in each projection.

The retained triangle list has mass $1/2+o(1)$ in $m^3$ units, by summing $\alpha_U$. By (4) and (6),
$$
                 m'(\omega_\tau)/m=1/2+o(1)                       \tag{7}
$$
in this triangle measure in absolute mean. The upper error follows first, since each cell is used at most $m$ times per role. The lower error follows by the moment. For each of the three internal tests separately, negative sign product has probability $1/2+o(1)$ on uniform independent internal vertices by (6) and near-fullness. Indeed at one pivot the two incident cells are sampled independently with the full denominators, and missing the other pair costs $o(1)$. The retained list is contained in each of these tests up to $o(m^3)$ errors. All three tests therefore agree almost everywhere.

## 5. The binary classes and a point prediction

Write the three sign readings on actual cells in pairs of coordinates as
$$
    a(r,t),\,a'(r,z)\quad\text{at }X,\qquad
    b(r,t),\,b'(t,z)\quad\text{at }Y,\qquad
    c(r,z),\,c'(t,z)\quad\text{at }Z.
$$
Extend arbitrarily at holes. For independent uniform $r,t,z$,
$$
                 a(r,t)a'(r,z)=b(r,t)b'(t,z)=c(r,z)c'(t,z)        \tag{8}
$$
outside probability $o(1)$. From the equality of the first and third products, freeze a typical $z$ to write $a(r,t)=u(r)\lambda_Y(t)$ with $o(1)$ error. From the first and second freeze a typical $t$ to write $a'(r,z)=v(r)\lambda_Z(z)$ with the same error. These are products of single-variable signs. On actual cells the two readings of $a$ agree, and each reading uses a different pair of coordinates, so the two factorizations still hold there in mean. With $\lambda_X=uv$ this gives
$$
                \lambda_X(r)\lambda_Y(t)\lambda_Z(z)=1
                               \quad\text{on almost all cells}.  \tag{9}
$$
The $Y,Z$ signs are balanced up to $o(1)$ by the near balance at a typical $r$. The $X$ signs are balanced by (9) and near-fullness on $YZ$. On the independent internal vertices the product on the left of (9) equals the first product of (8) almost everywhere. The retained set thus coincides up to $o(m^3)$ errors with the negative products. Its outer vertices have signs opposite to their respective inner vertices, up to the same error, by applying (9) three times.

Fix any sign triple $(i,j,k)$ of product $+1$ for the cell $(r,t,b)$, so the other internal variable $a$ in the notation (1) of two pivot prisms has sign $-k$. For uniform $r\in X_i,t\in Y_j,a\in Z_{-k}$,
$$
                    T(r,t)=B(P_a t,P_a r)                         \tag{10}
$$
with probability $1-o(1)$, for some function $B:X_{-i}\times Y_{-j}\to Z_k$. Here $P_a$ interchanges row and column using the matching of $a$. **The function $B$ has no requirement of being the actual table.**

To see this, discard all the exceptional incidences and triangles just identified. For a fixed exterior pair $(x,y)$ of signs $(-i,-j)$ the remaining triangles with outer label of sign $k$ use distinct $a\in Z_{-k}$. Their total number is at most $(1/2+o(1))m$. By (7), in triangle measure almost all of them have a class of size $(1/2+o(1))m$ with the same outer label. Discarding $o(m^3)$ triangles preserves (7) for the recomputed counts because each deletion decreases the squared sum by at most $2m$. Taking the largest class at each pair recovers the label on all but $o(m^3)$ triangles. The fixed sign triple accounts for $(1/8+o(1))m^3$ possible independent inputs, and almost all are retained. This proves (10).

## 6. Sharpness for grids

The doubled noncommutative groups of [grid transfer §5](ramsey/grid-transfer.md), with ground groups $S_3^d$, have $o(m^4)$ grids. At every actual tip $(x,y,T(x,y))$ each of the $m/2$ labels of the opposite class supplies a representation, by the mixed intercalates in [four charts §6](four-charts.md) or by direct substitution in that table. Hence $P\ge1/4$. This proves that (1) is sharp for grid scarcity alone. It does not supply a near-half mark of subcubic four-cell count.

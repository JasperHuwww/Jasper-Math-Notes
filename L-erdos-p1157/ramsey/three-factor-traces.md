# Three return traces suffice for the marked square test

[Provisional hand proof for independent challenge, especially the order of the two Cauchy steps.] We keep the original two matched tests through the first squaring, attaching one as a diagonal matrix to a matching. This lowers the order of the required moment of the empirical return count in [matching traces](matching-traces.md) from four to three. All bounds below use real tests.

## 1. Consequences

Let a partial Latin table of order $m$ have any prescribed full Latin fillings of order $h$, with $m,h\to\infty$. Within every occupied cell relabel a common axis, taken here as the pivot. Either hypothesis suffices for the two-way profile comparison of [overlapping moves §1](overlapping-moves.md) in this orientation with probability tending to one.

* Any three or fewer different cells within each pivot matching have independent permutations, with eight-point uniformity in each, and $h=o(m)$.
* Any two different cells within each pivot matching have independent permutations, with eight-point uniformity in each, and $h^2=o(m)$.

Arbitrary dependence **between** the matchings is allowed here. The other two orientations can be added simultaneously under the separate incident relative permutation hypothesis of [duplicated coordinates §7](duplicated-coordinates.md). In particular all three conclusions hold jointly for globally three-wise or pairwise independent full uniform permutations under the respective size conditions. The transfer includes the fixed-positive-density supersaturation implication at the specified orientations and negligible actual intercalate mass. The template coupling of overlapping moves §5 gives the corresponding supersaturation implication for prescribed partial fillings when the hypotheses hold for global three-wise or pairwise independent permutations, using $2h$ in place of $h$.

Together with [pivot obstruction §8](pivot-obstruction.md) this gives a sharp growth boundary for **universal profile comparison** with three independent full uniform permutations on Boolean orders. For $h=o(m)$ it holds, while along any subsequence with $h/m$ bounded below it can fail with at most 37 colours, even on Boolean addition fillings over Boolean addition. The comparison is uniform over all colourings of each fixed finite palette. Failure of profile comparison at bounded positive ratios does not yet imply failure of the cubic lower bound there. For subcubic examples at $h/m\to\infty$ see [triangle law §6](triangle-law.md).

## 2. Deterministic notation at one pivot

Fix a base pivot $s$, and identify its matching with an index set $I$ of size at most $m$. Use $\mathbb E_i=m^{-1}\sum_{i\in I}$ and the same convention for $i',j,j'$. These are subprobability averages. All internal variables are uniform on $[h]$. Let $H_{i,a}$ be the physical row-to-column permutation in cell $i$ at internal pivot letter $a$. Write $H^+_{i,a}=H_{i,a}$ and $H^-_{i,a}=H_{i,a}^{-1}$, using the same notation for pushforward matrices. Denote the averaging matrix from one copy of $[h]$ to another by $J$. Vector norms are normalized in counting measure of total mass one, and traces are ordinary unnormalized traces.

For $w=(a_1,b_1,\ldots,a_k,b_k)$ consisting of independent uniform letters put
$$
 F_i^\pm(w)=\operatorname{tr}\prod_{\ell=1}^k
              (H_{i,a_\ell}^\pm)^* H_{i,b_\ell}^\pm,\qquad
 A_\pm(w)=\mathbb E_i(F_i^\pm(w)-1),\qquad \rho=|I|/m .
$$
Here $F_i^\pm$ counts fixed points on the **full** space and $F_i^\pm-1$ is the trace on the centred space. Equivalently use $H^\pm-J$ at every step to obtain the latter trace. In particular $A_\pm\ge-\rho$, and the two empirical variables have identical word laws by a cyclic shift. Set
$$
 L_s=\mathbb E_w |A_+|,\qquad
 D_s=\mathbb E_w(\rho+A_+)^2 |A_-| .                             \tag{1}
$$
Neither depends on any of the colour tests.

Write a square count above this matching as
$$
 \Lambda_s=\mathbb E_{i,j,a,x,y}
     u_i(a,x)v_j(a,y) f_{ij}(x,y)
              g_{ij}(H^+_{i,a}x,H^-_{j,a}y),                    \tag{2}
$$
where all functions are bounded in absolute value by one. The two matched cells use a row in $i$ and a column in $j$, the pivot letter is shared, and the crossed endpoints are displayed in column-row order in $g$. Their actual labels are determined within each cross, so the two cross tests really do depend only on the indicated endpoints for this fixed matching. Put the tests equal to zero at holes. Set
$$
 C_s(g)=\sup_{\alpha,\beta,\psi}
  \left|\mathbb E_{i,j,X,z} \psi_{ij}\alpha_i(X)\beta_j(z)
                                                   g_{ij}(X,z)\right|
$$
with all three tests bounded by one. In the actual application $C_s(g)$ is bounded by the single global vertex cut $\mathcal C(g)$ with arbitrary weights on base cells. Indeed each of the two base endpoint names can be identified with its unique incident index in $I$. Extend by zero off the two lists. A pivot-dependent choice of tests in the supremum is harmless.

## 3. Two deterministic trace bounds

For arbitrary $|\omega(a)|\le1$ the same for all $i$ in the average,
$$
  \mathbb E_i\left\|\mathbb E_a \omega(a)(H^+_{i,a}-J)\right\|_{\rm op}^{2k}
                           \le L_s .                            \tag{3}
$$
Expand the trace of the $k$th power of the Gram matrix. At word $w$ the weight is $\prod_\ell\omega(a_\ell)\omega(b_\ell)$ multiplying the centred trace. Sum over $i$ first, then bound the weighted average by $L_s$. The weights can depend on the entire collection of permutations.

Put $U_{i,a}=H^+_{i,a}\operatorname{diag}(u_i(a,\cdot))$ and
$$
 P_{ii'j}=\mathbb E_a U_{i,a}\otimes U_{i',a}
                                     \otimes (H^-_{j,a}-J).
$$
Then
$$
                 \mathbb E_{i,i',j}\|P_{ii'j}\|_{\rm op}^{2k}
                            \le D_s .                            \tag{4}
$$
Indeed in the same trace expansion let $B_i(w)$ be the trace of the word using $U_{i,a}$ throughout. This word follows the same underlying permutation as in $F_i^+$, with a product of bounded factors on each path. Thus $|B_i(w)|\le F_i^+(w)$. Averaging the three indices with replacement, the mean trace is exactly
$$
   \mathbb E_{i,i',j}\operatorname{tr} (P_{ii'j}^*P_{ii'j})^k
                =\mathbb E_w(\mathbb E_i B_i(w))^2 A_-(w).
$$
Taking absolute values after the index averages proves (4). The factorization only uses that the same $u_i$ occurs for every $j$ and that all three indices range freely. It needs no stochastic independence, even when some indices coincide.

## 4. The square bound

We claim the finite estimate
$$
           |\Lambda_s|^2\le D_s^{1/(2k)}
                    +\left(C_s(g)+L_s^{1/(2k)}\right)^{1/2}.     \tag{5}
$$
Cauchy in $j,a,y$ drops $v_j$. The resulting upper bound is the average of
$$
 \left(\mathbb E_{i,x} u_i(a,x) f_{ij}(x,y)
                    g_{ij}(H^+_{i,a}x,H^-_{j,a}y)\right)^2 .
$$
In the expanded square replace the common $H^-_{j,a}y$ by a single independent uniform $z$, still common to both copies. Call the resulting nonnegative expression $M$. The difference before and after the replacement is the mean over $i,i',j$ of a matrix coefficient of $P_{ii'j}$ from
$$
        f_{ij}(x,y) f_{i'j}(x',y)
              \quad\text{to}\quad g_{ij}(X,z)g_{i'j}(X',z).
$$
Both vectors have norm at most one. Hence the absolute error is at most $D_s^{1/(2k)}$ by (4).

Define $w_j(a,y,z)$ to be the inner average after that replacement, with $z$ fixed. It is bounded by one. Using one copy as a test gives
$$
  M=\mathbb E_{i,a,x}u_i(a,x)\mathbb E_{j,y,z}
                 w_j(a,y,z) f_{ij}(x,y) g_{ij}(H^+_{i,a}x,z).
$$
Use Cauchy to drop $u_i$. In the resulting square replace the common $H^+_{i,a}x$ by a single independent uniform $X$. To bound the difference, fix $j,y,z,j',y',z'$ and set
$$
                         \omega(a)=w_j(a,y,z)w_{j'}(a,y',z').
$$
This is common to all $i$ in (3). In particular the dummy index used to **define** $w_j$ was summed over, with no exclusions depending on the outer $i$. The coefficient on the input side is $f_{ij}(x,y)f_{ij'}(x,y')$, and on the output side it is $g_{ij}(X,z)g_{ij'}(X,z')$. Both have norm at most one. By (3) the error is at most $L_s^{1/(2k)}$. We have shown
$$
 M^2\le L_s^{1/(2k)}+
  \mathbb E_{i,a,x,X}\left(\mathbb E_{j,y,z}
                  w_j(a,y,z) f_{ij}(x,y) g_{ij}(X,z)\right)^2 .
$$
By Jensen move the $y$ average outside the square, using the common indexing $[h]$ in all column copies. For fixed $a,x,y$, let $b_i(X)$ be the remaining $j,z$ average. Then $|b_i|\le1$ and $\mathbb E_{i,X} b_i(X)^2\le C_s(g)$ by using $\alpha_i=b_i$, $\beta_j(z)=w_j(a,y,z)$ and $\psi_{ij}=f_{ij}(x,y)$. This proves (5). Interchanging the endpoint roles bounds the other diagonal test as well.

## 5. From cubic moments to all tests

Average over base pivots with the full denominator $m$. Suppose that
$$
                  \mathbb E_{s,w} |A_+(w)|^3=o(1).               \tag{6}
$$
The same holds for $A_-$, so $\mathbb E_s L_s,\mathbb E_s D_s=o(1)$ by Hölder. Formula (5) gives the diagonal bound with modulus $\mathcal C(g)^{1/4}+o(1)$ for the normalized count by Jensen. The weighted vertex discrepancy follows already from (3). At a fixed $s$ use the vertex test on the pivot as $\omega(a)$ and the two endpoint tests as unit vectors in (3), allowing a weight on each matching cell. Subtracting $J$ subtracts the product of the three marginals. The error is at most $L_s^{1/(2k)}$. The two deterministic comparisons and supersaturation implication of [lift profiles §§2,6–7](../lift-profiles.md) now apply. This statement uses (6) only in mean, with no conditioning on actual colour tests.

For the random laws of §1 choose $k=4$. Let $\mathbf E$ include relabellings and the word. The proof of [matching traces (1)–(5)](matching-traces.md) with $k=4$ gives, uniformly in $s$,
$$
 \mathbf E A_+^2\le h/m+C h^{-2},\qquad
 \mathbf E A_+^3\le h^2/m^2+C h^{-1}\quad\text{under the triple hypothesis}.     \tag{7}
$$
In detail, for $d=2,3$ the tensor trace for any list with a singleton has expectation at most $C h^{d-4}$ by [overlapping moves (1)](overlapping-moves.md), $C=7!!\,4^3$. The single pivot permutation is linear in that move. The other labelled cells on the list are fixed in the calculation. The trace moment transfers by eight-point uniformity. A doubled name and a singleton still have this bound. For coincident lists use $\mathbb E_w(F_i^+-1)^2\le h-1$ and $\mathbb E_w|F_i^+-1|^3\le h(h-1)$, with list masses at most $1/m$ and $1/m^2$ respectively.

Under three-cell independence use $|A|^3\le A^3+2A^2$ for $A\ge-1$. Under two-cell independence use $|A|^3\le h A^2$. Thus (7) gives (6) in expectation in the respective regimes and Markov gives the high-probability conclusion. The estimates concern the actual matchings, uniformly for the adaptive bounded tests above.

## 6. Finite checks

[Integer checker](check_three_factor_traces.py), seed 11571369. Direct expansions and sparse integer matrix powers agree on 210 signed traces, including 174 with repeated cells, across 12 small matchings. The word enumeration has 3,966 words and checks both directions. The checker verifies the exact residuals at the two replacements in §4, with nonzero first and second errors on 9 and 12 tables respectively. It also checks 212 adaptive word bounds and 210 explicit cut witnesses. These are finite identities, with no numerical extrapolation to (6).

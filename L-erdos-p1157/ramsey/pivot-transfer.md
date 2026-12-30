# Spectral transport through the path rectangles

[PROOF, provisional hand proof for independent audit] We continue [octahedron diamonds §§4–5](octahedron-diamonds.md) and [scale transfer](../scale-transfer.md). Section 1 sharpens the two-sign criterion at arbitrary $Q_*$. Sections 2–4 give a two-way identity for the singular energies of the two product families in the small path-error case. The latter hypothesis is essential to the proof there. None of the arguments assumes a quadratic count.

Use the half setting, output $Y$ and $N=o(n^3)$ as in [centre split §1](../centre-split.md). Keep full denominators in all zero-padded matrices. Write $\lambda_i(A)=\sigma_i(A/n)$ in decreasing order, $B_A(k)=\sum_{i\le k}\lambda_i(A)^2$, and $A^{[k]}$ for the leading $k$ terms restored to entry scale. All inner products and squared norms use uniform probability unless otherwise stated. For $g$ a separated rank means $\sqrt{k}\lambda_{k+1}(g)=o(1)$. Padding by zeros is allowed.

## 1. Truncating both factors in the outer comparison

Use the triangles
$$
   (a,s,t),(r,b,t),(r,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0,
$$
the matching $P_b:A_b\to B_b$ with inverse $T_b$, and
$$
 Q_\tau=2\mathbb E_p 1_{A_b}(p)g(p,c)g(a,P_b p),\qquad
 Q_*=n^{-3}\sum_\tau Q_\tau,\qquad M=n^{-3}\sum_{a,b,c}m(a,b,c)^2.
$$
Here $m$ counts triangles at the indicated outer triple. Suppose $k$ is separated and $M=o(k)$. Put $D=g^{[k]}$, $B=B_g(k)$. Then
$$
           n^{-3}\sum_\tau (|Q_\tau|-B)_+=o(1),
       \qquad n^{-3}\sum_\tau |Q_\tau|\le B/8+o(1).              \tag{1}
$$
In the first assertion the excess over the moving bound tends to zero in mean. This gives a pointwise upper bound outside a negligible mass with a slowly vanishing tolerance.

Indeed take $M\ll v\ll k$ with both ratios tending to zero. The mass of triangles at $m>v$ is at most $M/v$. Each term in the two-factor telescoping replacement of $g$ by $D$ is bounded by two by the row and column norm bounds for orthogonal projections. For a residual $g-D$ in the first position and fixed $a,b$, the squared sum of the comparison over $c$ is at most $4n\lambda_{k+1}(g)^2$. This uses the operator bound and a second vector of normalized norm at most one. For a residual in the second position, fix $b,c$ and sum over $a$. Thus on $m\le v$ the normalized second moment for either error is at most $4v/k$. Both errors tend to zero in triangle mean absolute value.

The two remaining restricted squared norms satisfy
$$
 \mathbb E_p F(p,b)D(p,c)^2=B/2+o_{L^1(b,c)}(1),\qquad
 \mathbb E_z H(b,z)D(a,z)^2=B/2+o_{L^1(a,b)}(1).                 \tag{2}
$$
For the first identity test by an arbitrary bounded sign on $b,c$. At fixed $b$ the restriction of $D$ with this column weight has rank at most $k$ and norm at most one. Replacing $D^2$ by $Dg$ therefore costs at most $\sqrt k\lambda_{k+1}(g)$ in the tested average. Replace $F$ by $1/2$ using its normalized operator discrepancy at each $c$, since the column of $Dg$ has norm at most one. The column mean of $Dg$ equals the squared column norm of $D$, which is $B+o_{L^1(c)}(1)$ by [one product §2 (4)](one-product.md). The second assertion follows on interchanging the axes. Either pair $b,c$ or $a,b$ occurs at most $n$ times in the list. Hence twice the absolute inner product is at most the sum of these squared norms, giving (1) by the triangle mass $1/8+o(1)$. No uniform bound on the individual entries of $D$ is used.

For every fixed $L>0$ put $b_L=\sum_{\lambda_i(g)>L/\sqrt n}\lambda_i(g)^2$. We obtain
$$
 \boxed{\quad K_+=o(1)\ \Longrightarrow\ \liminf b_L\ge1/3,\qquad
    K_{\min}=o(1)\ \Longrightarrow\ \liminf b_L\ge 1/1200^2.\quad} \tag{3}
$$
Indeed [octahedron diamonds (6)](octahedron-diamonds.md) gives $M=o(n)$. On a fixed-sign vanishing subsequence choose $k_0=o(n)$ much larger than $M$. For the minus case enlarge $k_0$ if necessary to at least $\lfloor n/l_n\rfloor$ with $l_n\to\infty$ chosen slowly enough for the left side in [scale transfer (1)](../scale-transfer.md) to be at least $1/288-o(1)$, as in its §5. Choose a separated $k\ge k_0$ still $o(n)$ by the dyadic argument of [one product §2](one-product.md). Since $B\le b_L+kL^2/n$, it suffices to bound $B$. For the plus case use $Q_*\ge1/24-o(1)$ by [centre split (1)](../centre-split.md) and (1) above. For the minus case the paired-product estimate of [scale transfer (1)](../scale-transfer.md) gives
$$
           1/288 \le 4\sqrt B+(17/16)B+o(1).
$$
At $\sqrt B=1/1200$ the right side without the error is strictly smaller than $1/288$. This proves (3), taking a further fixed-sign subsequence at the lower limit if necessary. The localization in scale transfer §6 also applies to the improved constants since the ranks here are separated.

## 2. Computing the coverage in the opposite direction

Use
$$
 U_a(p,s)=F(a,s)f(p,s)g(p,P_s a),\qquad m_a(p)=2\mathbb E_s U_a(p,s).
$$
A path is indexed by $a,j,p,s$ satisfying
$$
  u=P_j a,\quad z=P_j p,\quad x=T_s u,\quad
          F(a,s)=1,\quad G(p,u)=0,                               \tag{4}
$$
where all maps must be defined. Write $\int_{\rm path}$ for the sum with denominator $n^4$. At fixed $a,j$ this is a rectangle on $p,s$ and an injectively relabelled rectangle on $x,z$ up to transpose. The number of paths with $U_a(p,s)\ne g(x,z)$ is at most $(E_X+o(1))n^4$ by [missing paths §§2–3](../missing-paths.md), in the dual orientation. Indeed the triangle is $(x,s,u),(a,j,u),(a,s,P_s a)$ and the test edge is $(p,j,z)$. Its three holes and the equivalence $G(p,u)=0\iff G(a,z)=1$ outside the exceptional angles have the error count of [octahedron diamonds §5.1](octahedron-diamonds.md). We write $E_X+E_Z=\Delta=Q_*/4+4K_-+o(1)$ in this note, absorbing negligible angle errors.

The forward weight of $(a,p,s)$, with denominator $n$ over $j$, is
$$
     F(a,s)(1-m_a(p))/16 + o_{L^1(a,p,s)}(1).                   \tag{5}
$$
This was shown by the two cut estimates in octahedron diamonds §5.1. In the other direction the weight of $x,z$ with denominator $n^2$ is
$$
                      1/32+o_{L^1(x,z)}(1).                      \tag{6}
$$
There is **no** assumption on $\Delta$ in these two formulae.

Indeed fix $x,z$ and choose $u,j$. Write $s$ for the label at $x,u$, $p=T_j z$ and $a=T_j u$. In (4) replace $F(a,s)$ by $1-F(x,j)$ using the flip at $u$. Each failed flip has at most $n$ choices of $z$. The weight becomes
$$
   \mathbb E_j H(j,z)(1-F(x,j))\,
           \mathbb E_u G(x,u) H(j,u)(1-G(T_j z,u)).
$$
The inner average on $H(j,z)=1$ is $1/8+o_{L^1(x,j,z)}(1)$. First remove $G(x,u)$ by cut at fixed $j,z$, in absolute mean over $x$. Then average $H(j,u)(1-G(p,u))$ using the common-neighbour estimate at $j,p$ and the injection $z\mapsto p$. The remaining average of $H(j,z)(1-F(x,j))$ is $1/4+o_{L^1(x,z)}(1)$ by cut, proving (6).

In particular for a separated rank and $D=g^{[k]}$,
$$
                     \int_{\rm path} D(x,z)^2=B_g(k)/32+o(1).   \tag{7}
$$
First replace $D^2$ by $Dg$ by the rank bound on the rectangle at $a,j$. The latter product has norm at most one, so bounded $L^1$ errors in (6) suffice by Cauchy–Schwarz. This order of replacement is needed for an unbounded projection.

### 2.1. Improving the common lower bound

We can improve the second constant in (3) to $1/23^2$. Use the same separated rank as there. For $K_-=o(1)$, let $\mathcal L$ be the family in the proof of [octahedron diamonds §5.3](octahedron-diamonds.md), with $m\ge l_n$ and $d_{bs}\ge-\eta_n$. Put $\rho=|\mathcal L|/n^3\le1/8+o(1)$. Use the matrices $C^{ab}(p,s)$ of [scale transfer §3](../scale-transfer.md), with column $1_{A_b}(p)g(p,c)g(a,P_b p)$ at a selected triangle, zero otherwise. The full multiplicity gives rank at most $k$. The letter $b$ is averaged independently of the path letter $j$.

The following norm computation holds even for arbitrary selections:
$$
          \mathbb E_b\int_{\rm path} (C^{ab}(p,s))^2
                             =\rho/32+o(1).                      \tag{8}
$$
In (5) the square contributes $F(p,b)$ on the selected columns. At each $a$ the replacement by $1/2$ in the $p$ average against $1-m_a(p)$ has negligible absolute mean error over $b$ by cut. The remaining $\mathbb E_p m_a(p)$ tends to zero in absolute mean over $a$. Indeed $\mathbb E_p f(p,s)g(p,t)$ tends to zero in absolute mean over $s,t$ by cut, and each $s,t$ determines at most one $a$. This proves (8).

The pairing against $g(x,z)$ on the path equals the pairing against $D(x,z)$ up to $o(1)$, since the rank-$k$ matrix $C^{ab}$ is restricted to a rectangle at fixed $a,j,b$. Cauchy–Schwarz with (7)–(8) bounds its absolute value by $\sqrt{\rho B}/32+o(1)$. Restoring $U_a$ costs $2E_X+o(1)$. Multiply by 16 and remove $m_a$ as in [scale transfer (5)](../scale-transfer.md), costing another $32 E_X+o(1)$. Thus
$$
         |\mathbb E_{a,b}\langle C^{ab},U_a\rangle|
                      \le\tfrac12\sqrt{\rho B}+64E_X+o(1).
$$
Use the dual version with $E_Z$ and the same $B$ and $\rho$. The half sum identity of [scale transfer (6)](../scale-transfer.md), with at most $2\Delta+o(1)$ exceptional cost, gives
$$
       \frac{1-e_Y}{64}
           \le n^{-3}\sum_{\tau\in\mathcal L}(1-d_{bs})/4+o(1)
           \le \frac{\sqrt B}{4\sqrt2}+\frac{17}2 Q_*+o(1).
$$
Here $e_Y=\mathbb E_{b,s}d_{bs}^2$. By [centre split (1), (9)](../centre-split.md) we have $1-e_Y\ge 2/3-48 Q_*-o(1)$, since $K_-=o(1)$. With (1) this proves
$$
        1/96 \le \frac{\sqrt B}{4\sqrt2}+\frac{37}{32}B+o(1).
$$
At $\sqrt B=1/23$ the right side without the error is less than $1/96$. Consequently
$$
 \boxed{\quad K_{\min}=o(1)\quad\Longrightarrow\quad
                    \liminf b_L\ge 1/529\qquad (0<L<\infty).\quad} \tag{9}
$$
The smaller constant in (3) needs no reverse path calculation. These estimates are conservative and no optimality is intended.

## 3. Marking arbitrary columns at small path error

In §§3–4 assume
$$
                         K_-+|Q_*|=o(1).
$$
Thus $\Delta=o(1)$ and the mean absolute row biases of $U_a$ and its dual
$U'_u(z,j)=H(j,u)h(j,z)g(T_j u,z)$ vanish, as do their mean cut norms, by [missing paths (1)](../missing-paths.md). Choose an arbitrary mark $0\le w(a,s)\le F(a,s)$ and put $\bar w=\mathbb E_{a,s} w(a,s)$. Then (6) with weight $w(a,s)$ becomes
$$
                     \bar w/16+o_{L^1(x,z)}(1),                  \tag{10}
$$
uniformly over the mark. Thus each product matrix may have a different set of marked columns.

To see this keep $F(a,s)$ implicit in the mark. Replace $1-G(p,u)$ by $G(a,z)$ using the flip at $j$, with at most $n$ choices of $s$ per exceptional angle. At given $x,u$ with $G(x,u)=1$ write $s$ for the label there. The inner sum for the reverse weight at $x,z$ is
$$
           \mathbb E_j H(j,u)w(T_j u,s) H(j,z)G(T_j u,z).
$$
It equals $\tfrac14\mathbb E_j H(j,u)w(T_j u,s)+o_{L^1(x,u,z)}(1)$ on the indicated domain. Expand the two factors in $z$ into signs. The single signs cost the cut errors of $H,G$ in absolute mean over $z$ by the injection $j\mapsto T_j u$. The double sign costs the mean cut norm of $U'_u$, since the $j$ weight is fixed for given $x,u$. This is where the dual path result is used.

The remaining weight, with the factor $1/4$, is
$$
 \tfrac14\mathbb E_{s,a} F(x,s)G(a,P_s x)w(a,s).
$$
For each $s$, remove $G$ at cost of its factor $1/2$ and negligible mean error in $x$ by injectivity of $P_s$. Remove $F$ by its cut estimate. This proves (10). For $w=F$ it agrees with (6).

## 4. Equality of cumulative energies at a common rank

Choose any ranks $k$ with
$$
 k\big(\lambda_{k+1}(g)^2+
         \mathbb E_a\lambda_{k+1}(U_a)^2+
         \mathbb E_u\lambda_{k+1}(U'_u)^2\big)=o(1).             \tag{11}
$$
This choice is possible in any interval whose endpoints have diverging ratio, by summing disjoint dyadic intervals for all three quantities together. Here no condition on $M/k$ is needed. Write $D=g^{[k]}$, $D_a=U_a^{[k]}$, $B=B_g(k)$. Then
$$
 \boxed{\quad \mathbb E_p D_a(p,s)^2
                  =F(a,s)B+o_{L^1(a,s)}(1).\quad}               \tag{12}
$$
The dual conclusion holds with $U'_u$ and $H(s,u)$. In particular
$$
  \mathbb E_a B_{U_a}(k)=\mathbb E_u B_{U'_u}(k)+o(1)=B/2+o(1),
$$
and for arbitrary subsets $S_a\subseteq Y$,
$$
       \mathbb E_a B_{U_a1_{S_a}}(k)
            \ge B\,\mathbb E_{a,s}F(a,s)1_{S_a}(s)-o(1).         \tag{13}
$$

For the proof first note the stronger entrywise identity in mean square on paths,
$$
                 \int_{\rm path}(D_a(p,s)-D(x,z))^2=o(1).        \tag{14}
$$
Indeed pair the difference with $U_a-g$ and use the small error in (4) and Cauchy–Schwarz. Each projection has bounded squared norm on paths by restriction to rectangles for fixed $a,j$. The remaining two residuals have negligible pairing with the difference by its rank at most $2k$ there and (11), again using the injective parametrizations. This proves (14).

Consequently for any mark of §3,
$$
 \int_{\rm path} w(a,s)D_a(p,s)^2
     =\int_{\rm path}w(a,s)D(x,z)^2+o(1)=\bar w B/16+o(1).
$$
For the last equality apply (10) after replacing $D^2$ by $Dg$ as in (7). The column mark at fixed $a,j$ becomes a row weight on $x$ and does not increase rank. Likewise the first integral equals $\mathbb E_{a,p,s}w(a,s)D_a(p,s)^2/16+o(1)$ by first replacing $D_a^2$ by $D_a U_a$ on the path rectangle, applying (5) with vanishing bias, and then using the exact column projection identity. Taking marks of the positive and negative deviations proves (12), since a zero column stays zero. Projecting each restricted matrix on the same left singular subspace proves (13).

Thus the fractions of squared mass at sublinear rank of the full sign and the two families agree, with the factor $1/2$ for the latter under the full denominators. More precisely, given any starting rank $r=o(n)$ and any larger $R=o(n)$ with $R/r\to\infty$, one may compare by taking $k\in[r,R]$ in (11) and using monotonicity on either side. An analogous comparison applies to the tails after subtracting from the full masses. These statements require neither polynomial separation nor any assertion at a rank with a large spectral jump.

## 5. A column-by-column obstruction at low comparison

Continue to assume $K_-+|Q_*|=o(1)$. Then
$$
       \boxed{\quad\liminf b_L\ \ge\
                \frac{1-1/\sqrt3}{2}\qquad(0<L<\infty).\quad}    \tag{15}
$$
This strengthens (9) in the small-error case. The result uses both product families for the spread argument, but only one in the final column test.

Let $l_n\to\infty$ be a multiplicity threshold so slow that all but $o(n^3)$ triangles at $d_{bs}\ge-\eta_n$ have $m\ge l_n$ for the tolerance in [octahedron diamonds §5.3](octahedron-diamonds.md). First approximate $f,h$ by leading projections of ranks $r_n=o(n)$ with squared errors $o(1)$ by [missing energy (1)](missing-energy.md). Increase $k$ from $\max(2r_n,\lfloor n/l_n\rfloor,1)$ to satisfy (11), keeping $k=o(n)$. Write
$$
  V_b(p,s)=1_{A_b}(p)(f(p,s)+h(s,P_b p))/2,\qquad
  M_{bs}=\{p\in A_b:f(p,s)\ne h(s,P_b p)\}.
$$
Here $M_{bs}$ denotes a row set, not the prism statistic. For any triangle at $a,b,s$ use the sign column $W_\tau=1_{A_b}g(p,c)g(a,P_b p)$. In the mean square over all triangles and test rows the path rule gives
$$
                   V_b(:,s)-W_\tau = 1_{M_{bs}} U_a(:,s).        \tag{16}
$$
In this display the error tends to zero, since on agreement $W_\tau=f(p,s)$ and on disagreement $W_\tau=-U_a(p,s)$ apart from the charged errors.

Select all triangles with $m\ge l_n$. At each $a,b$ regard (16) as a matrix with the other columns set to zero. The first term on the left has a rank-$2r_n$ approximation from $f,h$ uniformly in $a,b$, since row restrictions and the injection $p\mapsto P_b p$ preserve the norm bounds. The second has rank at most $n/l_n$ by the full multiplicity. Therefore testing against $U_a-D_a$ gives
$$
    n^{-3}\sum_{\tau:m\ge l_n}
      \left|\mathbb E_p 1_{M_{bs}}(p)
                      (U_a-D_a)(p,s)U_a(p,s)\right|=o(1).        \tag{17}
$$
Indeed arbitrary column signs at each $a,b$ are permitted, and the rank of the approximant of the difference is at most $2k$ with bounded normalized norm. Apply (11) and Cauchy–Schwarz to the approximation errors. This step concerns the signed inner product. It does not claim that $(U_a-D_a)^2$ is negligible on the disagreement set.

In absolute mean over the selected triangles,
$$
       q_{bs}:=|M_{bs}|/n=(1-d_{bs})/4+o(1),\qquad
       \mathbb E_p F(p,b)D_a(p,s)^2 = B/2+o(1).                  \tag{18}
$$
For the second assertion replace $D_a^2$ by $D_a U_a$ in absolute mean over $a,b,s$. At each $a,b$ the maximizing signs on $s$ cost no rank and (11) applies. Then remove $F(p,b)$ at cost of its factor $1/2$ by the operator bound at fixed $a,s$ in mean over $b$, since each projected column has norm at most one. Apply (12) and $F(a,s)=1$ on the selected triangles. The keys $a,b,s$ occur at most once. The first assertion uses degree concentration and at most $n$ choices per $b,s$.

Cauchy–Schwarz in (17) now gives $q_{bs}\le\sqrt{q_{bs}B/2}+o(1)$ in the sense of vanishing mean positive excess. Equivalently
$$
     n^{-3}\sum_{\tau:m\ge l_n} (1-d_{bs}-2B)_+=o(1).            \tag{19}
$$
Indeed $q-\sqrt{qv}\ge(q-v)/2$ for $q\ge v\ge0$. At $d_{bs}\ge-\eta_n$ the triangle count is at least $n/10$ apart from $o(n^2)$ pairs, with only $o(n^3)$ omitted occurrences in total there. At least one of the two orders is retained except for $o(n^2)$ pairs. The approximate skew relation therefore implies
$$
               \mathbb E_{bs}(1-2B-|d_{bs}|)_+=o(1).
$$
But $e_Y\le1/3+o(1)$ by [centre split (1), (9)](../centre-split.md) under the present assumptions. Hence $1-2B\le1/\sqrt3+o(1)$, proving (15) since $k=o(n)$.

In particular, if a positive mass at growing multiplicity has $d_{bs}\le-\delta$ with fixed $\delta>0$, then the same argument with a sufficiently slow threshold gives $\liminf b_L\ge(1+\delta)/2$. Here positive mass means a lower bound along the sequence in question. The estimate does not require the reverse order to have growing multiplicity.

## 6. Audit and continuation

[DATA] [check_pivot_transfer.py](check_pivot_transfer.py) checked 8,865 outer signs, 4,560 reverse cells and 10,125 paths on 114 boards. It separated 6,559 paths without all three outer holes from 1,005 failed negative-branch tests among the valid paths. It also checked 2,688 cost bounds, 11,623 rank blocks, 7,347 projection blocks and 34,848 two-sided residual estimates. The finite code keeps the angle costs and deviations of the coverage weights. It checks the identities and rank inequalities numerically, not the limiting constants or spectral convergence.

[Residual diamonds](residual-diamonds.md) tests different coordinates of the residual of $g$ in the two multiplicity regimes. In the setting of §5, approximations of $f,h$ at ranks with product $o(n)$ even on one common dense label set force the **entire** mass of $g$ into sublinear rank. The simultaneous row test in its §10 holds without the small-error assumption.

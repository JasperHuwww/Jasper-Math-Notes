# One product family suffices at the square-root scale

[PROOF, provisional hand proof for independent audit] This strengthens [product heads](product-heads.md). The question left there was whether the sum of the two product spectra can be separated. The new steps are an angle argument for the row energies of a spectral projection, a product test for two individual projections, the use of common sets of **both** signs at the full outer triple, and two different uses of the same low projection. The required descent inputs are the arguments of p1157 [ordered descent §§3–5](../ordered-descent.md) and [fibre descent §§1–5](../fibre-descent.md). All conclusions are conditional on the cited hand proofs.

## 1. Statement

Use parts of size $n$, a partial Latin square $E$ at density $1/2+o(1)$ and $N=O(n^2)$ sets of four triples on at most seven points. The signs are $f,g,h$ on $XY,XZ,YZ$. We use output $Y$ throughout. See [centre split §1](../centre-split.md) for $K_\sigma$. Define
$$
     U_a(p,s)=F(a,s)f(p,s)g(p,P_s a),\qquad
     U'_c(z,s)=H(s,c)h(s,z)g(T_s c,z).
$$
Here $P_s:A_s\to B_s$ is the actual matching and $T_s$ its inverse. Undefined entries are zero. Use uniform probability for individual vectors and kernels, with singular values $\lambda_i(A)=\sigma_i(A/n)$ in decreasing order, padded with zero. Write $B_A(k)=\sum_{i\le k}\lambda_i(A)^2$. Retain full denominators for restrictions.

**Claim.** If $\min(K_+,K_-)=o(1)$ then for each fixed $\delta>0$ there is $k_n=o(n)$ such that
$$
 \boxed{\quad
   \liminf_n\inf_{S\subset Y,\ |S|\ge\delta n}
         \min\{\mathbb E_a B_{U_a1_S}(k_n),
                \mathbb E_c B_{U'_c1_S}(k_n)\}>0 .
 \quad}                                                          \tag{1}
$$
In particular, on even one sequence of dense output sets $S$, uniform integrability at scale $\sqrt n$ of the squared singular values of **one** family suffices for $\liminf\min(K_+,K_-)>0$. For instance it suffices to have
$$
       \lim_{L\to\infty}\limsup_n
           \mathbb E_a\sum_{\lambda_i(U_a1_S)>L/\sqrt n}
                                  \lambda_i(U_a1_S)^2=0.         \tag{2}
$$
There is no spectral hypothesis on any of the single shadows and no bound on the prism moment. This test is about the two centre signs, not a strict half gap.

Use triangles $\tau=((a,s,t),(r,b,t),(r,s,c))$ with all pairs at $\omega=(a,b,c)$ missing. Their full multiplicity is $m=m(\omega)$. Throughout, positive mass means $\Omega(n^3)$ occurrences on the sequence or subsequence in question. Write
$$
 z=P_b p,\quad x=g(p,t),\quad W=g(p,c)g(a,z),\quad
 B_\omega=\{p\in A_b:W=-1\},\quad Q_\tau=2\mathbb E_p1_{A_b}W.
$$
Write $d_{bs}=2\mathbb E_p 1_{A_b} f(p,s)h(s,P_b p)$ as in [reverse words §5](../reverse-words.md). Take $\eta_n\downarrow0$ slowly enough for $|d_{bs}+d_{sb}|\le\eta_n$ off $o(n^2)$ pairs. By [fibre descent §5 (14)](../fibre-descent.md) for either sign, and [centre split (3a)](../centre-split.md), we can take $v=v_n\to\infty$ so slowly that $v=n^{o(1)}$ and
$$
 n^{-3}\#\{\tau:m\le v^{16},\,d_{bs}\ge-\eta_n\}
           +n^{-3}\sum_{\tau:m\le v^{16}} |Q_\tau|=o(1).
$$
These inputs hold at each fixed cutoff, so the choice precedes the choice of $S$. Use $k_n=\lfloor n/v\rfloor$ in (1). If the assertion fails at this rank, pass to a subsequence and sets $|S|\ge\delta n$ for which, after possibly interchanging $X,Z$ and passing to a fixed sign,
$$
          K_\sigma=o(1),\qquad
          \mathbb E_a B_{U_a1_S}(\lfloor n/v\rfloor)=o(1).
                                                                    \tag{3}
$$
This avoids inferring uniform integrability at all sublinear ranks from a bound at a single moving rank.

## 2. Spectral projections spread across both axes

Here only subcubic count is needed. Let $A$ be one of the three signs and $D$ its first $l$ singular terms restored to the original scaling. Suppose $\sqrt l\,\lambda_{l+1}(A)=o(1)$. Then
$$
   \mathbb E_y D(p,y)^2=B_A(l)+o_{L^1(p)}(1),\qquad
   \mathbb E_p D(p,y)^2=B_A(l)+o_{L^1(y)}(1).                    \tag{4}
$$
Neither equality is asserted entrywise. Each individual row or column squared norm is at most one by projection on the opposite axis.

For clarity take $A=f$ and write $M_t$ for the partial matching from rows to labels at $t$. At fixed $t$, restrict to pairs $i,j$ in its domain and use the square matrices $A_t(i,j)=A(i,M_t j)$ and $D_t(i,j)=D(i,M_t j)$, padded with zero. Then
$$
  \|D_t+D_t^\top\|_2
          \le\|A_t+A_t^\top\|_2+2\sqrt{2l}\,\lambda_{l+1}(A).
$$
Indeed pair $D_t+D_t^\top$ with its decomposition as the full sum minus the two residuals. Use rank at most $2l$ for this test and the operator bound on each restricted residual. The full sum has vanishing mean square over $t$ by the flip at $t$. Hence the entrywise product $J=AD$ is unchanged in mean absolute error by the move $(i,M_t j)\mapsto(j,M_t i)$ on defined cells. For the factor $A$ use Cauchy–Schwarz against $D_t$ on the flip errors. We have $\|J\|_2\le1$.

For any row mark $|\phi|\le1$, test this invariance by $\phi(i)$ and average. On the original side the averaged weight at $p,y$ is $\phi(p)\mathbb E_tG(p,t)H(y,t)=\phi(p)/4+o_{L^2(p,y)}(1)$. On the moved side the weight is
$$
      \mathbb E_t G(p,t)H(y,t)\phi(M_t^{-1}y)
                          =\tfrac14\mathbb E\phi+o_{L^2(p,y)}(1).
$$
First replace $G$ by $1/2$ at fixed $y$ using its cut estimate. The remaining sum is $\tfrac12\mathbb E_i F(i,y)\phi(i)$ by linearity, giving the second replacement. Errors are uniform in the mark. Thus the row means of $J$ are constant in $L^1$ up to vanishing error. They are exactly the row energies of $D$ by orthogonal projection. Swap the two parts for the column assertion.

A consequence under (3) is
$$
      B_f(i)B_g(j)=o(1)\qquad\text{if }ij=o(n/v).                \tag{5}
$$
Here and below $i,j$ are positive integer ranks. Enlarge them by slowly growing factors, still keeping their product below $n/v$, to $l_f,l_g$ satisfying the hypothesis of (4). In fact among the first $q$ dyadic multiples $l$ of either rank, some $l\,\lambda_{l+1}^2\le2/q$ by summing disjoint blocks of singular energies. Let $D,E_0$ be the resulting projections of $f,g$. Use as a test against $U_a1_S$ the matrix
$$
       Z_a(p,s)=1_S(s)F(a,s)D(p,s)E_0(p,P_s a).
$$
It has rank at most $l_f l_g$ by expanding products. Its mean squared norm over $a$ is at most one: replace the sampling of actual $(a,s,t)$ by all $s,t$ using injectivity and use the two row norm bounds at each $p$. By (3) the mean pairing tends to zero. On the other hand this pairing is
$$
 \mathbb E_{p,s,t}H(s,t)1_S(s)f(p,s)D(p,s)g(p,t)E_0(p,t)
              =\frac{|S|}{2n}B_f(l_f)B_g(l_g)+o(1).
$$
Replace $H$ by $1/2$ using its normalized operator error, with two row vectors of norm at most one for each $p$. Use (4) first on the row energies of $E_0$ and then on the column energies of $D$. This proves (5) with unrestricted $f,g$ even though the product test uses only $S$.

## 3. What (3) means inside a fibre

In the rest of the proof restrict to $b,s\in S$. For any selection of triangles with $m>v^{16}$ and coefficients $|\alpha_\tau|\le1$, we have
$$
      n^{-3}\sum_\omega
         \left\|\sum_{\tau\text{ selected at }\omega}
                        \alpha_\tau U_a(\cdot,s)\right\|_2=o(1).  \tag{6}
$$
Indeed choose a unit vector at each $\omega$ to realize that norm. At fixed $a,b$ put the corresponding vector times $\alpha_\tau$ in column $s$ for each selected triangle. Its normalized matrix norm is at most one and rank at most $n/v^{16}$ by the count of distinct outputs **before** selection. Apply (3) and Cauchy–Schwarz. This also permits any probability law on such triangles with atoms $O(n^{-3})$: the conditional means at $\omega$ have vanishing expected norm.

Write $D_\tau=f_s+\sigma g_t$ on the row space, with $f_s(p)=f(p,s),g_t(p)=g(p,t)$. On $A_b$ we have
$$
    D_\tau\le1+\sigma U_a(\cdot,s),\qquad
    D_\tau=-1-\sigma U_a(\cdot,s)\quad\text{on }B_\omega          \tag{7}
$$
apart from $o(n^4)$ tests. The inequality is pointwise for two signs. In the equality the only obstruction is $F(p,s)=1,x=\sigma$ on a discrepancy, negligible by [centre split (3)](../centre-split.md). Thus under any such law, with conditional means denoted by bars,
$$
       \bar D\le W\quad\text{on }A_b,\qquad
       \bar D=-1\quad\text{on } B_\omega
                                                                    \tag{8}
$$
up to vanishing mean positive excess and mean absolute error respectively, averaged over roots and rows.

Consider any positive mass of retained triangles with $m\ge l_n\ge v^{16}$, $m>v^{16}$, and $|B_\omega|\ge\epsilon n$ for fixed $\epsilon>0$. Take the uniform law. Then **both**
$$
             \mathbb E_\omega\|\bar f\|_2^2,\qquad
             \mathbb E_\omega\|\bar g\|_2^2                       \tag{9}
$$
have positive lower limits, with $\bar g$ the mean of $g_t$. If the first tends to zero, then $\sigma\bar g=-1$ on $B_\omega$ in the above mean by (8), contradicting the common sign exclusion for the internal $t$ of [signed discrepancy §2](signed-discrepancy.md). If the second tends to zero, then $\bar f=-1$ there, contradicting [fresh flip (5)](../fresh-flip.md) at the internal $s$. In both cases remove fibres with fewer than $\sqrt{l_n}$ retained entries first. There are at most $n^3/l_n$ possible roots, so the removal is negligible. The sampled indices $s,t$ each have marginal atoms $O(1/n)$ and conditional atoms at most $1/\sqrt{l_n}$ because each determines a representation at the root.

For some fixed $C$ depending on the selected sequence, (9) implies that both $B_f(\lceil C n/l_n\rceil)$ and $B_g(\lceil C n/l_n\rceil)$ have positive lower limits. To see it, keep only roots with at least $\eta l_n$ retained entries for sufficiently small fixed $\eta$, at a cost at most $\eta n^3$ entries. Each low residual after the stated rank has conditional mean norm at most $1/\sqrt{C\eta}$ by its operator norm applied to a uniform list. Each head contributes in mean square at most a fixed multiple of its head energy by Jensen and the marginal atom bound. Choose $\eta$ first and then $C$.

It follows from (5) that a positive mass as above with $m\ge n^{2/3}$ is impossible. A second consequence will be needed. On any such family with $m>v^{16}$ and $|B_\omega|\ge\epsilon n$, for $\alpha=1/8$ we have
$$
    \|(f_{>m^{-\alpha}})_s\|_2+
          \|(g_{>m^{-\alpha}})_t\|_2=o(1)
                          \quad\text{in probability},             \tag{10}
$$
where singular thresholds are on normalized kernels with original entries restored. Otherwise take a positive mass of violations for one of the signs at some fixed tolerance. Choose a median $l$ of their $m$ values. Those with $m\le l$ force positive head energy in that sign up to rank $\lceil l^{2\alpha}\rceil$ by the marginal bound. Those with $m\ge l$ give positive head energy in the other sign up to rank $\lceil C n/l\rceil$ by (9). Their product of ranks is $O(n/l^{1-2\alpha})=o(n/v)$, impossible by (5). This median argument avoids needing a positive mass in any single dyadic interval.


## 4. Excluding intermediate correlations

We claim under (3) that for each fixed $0<\epsilon<1/2$ only $o(n^3)$ restricted triangles have $\epsilon\le Q_\tau\le1-\epsilon$. Otherwise keep a positive mass of these. Discard $m\le v^{16}$ by the choice of $v$ and insist on $|B_\omega|\ge\epsilon n/8$ by degree concentration. By §3 we may remove $m\ge n^{2/3}$ as well.

Use holes $H_0=(a,b)$ as roots, uniform among those having at least $\delta_0 n$ retained choices, with $\delta_0>0$ small enough to preserve positive mass. Draw a uniform retained triangle there. The arguments below still hold after restricting to any fixed positive fraction of the holes and to any fixed positive fraction of each list. The atom bound on a triangle is $O(n^{-3})$ and, conditionally on the hole, on $c$ it is $O(m/n)$ with $m=m(a,b,c)$. Set
$$
     q(p)=\mathbb E(W\mid H_0),\qquad
     d(p)=\mathbb E(D_\tau\mid H_0)
$$
on $A_b$, zero elsewhere. The norm of $d$ tends to zero uniformly by cut discrepancy of $f,g$ since $s,t$ each vary injectively on each list. By (8) we have in averaged $L^1$
$$
           q_-=o(1),\qquad \mathbb E(D_\tau W\mid H_0)=d+1-q+o(1)
                                  \quad\text{on } A_b .           \tag{11}
$$
In the second formula use $D_\tau W=D_\tau-2D_\tau1_B$, conditioning first on the outer triple. This is a conditional calculation, not an assertion that $D_\tau=-1$ individually on every discrepancy.

For some $\kappa>0$ depending only on $\epsilon$,
$$
               \mathbb E\int_{A_b}q(1-q)\ge\kappa-o(1).           \tag{12}
$$
Here integrals use weight $1/n$ per row. Indeed the integral of $q$ is at least $\epsilon/2$. Let $P=\{p\in A_b:q\ge\epsilon/2\}$, of measure at least $\epsilon/4$ at every hole. On $P$, $1-q$ is twice the conditional probability of a $g_c$ value opposite to $g(a,P_b p)$. Its expected integral is bounded below independently of the fixed fraction selections. For an explicit argument split $P$ by the prescribed sign. Apply the common occupied bound of [signed discrepancy §2](signed-discrepancy.md) for positive prescriptions and [fresh flip (12)](../fresh-flip.md) for negative prescriptions. The marginal of $c$ is $O(1/n)$, and each conditional atom is $O(n^{-1/3})$. If the mean measure of a part is $d_0$ and its expected error integral is $e_0$, the bounds give $(d_0-e_0)^2\le 8e_0+o(1)$ in either case. One part has $d_0\ge\epsilon/8$, so its $e_0\ge\epsilon^2/2048-o(1)$. Off $P$ the negative integral costs at most the integral of $2q_-$, which tends to zero by (11). Thus one can use $\kappa=\epsilon^3/2048$.

Put $Y_\tau=1_{A_b}D_\tau g_c/2$ of norm at most one. For two independent draws at each hole,
$$
       \mathbb E\langle Y_\tau,g_{c'}\rangle
          =\tfrac12\mathbb E\int_{A_b}\mathbb E(D_\tau W\mid H_0)q
                           \ge\kappa/2-o(1).                      \tag{13}
$$
The equality uses the common factor $g(a,P_b p)$ twice. The bound is uniform in the sense that the same constant works after any fixed positive fraction selections, although the vanishing errors can depend on the fractions.

We check the inputs to [ordered descent §§3–5](../ordered-descent.md) explicitly. For each fixed $\xi>0$, thin each hole list by a fixed positive fraction so the conditional centred covariance operators of $Y_\tau$ and $g_c$ both have norm at most $\zeta>0$. This is the bounded energy increment of [fibre descent §4](../fibre-descent.md): split by the sign of a centred projection with variance above $\zeta$. Each side has mass at least $\zeta/8$ since the absolute value is at most two, and some child increases the sum of squared mean norms by at least $\zeta^2/4$. The sum is at most two. By (13) on subsets of holes, outside a negligible set the mixed mean is now at least $\kappa/4$. By conditional independence the mixed variance is at most $2\zeta$ (condition on the first draw and use total variance). Choose $\zeta$ sufficiently small in terms of $\xi,\kappa$. We obtain
$$
         \Pr(\langle Y_\tau,g_{c'}\rangle<\kappa/8)\le\xi+o(1).
$$
All new atom bounds cost fixed constants depending on $\xi$.

Let $j$ be the least dyadic integer at least $m$. For each $c,j$ prescribe $O_\Delta(1+\log j)$ projections on the row space, each of rank at most $\lceil j^{3\Delta}\rceil$, where $\Delta=1/16$. Even selecting $B$ among these after seeing the whole first draw, we have
$$
                              \mathbb E\|B Y_\tau\|^2=o(1).       \tag{14}
$$
Indeed replace $f_s$ and $g_t$ by their low parts at normalized singular threshold $(j/2)^{-1/8}$. This costs $o(1)$ in mean squared norm by (10), bounded column norms and $j/2<m\le j$, since we discard only a subset of the singular terms in (10). For each $b,c,j$, either index $s$ or $t$ separately determines the triangle: $s,c$ give $r$ and then $b,r$ give $t$, and $b,t$ give $r$ and then $r,c$ give $s$. Thus the squared projection cost on each low part, using the $O_\xi(n^{-3})$ occurrence atoms, is bounded by a constant times
$$
                  \sum_{j>v^{16}} (1+\log j) j^{3\Delta-1/4}=o(1)
$$
over dyadic $j$. For this estimate the multiplier $1_{A_b}g_c$ is fixed at $b,c$, and the low column covariance operator has norm at most $2^{1/4}j^{-1/4}$.

The abstract argument of ordered descent now applies with $Y_\tau$ as its first vector, $g_{c'}$ the second, $\lambda=\kappa/8$ and root $H_0$. For clarity, $j$ is a function of $H_0,c$, the conditional atoms are $O_\xi(j/n)$, and (14) covers its first-draw-dependent projection. Its prefix approximation (4) starts with zero error at exponent one. In step (6) there the squared weight is symmetric and the mixed comparison need not be symmetric. The new error up to $o(1)$ is at most $(2((1+\lambda)\xi+e)/\lambda)^{1/4}$. After sixteen steps, choosing $\xi$ small enough in advance makes the bound at rank zero less than $1/2$, contrary to the constant feature one. No earlier vanishing-total-reversal hypothesis of that note is used beyond these explicit inputs. This proves the claim of §4.


## 5. Low correlations force a head on the opposite shadow

By the baseline tests in [fibre descent §2 (4)](../fibre-descent.md), $Q_\tau$ has negligible negative part in triangle mean under $K_\sigma=o(1)$. Also $Q_\tau\le1+o_{L^1}(1)$ by degree concentration. Hence by §4 we can split the restricted triangles into $\mathcal L,\mathcal P$ such that
$$
            \sum_{\mathcal L}|Q_\tau|+
            \sum_{\mathcal P}|1-Q_\tau|=o(n^3).
$$
Use for example the split at $1/2$. By [marked reversals (1),(3)](../marked-reversals.md) with all edges of labels in $S$ and all rows, a positive mass belongs to $\mathcal L$. In fact a positive mass of $\mathcal L$ has $d_{bs}\ge-\eta_n$. Otherwise for all but negligible mass of low occurrences the reverse labels have $d_{sb}\ge0$, with at least $n/8-o(n)$ reverse triangles off negligible pairs. The low part of these reverse lists costs $o(n^4)$ after multiplication by the original counts, each at most $n$. This gives $\Omega(n^4)$ pairs of opposite types $\mathcal L,\mathcal P$, contradicting [opposite centres §2 (8)](../opposite-centres.md). Here the restriction to both labels in the same set is preserved under reversal.

By choice of $v$ almost all these selected low occurrences have $m>v^{16}$. We can retain a family $\mathcal L_0$ of positive mass with
$$
     d_{bs}\ge-\eta_n,\qquad v^{16}<m<n^{2/3},\qquad Q_\tau=o(1)
                                                                    \tag{15}
$$
where the last estimate is uniform by trimming and the upper bound follows from §3 since $|B_\omega|=n/4+o(n)$ in mean there. Apply [fibre descent §1 (1)](../fibre-descent.md) with $\delta=1/2$, $\alpha=1/16$, and $l_n=v^{16}$. Its column conclusion gives a fixed positive lower bound for the norm of the part of $g_t$ above $(m/n)^{1/16}$ except on negligible mass in (15). This is within the first $\lceil n^{1/8}\rceil$ singular terms. The $O(1/n)$ marginal atom bound on $t$ therefore gives
$$
     \liminf B_g(\lceil n^{1/8}\rceil)>0,\qquad
                   B_f(\lceil n^{1/2}\rceil)=o(1),               \tag{16}
$$
where the second assertion uses (5).

## 6. The same projection must agree and disagree

Let $R$ be the first $l$ terms of $g$, with $n^{1/8}\le l\le n^{1/4}$, chosen as in §2 so that $\sqrt l\,\lambda_{l+1}(g)=o(1)$. Write $R_1=R(p,c)$, $R_2=R(a,z)$ and $g_1,g_2$ likewise. Write $\int_S$ for $n^{-4}$ counting measure on the restricted triangles and $p\in A_b$, with subscripts $ij$ for the quadrant $F(p,s)=i$, $H(s,z)=j$.

We use the squared difference calculation of [agreement cover §§6–7](agreement-cover.md), in the form
$$
                \int_{S,00}(R_1-R_2)^2=o(1).                    \tag{17}
$$
Here are the restriction checks. On any quadrant and any sublist of triangles, either $R_i$ paired with the other $g$ can be paired instead with the other $R$ at cost $o(1)$ in the integral. Likewise $R_i g_i$ can be replaced by $R_i^2$. At fixed $b,s$ these are separate injective row and column restrictions of the two matrices, up to transpose. The rank versus operator estimate is $\sqrt l\,\lambda_{l+1}(g)$ per rectangle in its $n^{-2}$ normalization. In particular all these comparisons are valid before putting unbounded factors on an exceptional set.

For the whole restricted list,
$$
     \int_{S,10}R_1g_2=\int_{S,01} R_1g_2+o(1),\qquad
     \int_{S,11}R_i^2=\int_{S,00}R_i^2+o(1)\quad(i=1,2).
$$
For the first equality move $R$ to position two before applying the opposite switch, which preserves $S$ and that unbounded factor exactly. For the second replace the square by $R_i g_i$. At position one the difference pairs the entrywise product $Rg$ with the average over $b\in S$ (in full normalization) of the composition of $V_b(p,s)=1_{A_b}(p)(f(p,s)+h(s,P_b p))/2$ and $1_S(s)1_{C_{bs}}(c)$, where $C_{bs}$ is the output list at $b,s$. The first factor has vanishing operator norm uniformly in $b$ by the cut bounds, and the second has bounded $L^2$ norm. For position two push the rows forward along $P_b$ and use the list of $a$ coordinates.

Consequently
$$
 \int_S f(p,s)R_1g_2
    =\int_{S,11}R_1g_2-\int_{S,00}R_1g_2+o(1)
    =\tfrac12\int_{S,00}(R_1-R_2)^2+o(1).
$$
Indeed on $11$ we have $g_1=g_2$ apart from $o(n^4)$ errors by the two baselines. Thus after averaging the two placements of $R$, the $11$ term equals the corresponding mean of the squares up to vanishing error. Each single $R_i$ has squared integral at most one, so errors multiplying a single factor are harmless. The left side tends to zero by [agreement cover §3 (7)](agreement-cover.md) and (16). Explicitly at each $b$ the kernel formed by summing $R_1g_2$ over the triangle list divided by $n$ has $L^2$ norm at most one and nuclear norm at most $\sqrt l$ by the partial bijection between $a$ and $c$. The first $\lceil n^{1/2}\rceil$ terms of $f$ contribute $o(1)$ by (16) and the residual costs $O(\sqrt l\, n^{-1/4})=o(1)$. This proves (17).

On the $00$ tests for $\mathcal L_0$, the low-$Q$ baseline identity gives $g_1=-g_2$ except on $o(n^4)$ choices. The two placements of $R$ and the same rectangular comparisons now give
$$
                \int_{\mathcal L_0,00}(R_1+R_2)^2=o(1).
$$
This step does not use a switch restricted to $\mathcal L_0$. With (17) it yields
$$
                  \int_{\mathcal L_0,00}R_2^2=o(1).               \tag{18}
$$

## 7. A common sign set at the hole gives the contradiction

Fix $\theta>0$ and use the root-dependent mask
$$
      D_\omega=B_\omega\cap\{p:|R(a,P_b p)|\ge\theta\}.
$$
By (18) the $00$ tests in this mask on $\mathcal L_0$ have negligible mass. For all other discrepancies, apart from the baseline errors, either $F(p,s)=1$ and $g(p,t)=-\sigma$, or $H(s,z)=1$ and $g(p,t)=\sigma$ with $F(p,s)=0$. Thus $U_a(p,s)=-\sigma$ in either case. But (6) on $\mathcal L_0$ bounds the absolute value of the integral of $1_{D_\omega} U_a$ by $o(1)$. We conclude
$$
      n^{-3}\sum_{\tau\in\mathcal L_0}|D_\omega|/n=o(1).           \tag{19}
$$

The row energy of $R$ is at least a constant $\beta>0$ for almost every $a$ by (4) and (16). Hence $\mathbb E_z|R(a,z)|\ge\mathbb E_z R(a,z)g(a,z)\ge\beta$ there. Taking $\theta=\beta/2$, Cauchy–Schwarz and the unit row norm show that at least $\beta^2 n/4$ entries in such a row have magnitude at least $\theta$. By cut discrepancy of $H$, for all but $o(n^2)$ holes $a,b$ the set
$$
          P_{ab}=\{p\in A_b: |R(a,P_b p)|\ge\theta\}
$$
has size at least $\beta^2 n/10$. Its definition precedes the choice of $c$.

Keep holes with these sizes and with at least a small fixed multiple of $n$ choices in $\mathcal L_0$, still retaining positive mass. Draw a uniform such hole, then a uniform retained triangle there. By (19), on the two parts of $P_{ab}$ cut out by $g(a,P_b p)=\pm1$ the sign $g(p,c)$ is respectively positive and negative up to vanishing mean error. But $c$ has marginal atoms $O(1/n)$ and conditional atoms $O(n^{-1/3})$ by (15). The two common sign exclusions of §4 force both parts to have negligible mean size. This contradicts the size of $P_{ab}$ and proves (1).

The $O(n^2)$ count entered through the common sign exclusions, marked reversals and fibre descent. In particular (1) is not asserted here under only a subcubic count. It makes no claim that (2) follows from the individual cut estimates.

[DATA, correction] [check_one_product.py](check_one_product.py) ran on 114 boards with 5,472 angle projections, 2,736 product projections, 8,806 sign tests, 988 discrepant fibres and 4,190 conditional sums. These finite checks do not prove the limiting steps. The p1157 review in [§12.187](../attack-log.md) caught the direction of the dyadic cutoff at (14). The corrected version uses $(j/2)^{-1/8}$ and retains the same summable exponent.

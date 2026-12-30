# Using the two outer projections on opposite mixed types

[JOINT PROOF, provisional hand proof] This strengthens the small-score result of [switched heads](switched-heads.md). The additional observation is that the two singly projected outer comparisons are interchangeable against a bounded test on the matching at fixed $b,s$, separately on each mixed type. One can thus pair **both** mixed types with the other comparison. The projected energy used by the high-multiplicity test on the equal types can be dropped.

## 1. Results

Assume the half regime, $N=o(n^3)$ and $K_\sigma^Y=o(1)$ for either fixed sign. Use all three missing outer pairs and the notation of [joint head charge §§1–3](joint-head-charge.md). The list of survivors may come from any deletion of occurrences before the probe. Write $M_0=(1/8+o(1))n^3$ for the original count, $m$ for the remaining multiplicity, and $B_D(v)$ for the squared singular mass of $D/n$ through rank $\lceil v\rceil$, with zero padding.

For any rank $1\le r\le n$ and $A=A_n\to\infty$ put
$$
     w_r=(B_f(r)+B_h(r))/2,\qquad
     b_*=B_g(A r\max(m,n/m)).
$$
On every dense sublist with vanishing mean positive score,
$$
   \boxed{\qquad b_*\ge w_r-o(1)\qquad}                            \tag{1}
$$
in mean positive deficit. In particular for $w_r\ge1/2-o(1)$ this strengthens the $11/32$ of [switched heads §6](switched-heads.md) to $1/2$, and the extra assumption $N=O(n^2)$ is unnecessary here. Statement (1) is about the larger of the two rank cutoffs.

Here is a quantitative version. Let $1\le j\le n$, and let $\mathcal S$ be any further selection of survivors inside
$$
                  A rn/j\le m\le j/(Ar).
$$
A further selection does not change $m$. Put $\rho=|\mathcal S|/M_0$, $q_\mathcal S=M_0^{-1}\sum_{\mathcal S}(Q_\omega)_+$ and
$$
    \Psi(x,y)=\frac{(\sqrt x-\sqrt y)_+^2}{1-y}
    \quad(0\le x,y\le1,\ y<1),\qquad \Psi(x,1)=0 .
$$
Uniformly over the choices,
$$
   \boxed{\qquad q_\mathcal S\ \ge\
           \frac{\rho^2}{32}\Psi(w_r,B_g(j))-o(1).\qquad}           \tag{2}
$$
Thus a strict spectral gap at $j$ forces a positive score on part of any dense list in the interval. This does not put mass in the interval. In particular no unconditional power threshold for deletion follows.

## 2. Interchanging the projected comparisons

Use the triangles
$$
           (a,s,t),\quad (i,b,t),\quad(i,s,c).
$$
On $p\in A_b$ write $z=P_b p$, $I=F(p,s),J=H(s,z)$, $f_s=2I-1,h_s=2J-1$, and
$$
 \begin{split}
   V&=(f_s+h_s)/2,\quad Z=(f_s-h_s)/2,\quad X=\sigma g(p,t),\\
   W&=g(p,c)g(a,z),\qquad W_0=V+XZ .
 \end{split}
$$
Use brackets $\langle\cdot\rangle=(2/n)\sum_{p\in A_b}$ throughout. Write $\int$ for the sum of these brackets over $\mathcal S$ divided by $M_0$, and subscripts $\mathrm e,\mathrm m$ for restriction to $I=J,I\ne J$ without renormalization. All integrated errors below are in these units. The change from probability on typical matchings is harmless by the uniform bounds for individual head rows and columns in full units and the degree concentration.

At a separated rank $l$ of $g$ use its leading projection $G_l$ and $B=B_g(l)$. Put
$$
 K_c=G_l(p,c)g(p,c),\qquad K_a=G_l(a,z)g(a,z),\qquad
 K_t=G_l(p,t)g(p,t).
$$
For every fixed bound on $|L(p,b,s)|$, uniformly over such tests and the selection,
$$
                     \int L W(K_c-K_a)=o(1).                      \tag{3}
$$
Indeed $WK_c=G_l(p,c)g(a,z)$ and $WK_a=g(p,c)G_l(a,z)$. In each replace the remaining sign by its head, as in [one product §6](one-product.md). At fixed $b,s$ the probes give injective coordinates $p,z$ and the selected triangles give injective coordinates $a,c$ on the two axes. The test on the probe axis multiplies the head. Its rank is at most $l$ and its normalized Frobenius norm is bounded by the fixed bound on $|L|$. The restricted residual on the other factor has probability operator norm at most $\lambda_{l+1}(g)$. Hence the bound in each normalized rectangle is $O_L(\sqrt l\,\lambda_{l+1}(g))=o(1)$. Both replacements give the same product. The presence of $W$ in (3) is essential.

Let $\pi$ exchange paired mixed probes. For $p$ of type $10$ put $p'=T_b P_s p$ of type $01$ and set $\pi p=p',\pi p'=p$. The partial pairing, depending only on $b,s$, misses $o(n^3)$ probes over $p,b,s$ by [switched heads §2](switched-heads.md). Choose
$$
                  K=K_a\text{ on }01,\qquad K=K_c\text{ otherwise}.
$$
On the matched mixed probes one has
$$
                    K(p)=K_t(\pi p)+o_{L^1}(1).                   \tag{4}
$$
For $10$ this is [switched heads (5)](switched-heads.md). For $01$ write the probe as $p'$ above. Then $P_b p'=P_s p$, and the flip on the two $s$-edges at $a,p$ gives
$$
        G_l(a,P_b p')\simeq-G_l(p,t),\qquad
            g(a,P_b p')\simeq-g(p,t).
$$
The projected flip errors have vanishing integrated square by [one product §2](one-product.md), since $s,a,p$ leave at most $n$ choices of $b$. The original sign errors have negligible mass. Cauchy gives the required product transfer. The unpaired set costs $o(1)$ against these functions with bounded multipliers by their bounded integrated second moments.

## 3. A single squared norm

Take a common separated adjacent rank $k$ with adjacent projections $D,L$ and set
$$
    P=(D(p,s)+L(s,z))/2,\qquad R=(D(p,s)-L(s,z))/2,\qquad
    w=(B_f(k)+B_h(k))/2.
$$
Assume that $l\ge k\max(U,n/T)$ or $l=n$, where $U,T$ are the largest and smallest surviving multiplicities represented in the nonempty selection. The two replacements in [joint head charge §2](joint-head-charge.md) give
$$
       \int P W(1-K_c)=o(1),\qquad
       \int R XW(1-K_t)=o(1).
$$
These are done before any truncation. By (3) the first remains true with $K$ in place of $K_c$. To see this truncate $P$ to zero above magnitude $M$ in the difference on $01$. The loss is $O(1/M)$ since at fixed $b,s,p$ each of $|K_c|,|K_a|,|K_t|$ has sum over selected occurrences at most $n$ by injectivity and the individual row or column norm, while the mean $L^1$ tail of $P$ on the probes is $O(1/M)$ by its squared norm. Take $M\to\infty$ after the limit in $n$. This argument works also for $R$.

We claim
$$
              \int (P W_0 K+R XW_0 K_t)\le \rho\sqrt{wB}+o(1).    \tag{5}
$$
On equal types the second term integrates to $o(1)$, since $XK_t=\sigma G_l(p,t)$ and $RV$ is a probe test at fixed $b,s$ with bounded normalized norm. Use the distinct $t$ and vanishing operator norm of $G_l/n$. Truncate $P,R$ as above to $P_M,R_M$ in the remaining terms. By (4) and relabelling on the mixed pairs the integral, up to $O(1/M)+o_M(1)$, is
$$
 \int_{\mathrm e} P_M V K_c+
 \int_{\mathrm m}
      \big(R_M Z+P_M(\pi p)X(\pi p)Z(\pi p)\big)K_t(p).             \tag{6}
$$
One may omit unmatched probes in the second integral. Apply Cauchy on the disjoint union. The squared norm of the coefficients is at most
$$
                 \int(P^2+R^2)+o_M(1)=\rho w+o_M(1).
$$
Indeed the cross term integrates to $o_M(1)$ by the cut of $g(\pi p,t)$ at fixed $b,s$, since the other factors are bounded at fixed $M$, $\pi$ is injective on its domain and $t$ does not repeat. Untruncated squares use [joint head charge (3)](joint-head-charge.md). For the second squared norm we have
$$
           \int_{\mathrm e} K_c^2+\int_{\mathrm m}K_t^2
                      =\int K_c^2+o(1)=\rho B+o(1).
$$
This is exactly the mixed-mass comparison of [switched heads (4)–(6)](switched-heads.md), replacing $K_j^2$ by $K_j$ on each of the masks first. The paired substitution (4) was used only in linear terms. No absolute comparison of unbounded squares across the switch is needed. Sending $M\to\infty$ proves (5).

## 4. Paying for an arbitrary score

By [joint head charge (3)–(4)](joint-head-charge.md) and the two replacements of §3,
$$
   \rho w=\int(P+XR)W_0+o(1)
      =\int (P W_0K+R XW_0 K_t)
          +\int (W_0-W)\big(P(1-K)+XR(1-K_t)\big)+o(1).
$$
The squared integral norm of $W_0-W$ is $2q_\mathcal S+o(1)$ by the baseline. For the other factor we have
$$
      \int \big(P^2(1-K)^2+R^2(1-K_t)^2\big)
                               \le 8w(1-B)+o(1).                  \tag{7}
$$
Indeed at fixed $p,b,s$ the sum of either squared residual over selected triangles is at most $n$ times the squared row norm of $g-G_l$ at $p$ or the squared column norm at $z$. The choice of row or column is made before summing, because the mask depends only on $p,b,s$. Use the injections for $c,a,t$. These full squared norms are $1-B+o(1)$ in absolute mean by [one product (4)](one-product.md) and orthogonality. The mean errors remain negligible after weighting by $P^2$ or $R^2$ because at fixed $b,p$ (equivalently $b,z$) each sum over $s$ of a weight is at most $n$. Now
$$
 \frac{n}{M_0}\sum_{b,s}\langle P^2+R^2\rangle=8w+o(1)
$$
by the pair estimates. This proves (7). Cauchy and $(x+y)^2\le2(x^2+y^2)$ give
$$
               \rho w\le \rho\sqrt{wB}
                        +4\sqrt{2w(1-B)q_\mathcal S}+o(1).        \tag{8}
$$
On taking limiting tuples the cases $w=0$ and $B=1$ are automatic. Otherwise divide and square to get (2) with $w,B$ at the working ranks.

## 5. Ranks and uniformity

For (2) take a common separated $k$ between $r$ and $\lceil A^{1/3}r\rceil$, then a separated $l$ between $\lceil k\max(U,n/T)\rceil$ and $j$. For a nonempty selection the multiplicative room in the latter interval tends to infinity by the interval hypothesis. The dyadic argument of [joint head charge §1](joint-head-charge.md) applies. We have $w\ge w_r$ and $B\le B_g(j)$. The function $\Psi$ is continuous, nondecreasing in its first argument and nonincreasing in its second. For the latter, on the positive branch differentiate $(\sqrt{x}-v)/\sqrt{1-v^2}$ in $v=\sqrt{y}$ to get $(v\sqrt{x}-1)/(1-v^2)^{3/2}$. At $y=1$ use $\Psi(x,y)\le(1-\sqrt y)/(1+\sqrt y)$. This completes (2).

If (1) fails on a sublist of positive original mass by a fixed tolerance, select precisely those violations and set $j$ to the largest ceiling of $Ar\max(m,n/m)$ there. Then $j<n$, the selection is in the interval of (2) and $B_g(j)$ still has the fixed deficit. This contradicts vanishing mean positive score. All choices of lists, ranks and thresholds can be made on a contrary subsequence, giving the stated uniformity.

## 6. A gain when the adjacent energies differ

With $x_r=B_f(r),y_r=B_h(r)$ one can strengthen (1) on the same lists to
$$
  \boxed{\quad b_*\ge w_r+
            \frac{(x_r-y_r)^2}{16(1-w_r)}-o(1).\quad}              \tag{9}
$$
At $w_r=1$ the additional term is defined as zero. The right side before the error is the supremum of
$$
      (1+\lambda^2)w_r+\lambda(x_r-y_r)/2-\lambda^2
                      \qquad (|\lambda|\le1/2)
$$
since $|x_r-y_r|\le 2(1-w_r)$. Thus it is continuous and nondecreasing in both head masses, by the nonnegative coefficients of the affine tests.

At the working ranks of §3 put $x=B_f(k),y=B_h(k)$, $d=(x-y)/4$. Use $\theta,\phi,\alpha$ of [joint head charge (1)–(3)](joint-head-charge.md), with $\theta+\phi=w$. In addition to those pair estimates we have
$$
     \langle R V\rangle=\langle P Z\rangle=\langle P R\rangle=d+o(1).
$$
Indeed $PR=(D^2-L^2)/4$ on the matching, and the other products differ from this one by pairings of heads with separated tails, negligible in absolute pair mean. This gives the same integrated estimates on any selection.

Keep the low test $P$ and replace the high test $R$ by $R'=R+\lambda P$ for fixed real $\lambda$. Its rank at fixed $a,b$ before the factor $W$ is still at most $2k$. On a small-score selection the replacements and §4 give
$$
       \int(P W_0K+R'XW_0K_t)=\rho(w+\lambda d)+o(1).
$$
The residual cost still vanishes by (7), with the same row estimate for $P^2(1-K_t)^2$. Apply $2uv\le u^2+v^2$ in (6) with $R'$ instead of $R$, retaining the missing equal-type norm. The coefficient square is now at most $\int P^2+\int_{\mathrm m}(R')^2+o(1)$ in the iterated limit. Consequently
$$
   2\rho(w+\lambda d)\le
      \rho B+\rho(w+2\lambda d)+\lambda^2\int P^2
                               -\int_{\mathrm e}(R')^2+o(1).
$$
Use $\int_{\mathrm e}(R')^2\ge 2\lambda\int R' V-\lambda^2\int V^2$ and $\langle V^2-P^2\rangle=\alpha-\theta+o(1)\le1-w+o(1)$ to conclude
$$
                \rho B\ge\rho\big(w+2\lambda d-\lambda^2(1-w)\big)-o(1).
$$
A finite mesh in $[-1/2,1/2]$ suffices. Apply the same selection of violations and working ranks as in §5, using monotonicity of the affine tests. This proves (9). The gain uses the imbalance of the **adjacent** spectra. No spectral separation is deduced from it alone.

[DATA] [Checks](check_two_way_switch.py), seed 567, verify 441 gain values, 9,261 affine comparisons, and 210 score coefficients by rational arithmetic. Numerical checks on 114 boards include 4,676 masked rank rectangles, 21,377 residual row/column bounds, 6,486 reverse transfers with 212 original-sign defects, 11,570 paired expansions with 2,570 unpaired probe terms (counting both signs), and 53,580 score expansions. The computations retain the finite errors. Their decay in the stated regime is a hand argument.

## 7. Different adjacent cutoffs and a strictness criterion

Keep the small-score assumptions of (1). For two common separated adjacent ranks $k\le h$ put $w_k=(B_f(k)+B_h(k))/2$ and define $\theta_{k,h},\phi_{k,h}$ by the squared matching norms of the half sum and half difference of the two bands $(k,h]$. Then in mean positive deficit on the list,
$$
 \begin{split}
 B_g(A\max(km,hn/m))&\ge w_k+\phi_{k,h}-o(1),\\
 B_g(A\max(hm,kn/m))&\ge w_k+\theta_{k,h}-o(1).                    \tag{10}
 \end{split}
$$
In particular the sum of the two left sides is at least $w_k+w_h-o(1)$. If $\liminf(w_h-w_k)>0$ each inequality forces a **strict** gain over $w_k$ in the lower-tail sense. For either left side $B'$,
$$
     \lim_{\epsilon\downarrow0}\limsup_n
            M_0^{-1}\#\{\tau\text{ on the list}: B'\le w_k+\epsilon\}=0 .
                                                                    \tag{11}
$$
This has no explicit modulus. If the band masses on the individual signs are $u,v$, a direct pointwise gain up to vanishing mean deficit is $(\sqrt u-\sqrt v)^2/4$.

Indeed use $P$ at rank $k$ and $R$ at rank $h$ in §§2–3 for the first bound, and exchange the ranks for the second. The tests have separate rank requirements. For the first take $l\ge\max(kU,hn/T)$ or $l=n$. On any selection the target before Cauchy is $\int(P^2+R^2)+o(1)$ by the separate projection identities and small score. The coefficient norm squared in (6) is bounded by the same quantity up to vanishing errors. Thus $2uv\le u^2+v^2$ yields $\int(P^2+R^2)\le\rho B+o(1)$. The bin argument of [switched heads §5](switched-heads.md) applies using $\max(kU,hn/T)$, attained at a selected endpoint. Restrict to any violating selection in each bin. The two bands are orthogonal to the earlier heads on the matching in absolute pair mean by [two heads §2](two-heads.md), giving (10) with its stated right sides. The explicit bound follows by the reverse triangle inequality.

If (11) fails, there is a positive-mass selection with one band norm tending to zero in mean. The weight over $b,s$ is the selected count divided by $n$, at most one by the $b,s,t$ key. The directed-pair lemma [two heads (6)](two-heads.md) forces $w_h-w_k=o(1)$ on that subsequence, a contradiction.

For example, on any dense small-score list saturating the common comparison in the sense that $B_g(Ak\max(m,n/m))\le w_k+o(1)$ in mean excess, if $\liminf(w_h-w_k)>0$ then
$$
          \frac{Ak}{h}\max(m^2/n,n/m^2)=O_{\Pr}(1).                \tag{12}
$$
Otherwise on a positive sublist this quantity tends to infinity, say with $m\ge\sqrt n$. The ratio of $Ak m$ to $\max(km,hn/m)$ tends uniformly to infinity there, so the first inequality of (10) and (11) apply with a slower diverging multiplier, contradicting saturation. Use the other inequality for $m\le\sqrt n$. The two-cutoff conclusion concerns $N=o(n^3)$. The subsequently received [two representation tests](../two-representation-tests.md) rule out the small-score premise at $N=O(n^2)$, provided that argument holds.

## 8. Rigidity at the common bound

Suppose a dense small-score list saturates the comparison of §7 at a common separated adjacent rank $k$,
$$
     \mathbb E_{\rm list}
           (B_g(Ak\max(m,n/m))-w_k)_+=o(1).
$$
Discard $o(n^3)$ occurrences so that this holds with a uniform vanishing upper error. Choose one working outer rank $l$ for the remaining selection as in §3, using the largest required cutoff with multiplier $A$ as upper endpoint, or full rank if that endpoint reaches $n$. Then $B_g(l)\le w_k+o(1)$. Equality up to $o(1)$ follows from (5) and the small-score comparison. Also $B_f(k)-B_h(k)=o(1)$ by (9).

Write
$$
          J_f(p,s)=D(p,s)f(p,s),\quad J_h(s,z)=L(s,z)h(s,z),
          \quad J_g(p,c)=G_l(p,c)g(p,c).
$$
Each of the three arrays is within $o(1)$ in normalized $L^2$ of its rounding to the nearest member of $\{0,1\}$, on the **whole** matrix. Denote the rounded arrays by $C_f,C_h,C_g$. Moreover, on the selected occurrences
$$
           \mathbb E_{\rm list}\mathbb E_p
               |C_f(p,s)-C_g(p,c)|=o(1).                         \tag{13}
$$
In particular there are linearly many columns on each side at normalized Hamming distance $o(1)$ from a common binary vector of density $w_k+o(1)$. This is a necessary condition at saturation, not a contradiction.

**Equality of the restricted vectors.** In (6) use $2uv=u^2+v^2-(u-v)^2$ with the truncated coefficients. The left side after integration is $2\rho w_k+O(1/M)+o_M(1)$, by the rank replacements and the small score, and the two squared budgets sum to at most $2\rho w_k+o_M(1)$. In the coefficient budget one can retain the omitted $\int_{\mathrm e}R^2$ and $\int_{\mathrm e}(P-P_M)^2$, since truncation is to zero and the cross term tends to zero at fixed $M$. The squared difference on equal types is $\int_{\mathrm e}(K_c-P_M V)^2$. All three quantities therefore sum to at most $O(1/M)+o_M(1)$. Let $M$ increase. On equal types $f_s=h_s=V$ and $D=P+R,L=P-R$, so
$$
           \int_{\mathrm e}\big((J_f-K_c)^2+(J_h-K_c)^2\big)=o(1).
$$
On any bounded mask of $p,b,s$ the integral of $K_c^2-K_c$ vanishes by the separated rank rectangle at fixed $b,s$. Use the sign of $(PV)^2-PV$ on the equal types as mask. The preceding squared estimates and Cauchy allow replacing $K_c$ by $PV$ there. Consequently $\int_{\mathrm e}|(PV)^2-PV|=o(1)$, and the same holds with each $J_f,J_h,J_g$ in place of $PV$.

**From the restriction to the full matrices.** For any one of the arrays $J$ and any fixed $\epsilon>0$, set $U=\min(1,\operatorname{dist}(J,\{0,1\})/\epsilon)$. Its values agree in mean absolute error across the corresponding angular flip in the full host, by [one product §2](one-product.md) and Lipschitz continuity. Therefore its row and column means are constant up to $o(1)$ in absolute mean. Indeed the proof immediately following (4) there tests the flip by an arbitrary row mark. It uses only bounded normalized norm and flip invariance up to that point. More explicitly for the $f$ orientation, with row mark $\psi$, the two weights on the entries of $U$ are $\psi(p)\mathbb E_z G(p,z)H(s,z)$ and $\mathbb E_z G(p,z)H(s,z)\psi(T_z s)$ where $T_zs$ here is the row with edge at label $s$ and symbol $z$. The cuts replace these weights by $\psi(p)/4$ and $\mathbb E\psi/4$ in squared mean. Transpose for column marks.

Thus if a fixed distance from binary occurs on a positive proportion of entries, almost every column (or row) has a positive density at some smaller fixed distance. For $J_g$ this is impossible by [outer residuals §2](outer-residuals.md), applying its general mask insertion at $v=c$ on type $11$. For $J_f$ let $A(p,s)$ mark such bad entries on one chosen value $i$ of $F(p,s)$ giving positive density, and let $B(b,s)$ be the selected count at $b,s$ divided by $n$. Before imposing $H(s,P_b p)=i$ the mass with masks $A,B$ on the table $(p,b)\mapsto P_b p$ is
$$
       \tfrac12\mathbb E_s(\mathbb E_p A(p,s))(\mathbb E_b B(b,s))+o(1)
$$
by the cut at fixed $s$. For at least one $i$ this stays positive along a subsequence, by summing both values first and using the nearly uniform bad-column lower bound. Imposing the same value of $H$ retains positive mass by [moving glue §§1,3](moving-glue.md), using a fixed positive level of the bounded weight if needed. This contradicts the equal-type estimate. Use the inverse table $(z,b)\mapsto T_b z$ for $J_h$. Thus all three distances tend to zero in probability. For each array $\mathbb E J^2=\mathbb E J$ by projection. Bounded second moments give $\mathbb E|J-C|=o(1)$ for the rounding $C$, and expansion of $\mathbb E(J-C)^2$ now gives the claimed squared convergence.

**Column agreement.** The same roundings agree on equal types in integrated mean by the restricted squared comparison and bounded coordinate loads. For fixed $c$ set $B_c(b,s)$ to the indicator of the selected key $b,s,c$. For each $i=0,1$ use the table $(p,b)\mapsto P_b p$ and the two masks
$$
      1_{\{F(p,s)=i,\ C_f(p,s)\ne C_g(p,c)\}},\qquad B_c(b,s).
$$
The joint mass with $H(s,P_b p)=i$ is negligible in mean over $c$. Moving glue implies that the mass before this extra test is negligible as well. Otherwise choose a sequence of $c$ with positive mass and vanishing equal-type mass. Sum over $i$. At each $s,c$ replace the remaining $F(p,b)$ by $1/2$ by its cut on these separate row and label sets. This proves (13). Keep the pairs $s,c$ at distance below a slowly vanishing tolerance. They have positive density since each has at most $n$ choices of $b$. Some edge in this bipartite graph has both degrees linear by dropping low-degree vertices. Its two neighborhoods give the common vector by the triangle inequality. Its density may be taken to be $w_k+o(1)$ by the column averages of $J_f$ and the rounding error, dropping an exceptional set of columns first.

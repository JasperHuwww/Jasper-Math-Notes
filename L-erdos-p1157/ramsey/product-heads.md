# Large multiplicity on discrepancies and a necessary product spectrum

[PROOF, provisional hand proof] This combines the two-colour switch of [opposite centres §2](../opposite-centres.md) with the column masks, fresh flip and marked reversals of p1157. It needs no assumption on a singular spectrum, the prism count or $Q_*$. It concerns a **single vanishing centre sign**, and uses the quadratic count.

## 1. Statement

Use the half regime, $N=O(n^2)$ and notation of [signed discrepancy](signed-discrepancy.md). Write $m=m(\omega)$ for full triangle multiplicity and define
$$
     U_a(p,s)=F(a,s)f(p,s)g(p,P_s a),\qquad
     U'_c(z,s)=H(s,c)h(s,z)g(T_s c,z).
$$
They are zero where undefined. Use $B_A(k)=\sum_{j\le k}\sigma_j(A/n)^2$ for arbitrary zero-padded matrices. Let $S\subset Y$ have $|S|\ge\delta n$ for fixed $\delta>0$. If $K_\sigma=o(1)$ for either fixed sign, then there exists $k_n=o(n)$ such that
$$
 \boxed{\quad
     \liminf_n\inf_{|S|\ge\delta n}\left(
         \mathbb E_a B_{U_a1_S}(k_n)+
         \mathbb E_c B_{U'_c1_S}(k_n)\right)>0 .\quad}              \tag{1}
$$
In particular $\liminf\min(K_+,K_-)>0$ if on even one sequence of positive-density sets $S$ the two families together have
$$
 \lim_{L\to\infty}\limsup_n
  \left(\mathbb E_a\sum_{\sigma_j(U_a1_S)>L\sqrt n}
                              \sigma_j(U_a1_S/n)^2
       +\mathbb E_c\sum_{\sigma_j(U'_c1_S)>L\sqrt n}
                              \sigma_j(U'_c1_S/n)^2\right)=0.      \tag{2}
$$
The thresholds here use raw singular values. Indeed the remaining $k_n$ terms contribute at most $2k_n L^2/n$ for fixed $L$. For example an $O(1/n)$ bound for the sum of the two mean normalized fourth singular sums suffices by the inequality $x^2\le n x^4/L^2$ for $x>L/\sqrt n$. The criterion concerns the products, which may have quite different spectra from the three individual signs.

## 2. A positive mass of discrepancies must survive at growing multiplicity

Use $\int_S$ for the sum over triangles with $b,s\in S$ and rows $p\in A_b$ divided by $n^4$. Put $B_\omega=\{p\in A_b:g(p,c)g(a,P_b p)=-1\}$, and write $1_B$ for membership. We claim
$$
       \lim_{L\to\infty}\liminf_n\inf_{|S|\ge\delta n}
                      \int_S 1_{m>L}1_B>0.                       \tag{3}
$$
Otherwise on a subsequence choose $S$ and $L_n\to\infty$ with this integral tending to zero. We may choose $L_n$ sufficiently slowly to satisfy the following two extra conditions:
$$
 \begin{split}
   n^{-3}\sum_{\tau:m\le L_n}|Q_\tau| &=o(1),\\
   n^{-3}\#\{\tau:m\le L_n,\ d_{bs}\ge-\eta_n\}&=o(1),
 \end{split}                                                      \tag{4}
$$
where $d_{bs}=(2/n)\sum_{p\in A_b}f(p,s)h(s,P_b p)$ and $\eta_n\downarrow0$ slowly enough for $|d_{bs}+d_{sb}|\le\eta_n$ outside $o(n^2)$ pairs. For precision, at each fixed integer $L$ the two estimates hold as $n\to\infty$, by [centre split (3a)](../centre-split.md) and [fibre descent §5, (14)](../fibre-descent.md). The latter uses [column masks §7](../column-masks.md) on the agreement rows, where the path rule for either sign gives the same answer. If (3) fails, pick successive fixed integers with the inner lower limits tending to zero, then choose $n$ arbitrarily large at each such integer to get (4) simultaneously. Decreasing a cutoff after the selection would not suffice.

By [marked reversals (1),(3)](../marked-reversals.md) with all rows and labels in $S$, the total discrepancy is bounded below. Thus the low family $\mathcal L=\{\tau:b,s\in S,\ m\le L_n\}$ has $\Omega(n^3)$ occurrences. The complementary restricted family $\mathcal P$ has $n^{-3}\sum_{\mathcal P}|1-Q_\tau|=o(1)$ by the assumed loss of discrepancies and degree concentration at $b$. Write $L_{bs},P_{bs}$ for their counts. By [opposite centres §2, (8)](../opposite-centres.md),
$$
                              \sum_{bs}L_{bs}P_{sb}=o(n^4).       \tag{5}
$$
Indeed on the opposite pair the shared comparison would have to be positive from the high-$Q$ side and equal to a specified sign times $g(i,t)$ from the low-$Q$ side. At fixed $b,s$ the two coordinates vary independently and injectively in the two lists. Cut discrepancy excludes a dense family of such pairs.

But almost every low occurrence has $d_{bs}<-\eta_n$, hence $d_{sb}\ge0$. At the reverse labels there are at least $n/8-o(n)$ triangles off negligible label pairs by [reverse words §5](../reverse-words.md). They too have both labels in $S$. The low part of these reverse lists costs $o(n^4)$ after multiplication by $L_{bs}\le n$, by the second line of (4). This gives a lower bound $(n/8)|\mathcal L|-o(n^4)$ in (5), a contradiction. This proves (3). The switch here is used to transfer discrepancy to large multiplicities. It does not assert that every low-$Q$ triangle has large multiplicity.

## 3. Two product signs on the same row

Take a slowly growing $l_n$ for which (3) holds with a uniform lower bound at $m>l_n$. Write $\int^*$ for $\int_S$ on this restriction. In particular
$$
                       \liminf_n\inf_S\int^*1_B F(p,s)>0.         \tag{6}
$$
Otherwise choose a failing sequence of $S$. Draw a uniform triangle in the restriction. These lists have total size $\Omega(n^3)$ by (3). The mean relative size of $B_\omega$ is bounded below. The full multiplicity and the restricted multiplicity need not be equal, so first discard those roots with **restricted** multiplicity at most $\sqrt{l_n}$. There are at most $n^3/l_n$ roots in the restriction, so the discarded mass is $o(n^3)$. In the remaining law $s$ has atoms $O(1/n)$ globally and $O(1/\sqrt{l_n})$ conditionally on the outer triple by uniqueness there. Now [fresh flip (4)–(5)](../fresh-flip.md) rules out negligible $F$ incidence on the common set $B_\omega$. This proves (6). The same holds for $H(s,z)$, $z=P_b p$, by pushing $B_\omega$ forward along $P_b$.

On discrepancy tests the two baseline implications of [centre split (3)](../centre-split.md) give
$$
        F(p,s)=1\ \Longrightarrow\ g(p,t)=-\sigma,\qquad
        H(s,z)=1\ \Longrightarrow\ g(p,t)=\sigma
$$
except for $o(n^4)$ choices. The two products satisfy $U_a(p,s)=f(p,s)g(p,t)$ and $U'_c(z,s)=-h(s,z)g(p,t)$ up to the angle error at $b$. Therefore
$$
       -\sigma\int^*1_B\big(U_a(p,s)+U'_c(z,s)\big)
                   =2\int^*1_B\big(F(p,s)+H(s,z)\big)+o(1).      \tag{7}
$$
In particular the two unknown contributions from tests with both incidences missing cancel. Testing only one product does not give this cancellation.

## 4. A rank bound by counting distinct outcomes

For fixed $a,b$ form the zero-padded matrix $Z_{ab}(p,s)$ which on the retained columns $s$ equals $1_{B_\omega}(p)$ and is zero otherwise. The pair $a,b,s$ determines the triangle. For fixed $a,b$ there are at most $n$ triangles **in the unrestricted system**. All columns with the same $c$ are identical and every used $c$ has more than $l_n$ representations before the label restriction. Hence the rank is at most $k_n=\lceil n/l_n\rceil$. Use $U_a1_S$ against this matrix and project onto its column space. Cauchy–Schwarz gives
$$
          \left|\int^*1_B U_a(p,s)\right|
                      \le\big(\mathbb E_a B_{U_a1_S}(k_n)\big)^{1/2},
$$
since $\|Z_{ab}\|_2\le1$ in uniform probability. On swapping inputs, the test matrix at fixed $c,b$ has at most $k_n$ distinct nonzero columns indexed by $a$, transported onto $z=P_b p$. It gives the same bound for the second contribution with $U'_c$. Now (6)–(7) prove (1).

The argument also yields a quantitative conditional scale: if a positive discrepancy mass is known on $m>l_n$ for any prescribed divergent $l_n$, then the same rank bound holds there. For linear multiplicity this gives bounded rank in at least one family. At abstract sublinear multiplicity the rank may grow almost linearly. No separate assertion for each family or strict half-density gap follows.


## 5. Finite accounting

There is a direct identity before discarding any exceptions. Put $x=g(p,t), y=g(r,z), I=F(p,s), J=H(s,z)$. Then
$$
 -\sigma(U_a(p,s)+U'_c(z,s))
     =2(I+J)-4(I1_{\{x=\sigma\}}+J1_{\{y=\sigma\}})+\sigma(x+y).
$$
On discrepancy rows the middle correction uses exactly the two restricted baseline errors, bounded by the unrestricted counts. The last term uses only the angle at $b$. This is an alternative check on (7).

[DATA] [check_product_heads.py](check_product_heads.py) tested 7,108 sign identities, including 3,558 above a nonzero multiplicity cutoff, on 114 boards. It checked the full versus restricted counts, including 890 root selections where some representations were deleted, 1,934 projection bounds and 936 aggregate bounds. These finite checks include failures of the angle law and do not test limiting positivity.


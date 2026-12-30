# Vanishing of the entire bounded singular scale at a missing centre

[PROOF, provisional hand proof] This combines the column-mask obstruction of [p1157 §12.182, column masks §§2–6](../column-masks.md) with a decomposition of two matrices, a weighted sign argument, and six-cycle parity. All parts have size $n$. We assume the half regime and $N=o(n^3)$ as in [centre split §1](../centre-split.md). The output is $Y$. Write $f,g,h$ for the signs on $XY,XZ,YZ$, and use $H_0=h^\top$ as a matrix with the same column labels as $f$. Neither the quadratic count nor an a priori spectral rate is used in the main assertion.

## 1. Statement

Use $Q_*$, $K_-$ and the triangles from [missing paths §§1–2](../missing-paths.md). For an unnormalized real matrix $R$ define
$$
      \mathcal L_L(R)=\frac{1}{n^2}
                      \sum_{\sigma_j(R)\le L\sqrt n}\sigma_j(R)^2
                  \qquad(0<L<\infty).
$$
Then
$$
 \boxed{\quad K_-+|Q_*|=o(1)\quad\Longrightarrow\quad
      \mathcal L_L(f)+\mathcal L_L(H_0)=o(1)
                    \quad\text{for every fixed }L.\quad}         \tag{1}
$$
In other words, both matrices must have almost all their squared singular mass above every fixed multiple of $\sqrt n$. Equivalently, on the given sequence each is within $o(n)$ in Frobenius norm of matrices of rank $o(n)$. To see this, take a cutoff $L_n\to\infty$ sufficiently slowly and use the square sum $n^2$. Conversely a rank-$r$ approximation with squared error $o(n^2)$ leaves at most $rL^2 n+o(n^2)$ squared mass at or below the indicated scale, by the singular value approximation theorem.

In particular, suppose $D_4M=o(1)$ in the notation of centre split, where $D_4$ is for $g/n$ and here $M$ denotes the normalized triangle multiplicity second moment. If either adjacent shadow, or just the sum of their two low masses, has positive lower limit at **some** fixed cutoff, then
$$
                          \liminf K_+>0,\qquad \liminf K_->0.     \tag{2}
$$
Indeed $|Q_*|\le2\sqrt{D_4M}$ and the occupied sign has the existing lower bound in centre split (1). On a subsequence with $K_-\to0$, (1) would contradict the low-mass hypothesis. The condition in (2) is weaker than uniform integrability of the squared singular values of one adjacent sign matrix at the $\sqrt n$ scale. It allows unbounded $M$. The bounded-$M$ result in column masks §1 requires no additional assumptions and should still be used in that case.

## 2. A matrix with columns supported on agreement

Write $P_b:A_b\to B_b$ for the matching at $b$. Fix $\eta_n\downarrow0$ sufficiently slowly that
$$
 d_{bs}=\frac2n\sum_{p\in A_b} f(p,s)h(s,P_b p),\quad
 S_b=\{s:d_{bs}\ge-\eta_n\}
$$
satisfy $\#\{(b,s):s\notin S_b,\ b\notin S_s\}=o(n^2)$. This follows by the approximate skew in [reverse words (7)](../reverse-words.md). Define
$$
 V_b(p,s)=1_{A_b}(p)1_{S_b}(s)\frac{f(p,s)+h(s,P_b p)}2.
$$
This notation is local to this note. The $s$-column for $s\in S_b$ equals $f(p,s)$ on $D_s=\{p\in A_b:f(p,s)=h(s,P_b p)\}$ and is zero elsewhere. We first prove
$$
                       \mathbb E_b\mathcal L_L(V_b)=o(1)
                   \quad\text{for every fixed }L.                \tag{3}
$$

Let $W_b$ be the singular part of $V_b$ at values at most $L\sqrt n$. Each of its columns has Euclidean norm at most $\sqrt n$, and its inner product with the corresponding column of $V_b$ equals its own squared norm, since it is an orthogonal projection on the left. For a triangle
$$
  (a,s,t),\quad(r,b,t),\quad(r,s,c)
$$
with missing outer pairs put $v_{abc}(p)=1_{A_b}(p)g(p,c)g(a,P_b p)$. The path error identity (2) of missing paths gives, outside $o(n^4)$ tests on all triangles,
$$
 v_{abc}(p)=
 \begin{cases}
 f(p,s) & p\in D_s,\\
 -g(p,t) f(p,s) & p\in A_b\setminus D_s .
 \end{cases}                                                     \tag{4}
$$
Indeed on $g(p,t)=-1$ the required sign is $f(p,s)$, and on $g(p,t)=1$ it is $h(s,P_b p)$. These alternatives partition the tests up to the angle error at $b$.

For $s\in S_b$ this yields in triangle mean absolute error
$$
         \frac1n\langle W_b(:,s),v_{abc}\rangle
                =\frac1n\|W_b(:,s)\|_2^2+o_{L^1}(1),              \tag{5}
$$
where inner products and norms here are Euclidean. To remove the errors in (4), use Cauchy–Schwarz in the column, then in the triangles. On $A_b\setminus D_s$ the signed column weight is independent of $t$ at fixed $b,s$, and each $b,s,t$ determines at most one triangle. Clip the weight to $[-C,C]$, costing at most $1/C$ in normalized absolute sum per column. Cut discrepancy of $G$ gives vanishing absolute mean over $t$ for fixed $C$. Send $C$ to infinity. On $D_s$ use the projection identity. It is important that the test column depends only on $b,s$ and not on the outer triple.

Suppose (3) fails. For some fixed $\rho>0$ there are $\Omega(n^2)$ pairs $b,s$ with $s\in S_b$ and right-hand column energy at least $\rho$ on a subsequence. Each such pair has at least $n/10$ triangles except for $o(n^2)$ pairs by the $n(1+d_{bs})/8+o_{L^1}(n)$ count. Retain the triangles with left side of (5) at least $\rho/2$, still $\Omega(n^3)$ in total. For each fixed $a,b,c$ their number is at most $4L^2/\rho^2$, because
$$
        \sum_s |n^{-1}\langle W_b(:,s),v_{abc}\rangle|^2
               \le n^{-2}\|W_b\|_{\rm op}^2\|v_{abc}\|_2^2
               \le L^2.
$$
The label $s$ and the outer triple determine the occurrence. The bound is on the retained table only. Full multiplicities can be arbitrarily large.

Choose $b$ with $|A_b|=n/2+o(n)$, $\Omega(n^2)$ retained entries and $o(n^3)$ path comparison errors, by averaging. Trim columns below $\delta n$ entries for sufficiently small fixed $\delta$. In the table $C(a,s)=c$ the columns are injective and rows have bounded multiplicity as above. The masks have relative size at least $1/2-o(1)$ on $A_b$, by the definition of $S_b$. Equation (4) gives
$$
                  g(p,C(a,s))=g(a,P_b p) f(p,s)\quad (p\in D_s)
$$
apart from $o(n^3)$ errors. This is precisely the forbidden table in column masks §§2–6. This proves (3). This invocation uses just the table obstruction, not the bounded full-multiplicity conclusion of that note.

## 3. Separating the singular scales

Suppose (1) fails on a subsequence for some fixed $L$. By further extraction let $\mathcal L_j(f)+\mathcal L_j(H_0)$ converge for every positive integer $j$. Their limiting values are increasing and bounded by two. We can choose integers $l_n\to\infty$ sufficiently slowly, $l_n=o(\sqrt n)$, so the following hold.

* The total squared mass divided by $n^2$ of the two matrices between $l_n\sqrt n$ (excluded) and $l_n^2\sqrt n$ (included) tends to zero.
* $\mathbb E_b\mathcal L_{l_n^2}(V_b)\to0$.

Indeed at a fixed integer $j$ the limiting difference between cutoffs $j^2$ and $j$ tends to zero as $j\to\infty$, and (3) applies for each $j^2$. Take $l_n$ piecewise constant.

Let $R,S$ be the two low matrices from $f,H_0$ respectively up to $l_n\sqrt n$. The high remainders above $l_n^2\sqrt n$ have rank at most $n/l_n^4$ each. Define for matrices $A,B$ with the respective row domains
$$
      \mathcal T_b(A,B)(p,s)=1_{A_b}(p)1_{S_b}(s)
                                   (A(p,s)+B(P_b p,s)).
$$
The transformation preserves the separate rank bounds and is a sum of two contractions on Frobenius and operator norms. Since $2V_b=\mathcal T_b(f,H_0)$, we conclude that $\mathcal T_b(R,S)$ is the sum of a matrix of rank at most $3n/l_n^4$ and an error with mean squared Frobenius norm $o(n^2)$. Here we use the high part of $2V_b$ taken by splitting $V_b$ at $l_n^2\sqrt n$, and the two high remainders. On the other hand $\|\mathcal T_b(R,S)\|_{\rm op}\le 2l_n\sqrt n$. Project onto the column space of its rank approximation and the orthogonal complement. We obtain
$$
               \mathbb E_b n^{-2}\|\mathcal T_b(R,S)\|_F^2
                         \le 12/l_n^2+o(1)=o(1).                  \tag{6}
$$
This step allows cancellation between the two low matrices. The next steps exclude exactly that possibility.

## 4. Forcing the opposite sign on the remaining pairs

Clip $R,S$ entrywise by the same odd truncation at $C_n\to\infty$, sufficiently slowly, to obtain $r(p,s),z(t,s)$. Each column in all four matrices has squared norm at most $n$. Define the weights
$$
                  w_s=\mathbb E_p r(p,s)^2+\mathbb E_t z(t,s)^2
                  \ \in[0,2].
$$
They have positive mean bounded away from zero. Indeed $\langle R,f\rangle_F=\|R\|_F^2$ and the analogous identity holds for $S$. Clipping loses at most $1/C_n$ per normalized column in the pairing with its sign vector. Apply Cauchy–Schwarz and the assumed failure of (1). By oddness and contraction (6) still holds after clipping.

Write $\sigma_{bs}=1$ if $s\in S_b$ and $-1$ otherwise, and use
$$
 L_{bs}=\frac1n\sum_{p\in A_b}\big(r(p,s)^2+z(P_b p,s)^2\big),\qquad
 I_{bs}=\frac1n\sum_{p\in A_b}r(p,s)z(P_b p,s).
$$
Two useful estimates are
$$
               L_{bs}=w_s/2+o_{L^1(b,s)}(1),\qquad
                      \mathbb E_{bs}w_b I_{bs}=o(1).              \tag{7}
$$
For the first use the cut bounds on $F,H$ with the clipped squares, choosing $C_n$ to diverge slowly enough that the two cut errors times $C_n^2$ tend to zero. For the second, put $G_w(p,t)=w_b$ if $(p,b,t)\in E$ and zero otherwise. This is bounded by two by linearity. With the original matrices the sum is $n^{-3}\langle G_w,RS^\top\rangle_F$, bounded in absolute value by $2l_n/\sqrt n$ by the operator bound on $R$ and the Frobenius bound on $S$. Replacing by the clipped matrices costs $O(1/C_n)$ by bounding $G_w$ absolutely, separating $p,t$ at each $s$ and using the column first moments. In particular no cut estimate for the clipped matrices is required.

Set $\bar w=\mathbb E_s w_s$. Equation (7) gives
$$
             \mathbb E_{bs}w_b(L_{bs}+2I_{bs})
                                      =\bar w^2/2+o(1).
$$
The summand is nonnegative, and by (6) the part with $\sigma=1$ tends to zero. On the other hand
$$
 \mathbb E_{bs}w_b1_{\{\sigma_{bs}=-1\}}\,2L_{bs}
    =\mathbb E_{bs} w_b w_s1_{\{\sigma_{bs}=-1\}}+o(1)
    \le \bar w^2/2+o(1)
$$
by interchange of $b,s$, since both signs are negative only on $o(n^2)$ pairs. The bound $L+2I\le 2L$ is therefore attained in weighted mean on $\sigma=-1$. We have proved
$$
 \begin{split}
 \mathbb E_{bs}\frac{w_b}{n}\sum_{p\in A_b}
        (r(p,s)+\sigma_{bs} z(P_b p,s))^2 &=o(1),\\
 \mathbb E_{bs} w_b w_s 1_{\{\sigma_{bs}=\sigma_{sb}\}} &=o(1).
                                                                    \tag{8}
 \end{split}
$$
For the second assertion the two weighted negative masses sum to $\bar w^2+o(1)$ and their overlap is negligible. Weighting by $w_b$ makes the energy weights symmetric in the two labels, even if they are very unequal.

## 5. A common set of nonzero coordinates

Choose a fixed $\delta>0$ such that $U=\{s:w_s\ge\delta\}$ has size at least $\delta n$ along the subsequence. By (8) the unweighted errors on $U\times U$ vanish. Moreover
$$
          \mathbb E_p r(p,s)^2
            =\mathbb E_t z(t,s)^2+o_{L^1(s\in U)}(1).
$$
Indeed use $|r^2-z^2|\le|r+\sigma z|(|r|+|z|)$ in the sum over $b,s\in U$, then the first estimate in (7) separately on each term. Thus for most $s\in U$ the two second moments are each at least $\delta/3$. A second-moment bound by itself would not give positive support at fixed height for the clipped arrays when $C_n$ grows. We address that issue next.

By the pairing argument at the start of §4 the sum of the mean absolute values of $r,z$ is bounded below by a fixed constant. Choose $\delta$ above sufficiently small that columns with $w_s<\delta$ contribute at most half this lower bound, using $\mathbb E_p|r|+\mathbb E_t|z|\le\sqrt{2w_s}$. On $U$ their first moments also agree up to vanishing mean absolute error, by (8), $||r|-|z||\le|r+\sigma z|$ and the same cut estimates. Hence on a subset of $\Omega(n)$ labels in $U$ the mean absolute value of $r$ exceeds some fixed $\lambda>0$. By the bound on its second moment, $|r|\ge\lambda/2$ on at least $\lambda^2 n/4$ positions in each such column.

On $X,Z$ take the simple bipartite graph $J$ of actual edges with labels $b\in U$. All but $o(n)$ vertices on either side have degree at least $\delta n/3$ by the cut bounds on $F,H$. For a threshold $\theta\in[\lambda/4,\lambda/2]$ let
$$
   P_s=\{p:|r(p,s)|\ge\theta\},\qquad
   T_s=\{t:|z(t,s)|\ge\theta\}.
$$
We can choose a common threshold, possibly varying with $n$, so that for all but $o(n)$ of the indicated labels only $o(n^2)$ edges of $J$ disagree on membership in $P_s,T_s$. Indeed average the threshold uniformly and bound the disagreement probability by $4||r|-|z||/\lambda$ on each edge. Use (8), then Markov with a slowly vanishing tolerance.

These approximate vertex partitions have only boundedly many distinct profiles up to any vanishingly slow tolerance. Here are details. For each fixed $\epsilon>0$ choose a maximal subfamily with $|P_s\triangle P_{s'}|\ge\epsilon n$ between any two members. Its size is at most an absolute constant depending on $\delta$ for all sufficiently large $n$. Otherwise take a fixed number $h>2^{\lceil 4/\delta\rceil}$ of separated members and form the binary membership atoms on both sides. Only $o(n^2)$ edges join different atoms by the union bound. Each row atom of size at least $\epsilon n/2^{h+1}$ must have a corresponding symbol atom of size at least $\delta n/4$, by the degree bound. There are at most $4/\delta$ such large row atoms. The small row atoms together contain at most $\epsilon n/2$ vertices. Two of the $h$ memberships agree on all large atoms by pigeonhole, a contradiction. Taking $\epsilon\downarrow0$ slowly and using maximality now gives a subset $U'\subset U$ of size $\Omega(n)$ and a set $P$ of size $\Omega(n)$ with $|P_s\triangle P|=o(n)$ uniformly for $s\in U'$.

## 6. Six-cycle contradiction

Keep the edges $(p,b,t)$ with $p\in P$ and $b\in U'$. There are $\Omega(n^2)$ by the cut estimate on $F$. Put
$$
       u_e(s)=\operatorname{sign} r(p,s)\operatorname{sign} z(t,s),
                          \qquad e=(p,b,t),
$$
with an arbitrary fixed sign at zero. Then
$$
                u_e(s)=-\sigma_{bs}\qquad(s\in U')               \tag{9}
$$
apart from $o(n^3)$ choices of edge and test. In fact missing membership in $P_s$ costs $o(n^3)$, and otherwise a sign error costs at least $(\lambda/4)^2$ in (8). No division by a small entry is used.

Keep a densest choice of the diagonal sign $u_e(b)$, preserving density. For two remaining edges $e,e'$ of labels $b,s$, the comparison $u_e(s)u_{e'}(b)$ is negative except for $o(n^4)$ ordered pairs by (8)–(9). For pairs sharing their row or symbol the exceptions number $o(n^3)$. Indeed an erroneous edge and test determine the other edge at that endpoint, and an exceptional pair of labels admits at most $2n$ pairs with a common endpoint. For unrestricted pairs use the bounds $n$ and $n^2$ instead.

View these edges as a dense simple graph on $X,Z$. By the six-cycle lower bound it has $\Omega(n^6)$ ordered simple six-cycles. For example sum sixth powers of singular values, bound the top one from the constant vectors, then discard the $O(n^5)$ repeated-vertex walks. Adjacent errors spoil $o(n^3)n^3$ cycles and nonadjacent errors spoil $o(n^4)n^2$. On a surviving cycle the product of the fifteen comparisons is negative. At each test label the product of all six $u_e$ is positive by the paired endpoints. Multiplying at the six test labels and deleting the six equal diagonal signs gives a positive product of the fifteen comparisons, a contradiction. This is the parity argument from [product columns §1](../product-columns.md) with arbitrary signs at the two endpoints. It proves (1).

The argument leaves open the case of two sign matrices with all their mass on the diverging scales. It does not show a strict half gap.

## 7. A moving cutoff and a localized hypothesis

There is a scale-sensitive form. Let $1\le R_n=o(n)$ be any choice of scales. Keep the same $S_b$ as in §2. Suppose $K_-=o(1)$ and for every constant $C$,
$$
    n^{-3}\#\{\tau:s\in S_b,\ m(a,b,c)\le C R_n\}=o(1).             \tag{10}
$$
In place of $|Q_*|=o(1)$ it is enough to suppose
$$
      n^{-3}\sum_{\tau:s\in S_b} (Q_\tau)_+=o(1).                 \tag{11}
$$
Then
$$
          \mathcal L_{L\sqrt{R_n}}(f)+\mathcal L_{L\sqrt{R_n}}(H_0)
                         =o(1) \qquad\text{for each fixed }L.      \tag{12}
$$
Equivalently the two approximating ranks can be taken $o(n/R_n)$.

For (11), the path sign formula need only hold on the indicated triangles. The baseline application in [fibre descent §2](../fibre-descent.md) gives normalized error $Q_\tau/4+o(1)$ on typical triangles, sufficient by boundedness. In particular (11) follows if the mass of triangles with $s\in S_b$ and $D_4 m(a,b,c)>\epsilon_n$ tends to zero for some $\epsilon_n\downarrow0$, by the second-moment bound of centre split (3a) on the other triangles. If using the global hypothesis of §1, the absolute path error follows directly from missing paths (2).

Now use the cutoff $L\sqrt{nR_n}$ on $V_b$. Failure of the corresponding (3) would give a selection of positive triangle mass having at most $C_0R_n$ selected occurrences per outer triple by the same Bessel inequality. Restrict to full multiplicity $m>C R_n$ for arbitrarily large fixed $C$. At most a fraction $C_0/C$ of these occurrences can be selected. The remainder is negligible by (10), a contradiction. This step does not use a bounded-multiplicity gluing argument at a growing cutoff. In §3 choose $l_n=o(\sqrt{n/R_n})$ slowly and replace $\sqrt n$ in both thresholds by $\sqrt{nR_n}$. The rank bound becomes $3n/(l_n^4 R_n)$, so (6) is unchanged. The bound for the unclipped term in (7) now has factor $2l_n\sqrt{R_n/n}=o(1)$. The rest of the proof is identical.

At $R_n=1$, (10) is exactly the necessary escape property from [column masks §1](../column-masks.md). More generally if (10) holds for a specified sequence of scales, the improvement in (12) applies at those scales. If one already knows that the sum of the two squared singular masses at or below $L\sqrt{nR_n}$ has positive lower limit and $D_4 M=o(1)$, then vanishing of the missing bit would require a positive mass of triangles with $s\in S_b$ at multiplicities $O(R_n)$ on a subsequence. No upper bound on all multiplicities is implied.

## 8. Comparison and tests

The complementary [p1157 fibre descent §1](../fibre-descent.md) imposes a high singular projection requirement on **the other shadow $g$** on large fibres at small $Q$. Its polynomial-rate two-sign application uses the quadratic count and $D_4M=o(1)$. The proof above uses subcubic count and concerns the **two adjacent shadows**. It does not require that $g$ have a polynomial spectral rate, or give such a rate. Both results rely on provisional mathematical arguments.

[DATA] [check_missing_energy.py](check_missing_energy.py) used a numerical Jacobi rotation routine with checked orthogonality and diagonalization residuals on 114 boards. It checked the projection and rank bounds on 684 matrices, 4,560 weighted pair identities, the finite form of (5) with errors retained and the Bessel inequalities on 1,198 triangles with 5,535 branch tests. These are small numerical and algebraic checks, not a proof of spectral convergence. The six-cycle parity principle is separately checked in [check_diamond_endpoints.py](check_diamond_endpoints.py).

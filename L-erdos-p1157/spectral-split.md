# A sign action on the part below the spectral cutoff

[PROOF, working draft] Use [mixed spectrum](mixed-spectrum.md) in the half-density regime with subcubic box count and $K_5=o(1)$. Write $C_F=ff^\top/n$, $S=\sqrt{gg^\top/n}$ in Euclidean conventions, so $\operatorname{tr} S^2=n$. For a spectral truncation $A$ of $S$ let $g^A$ be the corresponding part of $g$ in its singular decomposition. For individual columns all distances and inner products will use normalized measure. Each $g_c^A$ has norm at most one by orthogonal projection.

## 1. Mixed factors

For real symmetric $A,B$ put
$$
      J(A,B)=\frac1n\sum_{p,q} A_{pq}B_{pq} C_F(p,q).
$$
This is bilinear and $J(A,A)$ need not be nonnegative for a general symmetric $A$, since $C_F$ has signed entries. For positive semidefinite $A,B$,
$$
      J(A,B)=\frac1{n^2}\sum_s
             \| A^{1/2}\operatorname{diag}(f_s) B^{1/2}\|_{\rm Frob}^2\ge0.
                                                                  \tag{1}
$$
In particular **one cannot deduce** $J(A,B)^2\le J(A,A)J(B,B)$ just from positive semidefiniteness of $C_F$. A safe hypothesis for this note is
$$
     J(S^{>L},S)\to0                                              \tag{2}
$$
along cutoffs $L\to\infty$ on a subsequence. This bounds both $J(S^{>L},S^{>L})$ and the high-low term. It follows for example if
$$
     \frac1n\sum_{p,q}(S^{>L}_{pq})^2\,|C_F(p,q)|\to0,
                                                                  \tag{3}
$$
by scalar Cauchy–Schwarz and $\sum S_{pq}^2=n$. In particular (3) follows if for each fixed $\tau>0$ the numbers of other $f$ rows of absolute inner product at least $\tau$ are bounded in probability over uniform rows. Use the entry bound $|S^{>L}_{pq}|\le1/L$ and the row square bound one. Neither (2) nor (3) is asserted under the sole failure of (2) in the earlier note.

Let $s,c,c'$ have arbitrary joint law with $(s,c),(s,c')$ separately diffuse. The trace argument in [mixed spectrum §3](mixed-spectrum.md), allowing a sign on each entry of the test measure, gives for two spectral truncations
$$
      \mathbb E|\langle g_c^A,f_s g_{c'}^B\rangle|
                       \ \le C\sqrt{J(A,B)}+o(1).                  \tag{4}
$$
Indeed the matrices of signed weights have absolute row and column sums bounded by $C$ after the stated normalization. In the bound for $A D_s B$ use $\|B^{1/2} U A^{1/2}\|_{\rm Frob}^2\le\|B\|_{\rm Frob}\|A\|_{\rm Frob}\le n$ for orthogonal $U$ and $D_s=\operatorname{diag}(f_s)$. The other factor is the norm in (1). Discarding $o(1)$ mass is allowed because each inner product is at most one in absolute value.

## 2. A masked equality

Use cutoffs from (2) and set $P_c=g_c^{S^{>L}}$ and $R_c=g_c-P_c$. Suppose that under the preceding joint law
$$
                    (1+f_s)(g_c-g_{c'})\simeq0 ,                  \tag{5}
$$
where $\simeq$ now denotes vanishing normalized $L^2$ distance in probability. Then
$$
        P_c\simeq P_{c'},\qquad f_s R_c\simeq R_{c'}               \tag{6}
$$
provided also that the negative-mask values of $R_c,R_{c'}$ are opposite up to vanishing error. We derive the first conclusion unconditionally under (5) and give a sufficient quantitative condition for the second below.

Indeed take the inner product of (5) against $P_c-P_{c'}$. The four terms involving $f_s$ tend to zero in mean by (4) with $A=S^{>L}, B=S$, including the two with a repeated letter. The remaining term is $\|P_c-P_{c'}\|_2^2$ by orthogonality. Thus (5) forces the high parts to coincide in mean square. This is stronger than closeness on the active positions.

For the other part of (6) one has the exact expansion up to $o(1)$ in mean,
$$
 \|R_{c'}-f_s R_c\|_2^2
       =\|R_{c'}\|_2^2+\|R_c\|_2^2-2\langle f_s g_c,g_{c'}\rangle+o(1).
                                                                  \tag{7}
$$
This follows by (4) for all terms involving a high factor. Also
$$
 \langle f_s g_c,g_{c'}\rangle
       =1-\langle g_c,g_{c'}\rangle+o(1)
       =\tfrac12\|R_c-R_{c'}\|_2^2+o(1)                            \tag{8}
$$
by (5), the mean degree at $s$ and coincidence of the high parts. Thus the missing term is $2\langle R_c,R_{c'}\rangle$ in (7). In particular that inner product has negligible negative part. In §3 we force it to vanish on the sampled pairs of interest.

## 3. Application with a dispersed first letter

The following argument is useful if the cutoffs in (2) may be taken sufficiently slowly. In particular it applies when the uniform bounded-in-probability row condition stated after (3) holds. Suppose we have
$$
                 \lim_{L\to\infty}\limsup_n J(S^{>L},S)=0 .         \tag{9}
$$
Use the original hole experiment of [mixed spectrum §2](mixed-spectrum.md). For any tolerance $\eta$ fixed, the labels in the second triangle with $m(a,b,c')\le\eta n$ contribute $O(L\sqrt\eta)+O(\sqrt{J(S^{>L},S)})$ in **absolute mean** to the correlation in (3) of that note. Use its §4 with signs inserted in the weight matrix and apply (4) to the high factors. Consequently for some fixed $\xi,\epsilon>0$ there is positive mass of records with
$$
          m(a,b,c')\ge\xi n,\qquad
          \langle f_s g_c,g_{c'}\rangle\ge\epsilon,\qquad
          d(w,g_c)\ge\epsilon .                                   \tag{10}
$$
Here $w=Z_\cdot(a,b)$ and $d$ is ordinary Hamming distance. Use the final estimates of [product columns §3](product-columns.md) for the distance bound. On this event $w\simeq g_{c'}$ by the large fibre estimate, and $g_c$ agrees with $w$ on the positive part of $f_s$. Hence (5) holds.

For a fixed hole and any fixed $c'$ the first letters $c$ with $d(w,g_c)\ge\epsilon$ have a distribution with maximum atom tending to zero in probability over the hole. Indeed a first label of conditional mass at least $\rho$ would have $m(a,b,c)\ge \rho n/8$. The large fibre estimate applies here as well. If a positive fraction of holes had such a label far from $w$, a positive fraction of all triangles would witness that failure. This proves the assertion by taking each fixed $\rho>0$. No normalization after restrictions in (10) is used.

For fixed $L$ one has $\sum_c\langle R_c,R_{c'}\rangle^2\le L^2$ by the operator bound on the low part, uniformly in $c'$. By the preceding atom estimate and the independent draws given the hole, $\langle R_c,R_{c'}\rangle=o(1)$ in mean absolute value on (10) at any fixed $L$. Choose $L=L_n\to\infty$ sufficiently slowly to retain this conclusion and (2) by (9). This proves the second conclusion of (6) by (7)–(8). Both low squared norms are at least $\epsilon-o(1)$ in this experiment, since the low vectors agree after the sign change and their common squared norm equals (8) up to vanishing error.

## 4. Obtaining the mixed bound from fixed high cutoffs

Condition (9) holds on a further subsequence whenever along a given subsequence
$$
          \inf_{L\ge1}\limsup_n J(S^{>L},S^{>L})=0 .              \tag{11}
$$
In particular this addresses the fixed-cutoff version of the alternative in [mixed spectrum](mixed-spectrum.md). It does not identify a common subsequence from a bare infimum of liminfs. All the quantities $J(S^{>L},S^{>L})$ and $J(S^{>L},S)$ decrease in $L$, by (1).

Indeed let $\alpha_{j,n}=n^{-1}\sum_{2^j<\lambda\le2^{j+1}}\lambda^2$ for the eigenvalues of $S$, $j\ge0$. Pass to a diagonal subsequence on which each tends to $\alpha_j$, so $\sum_{j\ge0}\alpha_j\le1$. For $L=2^k$, $A=S^{>L}$ and $B=S-A$ we have
$$
         J(A,B)\le \frac{L}{n}\operatorname{tr} A
           \le\sum_{j\ge k} 2^{k-j}\alpha_{j,n}.
$$
The first bound uses $D_s B D_s\le LI$ in positive semidefinite order for $D_s=\operatorname{diag}(f_s)$. At fixed $k$ the tail after bin $k+m$ is at most $2^{-m}$, uniformly in $n$. Thus the limsup is at most $\sum_{j\ge k}\alpha_j=o_{k\to\infty}(1)$. Now use (11). The monotonicity extends the result to all large cutoffs.

## 5. A fixed support for each participating column

On the positive-mass law (10) the two parts take a more concrete form. There are deterministic sets $E_c\subset X$, one for each symbol, such that in probability on this law
$$
\begin{aligned}
 P_c &\simeq 1_{X\setminus E_c} g_c,&
 R_c &\simeq 1_{E_c}g_c,\\
 P_{c'} &\simeq 1_{X\setminus E_c}g_{c'},&
 R_{c'} &\simeq 1_{E_c}g_{c'},\\
 |E_c\triangle E_{c'}|&=o(n),&
 |E_c|&\ge(\epsilon-o(1))n ,\\
 g_{c'} &\simeq g_c(1_{X\setminus E_c}+1_{E_c} f_s).
\end{aligned}                                                     \tag{12}
$$
This support can be read from either participating symbol without knowing the hole or the chosen edge.

To see this use (6), so $P_c+f_s R_c\simeq g_{c'}$ whereas $P_c+R_c=g_c$ exactly. Define
$$
             d_c(p)=\min\{|R_c(p)|,|R_c(p)-g_c(p)|\}.
$$
On $f_s(p)=-1$ twice this minimum is the distance from $P_c(p)-R_c(p)$ to the set of two signs. Therefore the expectation of $1_{\{f_s(p)=-1\}}d_c(p)^2$ is $o(1)$ on (10) with $p$ uniform. We may remove this indicator at the cost of truncating $d_c^2$ to one first. In fact for each fixed $c$, the test $\min(1,d_c^2)$ is bounded and independent of $s$. Cut discrepancy shows that, in mean absolute error over uniform $s$, its integral against the indicator differs from half its integral by $o(1)$ uniformly in $c$. The pair $(s,c)$ is diffuse.

Take $E_c=\{p:R_c(p)g_c(p)>1/2\}$. This gives $R_c-1_{E_c}g_c\to0$ in probability in the joint sample and hence in mean absolute value, by the uniform second moment bound. To upgrade to mean square, orthogonality gives
$$
          \|R_c\|_2^2=\langle R_c,g_c\rangle
                      =|E_c|/n+o_{L^1}(1).
$$
Also $\langle R_c,1_{E_c}g_c\rangle=|E_c|/n+o_{L^1}(1)$. Expanding the squared distance proves the first line of (12). This step rules out possible spikes in a partial singular sum without assuming a coordinate bound. The same proof applies to $c'$ since (6) is symmetric after multiplication by $f_s$ and $(s,c')$ is diffuse. The two indicators must then agree outside negligible mass by $|R_{c'}|\simeq|R_c|$. This proves (12) using the norm lower bound in §3.

For comparison, [split lists](ramsey/split-lists.md) of the parallel research thread obtains an analogous splitting by a set attached to a hole using only the two-mask moments. Here the spectral projection identifies one set attached to each participating column. At the level of a single symbol the current argument makes no assertion about entries not sampled in (10).

## 6. The diagonal version, also truncating the other matrix

One can obtain the **symbol-dependent** conclusion (12) along a subsequence under just
$$
      \inf_{L,M\ge1}\liminf_n J_M(S^{>L},S^{>L})=0,                \tag{13}
$$
where $J_M$ uses $C_F^{>M}$ in place of $C_F$, with the convention of [mixed spectrum](mixed-spectrum.md). The difference is that the second preimages need only have **linear total** mass and may be split among several labels. We give the proof using [split lists §§2–4](ramsey/split-lists.md) from the parallel thread.

First choose $L_j,M_j\ge1$ with $L_j\ge j$ and liminf in (13) at these cutoffs less than $1/j$. Increasing the first cutoff is allowed by (1) with $D_s=\operatorname{diag}(f_s^{>M_j})$. Put $B_j=2^j L_j$ and take $\eta_j\downarrow0$ with $B_j^2\eta_j\to0$. Use the diagonal selection in the split lists argument at these prescribed cutoffs and $\eta_j$, with $J_{M_j}(S^{>L_j},S^{>L_j})\le2/j$. For each $j$ the order $n$ may be taken arbitrarily large subject to this bound. Require also $M_j/\sqrt{m(a,b,c)}=o(1)$ in probability at a sampled triangle and work with the bounded error $\min(1,M_j/\sqrt m)$. This is possible by [triangle correlation (13)](triangle-correlation.md), or its direct consequence $m\to\infty$ in probability.

At the selected order choose $L$ among $2^r L_j$, $0\le r<j$, with
$$
        \frac{L}{n}\operatorname{tr}S^{>L}\le 2/j .
$$
Indeed the sum over these cutoffs is at most two, by summing $L\lambda$ over $L<\lambda$ for each eigenvalue and using $\sum\lambda^2=n$. Put $A=S^{>L}$. Then
$$
                           J_{M_j}(A,S)\le4/j.                     \tag{14}
$$
The first term $J_{M_j}(A,A)$ only decreased. For the other, use the estimate of §4 with the new diagonal weights. Their mean squares at each row are at most one by right singular projection of $f$. Consequently the average of $D_s(S-A)D_s$ in positive semidefinite order is at most $LI$ as before.

At each hole from the split lists result, before any trimming that depends on individual first preimages, take
$$
        T=\{s:m(a,b,c_s)\le\eta_j n\},\qquad U=S_{ab}\setminus T .
$$
These are whole fibres. On a positive fraction of holes both have linear size, $g_{c'}\simeq w$ on $U$, and there is a set $D$ of relative size bounded away from zero and one with
$$
                 g_c\simeq w(1_{X\setminus D}+1_D f_s)
                      \qquad(s\in T,\ c=c_s).                     \tag{15}
$$
Here and below use mean errors on the selected lists. The statement before final trimming follows from §4 of the cited note by retaining the whole $T$ in its moment argument. Any final deletion of whole fibres of small multiplicity can also be used. Thus (5) holds on independent choices $s\in T,s'\in U$ at these holes. Their law is bounded by a constant times the original experiment. Use the high and low parts $P_c,R_c$ at the chosen $L$.

We still have $\|P_c-P_{c'}\|_2^2=o(1)$ in mean. Indeed in the inner product of (5) with $P_c-P_{c'}$, the signed term is
$$
                  \langle f_s,(P_c-P_{c'})(g_c-g_{c'})\rangle .
$$
The second argument has norm at most four, and is fixed given the hole and the two labels. The first $s$ is conditionally uniform in its fibre. Thus replacing $f_s$ by $f_s^{>M_j}$ costs $o(1)$ **in the signed mean**, by the preceding multiplicity estimate and the norm bound of one on each low column. Now use (4) with those truncated diagonal weights and (14), separately on all four terms. The trace argument uses only the absolute row and column sums of its test matrix and the squared Frobenius expression (1), so no entrywise bound on a truncated column is needed. This gives the claim.

Finally take the average on $T$ at a fixed retained hole. Each symbol has mass $O(\eta_j)$ under this average, giving
$$
              \left\|\mathbb E_{s\in T} R_{c_s}\right\|_2^2
                         \le O(L^2\eta_j)=o(1) .
$$
This is the operator norm bound on the singular part of $g/\sqrt n$ below $L$, applied to the vector of symbol frequencies. By (15) and cut discrepancy on the linear set $T$, the average of $g_{c_s}$ is close to $w1_{X\setminus D}$ in normalized $L^2$. Thus
$$
                  P_c\simeq P_{c'}\simeq w1_{X\setminus D}
$$
in mean over the lists. Subtracting from the full columns gives (12) with $E_c,E_{c'}$ as in §5 and both sets close to $D$. This proves the claimed upgrade of the support from a function of the hole to a function of either participating symbol. It does not force any individual member of $U$ to have linear multiplicity.

In particular for these records and a fixed small enough $\tau>0$, the number of symbols $d$ with $d_{\rm Ham}(g_c,g_d)\le\tau$ is $O(L^2)$, outside negligible mass. Indeed $\|R_c\|_2^2$ is bounded below, the projection is contractive, and $\sum_d\langle R_c,R_d\rangle^2\le L^2$. The same holds at $c'$. The cutoff $L$ can diverge, so this is not a fixed separation conclusion.

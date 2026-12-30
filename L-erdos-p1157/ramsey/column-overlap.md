# Two projected columns on low comparisons

[PROOF, provisional hand proof for independent audit] We localize the positive-comparison step of [wider scales §§1–3](wider-scales.md) to a prescribed dense set of middle rows as well as a common dense set of labels. A low comparison forces a vanishing inner product of two columns of the entrywise product of a singular projection with the original sign. A matched change of coordinates transports the corresponding Gram matrix. We use both transfers below.

## 1. Statement

Use the half regime and notation of [flat centres §§1–2](flat-centres.md), including $N=O(n^2)$ and either $K_\sigma^Y=o(1)$. Assume only that for some fixed $0<\alpha<1$,
$$
 B_f(\lfloor n^\alpha\rfloor)=o(1),\qquad
 B_M(k)=\sum_{i\le k}\sigma_i(M/n)^2 .
$$
A triangle at a missing triple has edges $(a,s,t),(r,b,t),(r,s,c)$. Let $\eta_n\downarrow0$ sufficiently slowly for $|d_{bs}+d_{sb}|\le\eta_n$ on all but $o(n^2)$ pairs. For **every** $I\subset X,S\subset Y$ of densities bounded below, there is a constant $\gamma>0$ such that
$$
 \boxed{\quad\#\{\tau:r\in I,\ b,s\in S,\ d_{bs}\ge-\eta_n,\
                                Q_\tau\ge\gamma\}\ \ge\gamma n^3 .\quad}     \tag{1}
$$
Under a head bound for $h$ the dual conclusion allows $t$ in a prescribed dense set of symbols.

We will use the following fact without any spectral or centre assumption. For any dense $C\subset X,S'\subset Y$ there are $\Omega(n^3)$ triangles with $r\in C,\ b,s\in S'$ and $d_{bs}\ge-\eta_n$. Indeed write $\rho=|C|/n$, $\Gamma_{bs}=\{p\in A_b:f(p,s)=h(s,P_b p)\}$ and $x_{bs}=2|\Gamma_{bs}\cap C|/|C|$. By [strip supply §3 (5)](../strip-supply.md), $x_{bs}+x_{sb}=1+o_{L^1}(1)$ and the count with $r\in C$ at this order is $|C|x_{bs}/4+o_{L^1}(n)$. By [agreement cover §2 (5)](agreement-cover.md) restricted as in [wider scales §3](wider-scales.md), $\liminf\mathbb E_{b,s\in S'} x_{bs}(1-x_{bs})>0$. Thus on a positive fraction of unordered pairs in $S'$ both orders carry a positive fraction of $n$ occurrences, and at least one is favourable up to the stated exceptions. The six-cycle proof of the strict inequality tests the edges with $p\in C,\ b\in S'$ only against other labels in $S'$.

Suppose (1) fails on a subsequence and let $\mathcal L$ be the list with the first three restrictions in (1). We can pass to a subsequence on which $n^{-3}\sum_{\mathcal L}|Q_\tau|=o(1)$, by the negligible negative part in [fibre descent §2 (4)](../fibre-descent.md) and a diagonal choice for the positive part. This is a positive family by the preceding paragraph. Its full multiplicities escape each fixed bound by [fibre descent §5 (14)](../fibre-descent.md). As in [wider scales §1](wider-scales.md), [fibre descent §1 (1)](../fibre-descent.md) then yields positive energy in the first $n^{o(1)}$ singular directions of $g$. Indeed use a slowly diverging lower cutoff for the multiplicities and any fixed exponent $\zeta>0$. The norms of the columns above threshold $(m/n)^\zeta\ge n^{-\zeta}$ are bounded below independently of $\zeta$ on almost all of the list, and $t$ has atoms $O(1/n)$. Send $\zeta$ to zero slowly. Enlarge the rank by slowly many dyadic multiples, preserving $k=n^{o(1)}$, so the leading projection $D$ of $g$ at entry scale satisfies
$$
     \sqrt k\,\sigma_{k+1}(g/n)=o(1),\qquad B_g(k)\longrightarrow B>0 .
$$
Set $J(p,c)=D(p,c)g(p,c)$ entrywise. Every row and column has full probability norm at most one by projection, and their means are $B+o_{L^1}(1)$ by [one product §2 (4)](one-product.md). All subsequent full-space products and norms use uniform probability.

## 2. A tensor test against the adjacent matrix

Write $g_c(p)=g(p,c)$, $D_c(p)=D(p,c)$ and use analogous column notation for $t,J$. For **any** coefficients $|\theta_\tau|\le1$ supported on triangles, we have
$$
 n^{-4}\sum_\tau\theta_\tau\sum_{p\in A_b}
                  f(p,s) D_c(p)D_t(p)g(a,P_b p)=o(1).             \tag{2}
$$
Each triple $(b,c,t)$ specifies at most one occurrence since $r=T_b t$ and $r,c$ determine $s$. Also $(a,b,s)$ determines the triangle. Thus
$$
 n^{-4}\sum_\tau\sum_{p\in A_b} D_c(p)^2D_t(p)^2
 \le \mathbb E_p(\mathbb E_c D(p,c)^2)^2\le1.                     \tag{3}
$$

For each $b$ let $R_b(p,s)$ be the sum of $\theta_\tau 1_{A_b}(p)D_c(p)D_t(p)g(a,P_b p)$ over its triangles at $s$, divided by $n$. Then $\mathbb E_b\|R_b\|_2^2\le1$ by Cauchy and (3), with normalized Frobenius norm. Also for normalized nuclear norm,
$$
                         \mathbb E_b\|R_b\|_* \le k .             \tag{4}
$$
To see this expand $D(p,c)=\sum_{i\le k}d_i(p)v_i(c)$ in an orthonormal basis of the row space, with zero padding if necessary. Factor $R_b$ through indices $(i,j,a)$ with counting measure in $i,j$ and uniform probability in $a$. The two arrays are
$$
    1_{A_b}(p)d_i(p)d_j(p)g(a,P_b p),\qquad
              \theta_\tau v_i(c)v_j(t)
$$
where the second is indexed by $s$ and zero if $a,b,s$ gives no triangle. The first array has squared Hilbert–Schmidt norm at most one by the row energy bound. The second has squared Hilbert–Schmidt norm at most $k^2$ **after averaging in $b$**, by injectivity at $b,c,t$ and orthonormality. This gives (4) by Hilbert–Schmidt factorization and Cauchy. Testing $R_b$ against $f$, the first $\lfloor n^\alpha\rfloor$ terms of $f$ contribute $o(1)$ by the hypothesis and the remainder costs $O(k n^{-\alpha/2})=o(1)$. This proves (2).


## 3. Orthogonality on low comparisons

Put $K_Z(c,t)=\langle J_c,J_t\rangle$ and $K_X(r,r')=\langle J(r,\cdot),J(r',\cdot)\rangle$. We claim
$$
                        n^{-3}\sum_{\mathcal L}|K_Z(c,t)|=o(1).   \tag{5}
$$
In fact the claim applies to every low-comparison sublist for the separated projection above.

Use quadrants $ij$ for the two indicators $F(p,s),H(s,P_b p)$ at $p\in A_b$. Write $D_1=D_c(p)$, $D_2=D(a,P_b p)$ and $W=g(p,c)g(a,P_b p)$. With counting measure $n^{-4}$ on tests, we have
$$
                \int_{\mathcal L,\Gamma_{bs}} D_1^2=o(1).         \tag{6}
$$
Here are the list restrictions in this use of [one product §6 (17)–(18)](one-product.md). On the **whole** table the switch and the two placements give $\int_{00}(D_1-D_2)^2=o(1)$ as in (17), splitting $f$ at $\lfloor n^\alpha\rfloor$ at the final pairing of [agreement cover §3 (7)](agreement-cover.md). The cost is $o(1)+O(\sqrt{k/n^\alpha})$. On $\mathcal L$ one has $W=-1$ on $00$ off $o(n^4)$ errors by [fibre descent §2 (4)](../fibre-descent.md). Thus $\int_{\mathcal L,00}(D_1+D_2)^2=o(1)$ by the two rank tests on the sublist as in (18), first using the signs against a single projected factor. This gives (6) on $00$. The $11$ and $00$ integrals agree to $o(1)$ on **any** sublist. Replace $D_1^2$ by $J_c(p)$ on each rectangle at $b,s$, with error at most $\sqrt k\,\sigma_{k+1}(g/n)$ in the full rectangle normalization. The difference of row masks is $1_{A_b}(p)(f(p,s)+h(s,P_b p))/2$, a kernel on $p,s$ with vanishing normalized operator norm uniformly in $b$. Compose with the indicator of the sublist's columns $c$ at $b,s$ and test against $J$ as in [wider scales §2](wider-scales.md). This proves (6) without switching a restricted list.

On the mixed quadrants of $\mathcal L$ the same low-comparison baseline gives $W=\sigma f(p,s)g(p,t)$ except for $o(n^4)$ tests. Therefore
$$
       J_c(p)J_t(p)=\sigma f(p,s) D_c(p)D_t(p) g(a,P_b p)
$$
there up to an error of vanishing integrated absolute value by (3). On the agreement quadrants the two sides cost $o(1)$ in integrated absolute value by (6) and Cauchy with $\int D_t(p)^2\le1$. Use (2) with the weight equal to the sign of the desired partial inner product on $\mathcal L$ and zero otherwise. This gives
$$
            n^{-3}\sum_{\mathcal L}|\langle 1_{A_b}J_c,J_t\rangle|=o(1).
$$
Remove the mask at cost $o(1)$ after inserting the factor $1/2$. Indeed for fixed $c,t$ the mean absolute value over $b$ of $\langle f(\cdot,b),J_cJ_t\rangle$ is bounded by the normalized operator norm of $f$ times $\|J_c J_t\|_2$. The latter has squared mean at most one by the row energy bound. Use the injection at $b,c,t$ to bound the absolute errors before any selection. This proves (5).

## 4. Transport of Gram matrices

We have
$$
  n^{-3}\sum_{s,\ r,r'\in A_s}
        |K_X(r,r')-K_Z(P_s r,P_s r')|=o(1).                      \tag{7}
$$
By [one product §2](one-product.md) the product $J$ is invariant under the matched transposition,
$$
      n^{-3}\sum_{s,\ r,p\in A_s}
                   |J(r,P_s p)-J(p,P_s r)|=o(1).
$$
First clip $J$ at a fixed absolute height $T$, preserving this estimate. In $K_X$ of the clipped matrix restrict to symbols in $B_s$ and multiply by two. This costs $o_T(1)$ in mean absolute error by the cut of $H$, fixing the pair $r,r'$ first. Transposing both factors gives the corresponding column product on $A_s$ at $P_s r,P_s r'$. Remove the domain restriction by the cut of $F$, changing to the two symbols before bounding the absolute errors. To undo clipping, for example the mean absolute error in the whole row Gram matrix costs at most
$$
 2\mathbb E_c(\mathbb E_r |J(r,c)|)\,
                   (\mathbb E_r |J(r,c)|1_{\{|J(r,c)|>T\}})\le2/T.
$$
This uses only the column norm bound. The same holds for the other Gram matrix. Each pair in the sum of (7) has at most $n$ choices of label in either parametrization. Let $T\to\infty$ to conclude. No uniform integrability of the entry squares of $D$ is needed.

## 5. Compact row and column vectors

After a subsequence there are vectors $x_r,y_c$ in the unit ball of $\ell^2$ with the following properties.
* For every $\epsilon,\delta>0$ there is a fixed finite set of centres whose radius-$\epsilon$ balls contain all but $\delta n$ of each family for large $n$.
* We have $K_X(r,r')=\langle x_r,x_{r'}\rangle+o_{L^2(r,r')}(1)$ and $K_Z(c,t)=\langle y_c,y_t\rangle+o_{L^2(c,t)}(1)$.
* The norms are at least $B-o(1)$ in probability on both parts.

Indeed let $\lambda_i=\sigma_i(J/n)$ and take a subsequence on which each converges to $a_i$, with $\sum_i a_i^2\le1$. Choose $j_n\to\infty$ so slowly that $\sum_{i\le j_n}|\lambda_i^2-a_i^2|=o(1)$. Write a singular expansion in probability norms $J=\sum_i\lambda_i u_i v_i^\top$. Use $x_r=(\lambda_i u_i(r))_{i\le j_n}$ and $y_c=(\lambda_i v_i(c))_{i\le j_n}$, padding by zeros. The row and column energy bounds give the unit ball constraint. Beyond fixed $d$ the mean squared tails are at most $\sum_{i>d} a_i^2+o(1)$, yielding the first property by a finite-dimensional net and Markov. The squared Gram errors equal $\sum_{i>j_n}\lambda_i^4\le1/(j_n+1)$. The mean of a whole row of $J$ differs from its truncated mean by $o(1)$ in row $L^2$, by the residual operator norm against the constant vector. Since the former is $B+o_{L^1}(1)$ and the truncated mean is bounded by $\|x_r\|$, the norm lower bound follows. The column proof is identical.

In the same vectors we also have
$$
 n^{-2}\sum_{s,\ r\in A_s}
                  |\|x_r\|^2-\|y_{P_s r}\|^2|=o(1).              \tag{8}
$$
This does not follow by restricting (7) to the diagonal. First replace the Gram entries there by the vector inner products, costing $o(1)$ by the second property and pair multiplicity. Fix a small radius $\epsilon$ and a finite net missing at most $\delta n$ vertices on either axis. At each $s$ group the remaining matched pairs by their two net cells, giving at most $J_0$ groups for a fixed $J_0$. The missed edges cost at most $2\delta n^2$. Groups smaller than $\xi n$ cost at most $J_0\xi n^2$. On other groups compare each matched pair with all pairs in its group. The two inner products differ from the respective squared norms of the first pair by at most $2\epsilon$ each. The mean absolute inner-product error after this comparison is at most $o(1)/\xi$ by (7). Send $n$ to infinity, then $\xi$ to zero and finally $\epsilon,\delta$ to zero. This proves (8). Combining with (7) gives
$$
 n^{-3}\sum_{s,\ r,r'\in A_s}
    \left|\|x_r-x_{r'}\|^2-\|y_{P_s r}-y_{P_s r'}\|^2\right|=o(1). \tag{9}
$$


## 6. Positive overlap in a restricted set of triangles

Choose $e=B/100$. By the first property in §5 there is $C\subset I$ of density bounded below on which the $x_r$ lie in a single ball of radius $e$. Use the net with an exceptional fraction less than half the density lower bound for $I$. The cut of $F$ gives $|A_s\cap C|=|C|/2+o(n)$ for almost all $s\in S$. By (9), for almost all such $s$, all but $o(n^2)$ ordered pairs from $A_s\cap C$ have image vectors at distance at most $3e$.

Now choose a second finite net of radius $e$ for the $y$ vectors. Take the missed fraction below $|S||C|/(100n^2)$ using their fixed lower densities, and also exclude $\|y\|< B/2$ at additional cost $o(n)$ symbols. The total lost edges at all labels is at most $|S||C|/100+o(n^2)$. Thus on a positive fraction of $S$ there is a reference edge in the remaining net with row in $C$ whose image vector is within $3e$ of all but $o(n)$ image vectors from $A_s\cap C$. Indeed the number of possible references is linear after the net deletion on those labels, and the total bad pair count per such label is $o(n^2)$. Keep a subset $S'\subset S$ of density bounded below on which the reference images use the same net cell. Tolerances tending to zero here can all be taken uniform by Markov.

Consequently, up to $o(n^2)$ exceptional incidences, for $s\in S'$ and $r\in C\cap A_s$ the image vector is within $4e$ of a common centre. All but $o(n^2)$ such incidences also have image norm at least $B/2$. For the triangles with $r\in C$ and $b,s\in S'$, each excluded incidence costs at most $n$ choices, since the other label determines the triangle. Thus outside $o(n^3)$ exceptions
$$
     \langle y_c,y_t\rangle\ge B^2/4-(8e)^2/2 > B^2/5 .
$$
Each ordered $c,t$ appears at most $n$ times, so the Gram approximation in §5 gives $K_Z(c,t)>B^2/6$ outside another $o(n^3)$ exceptions. By §1 a positive mass of these triangles has favourable orders. They belong to $\mathcal L$, contradicting (5). This proves (1).

## 7. Consequence for wider singular scales

With the hypotheses of [near-linear lists §1](near-linear-lists.md), condition (1) there implies $B_f(\lfloor n^{1/4}\rfloor)=o(1)$ by truncation. For any dense $I,S$ use the present (1). By [near-linear lists §2](near-linear-lists.md) the supplied triangles have $Q\ge1/2-o(1)$ off negligible mass. By (2) there a positive mass exceeds every fixed multiple of $n/A^{119}$ in multiplicity **with both restrictions**. In particular for the seven- and eight-edge counts, the signed cut condition $O(A^{-119})$ on the input strip suffices together with the tail hypothesis. No additional polynomial cut rate is needed. The label strip case already followed from the earlier supply.

This does not eliminate the scale $m\gg n/A^{119}$ at growing $A$, remove the spectral assumption, or prove a strict density gap.


[DATA] [check_column_overlap.py](check_column_overlap.py) checks 228 paired Gram truncations, 13,708 comparisons on matched pairs, 684 nuclear norm blocks, 1,915 triangles and 4,714 mixed sign identities on 114 boards. It uses numerical tolerances for the real-valued tests. The limiting compactness, deletion and selection statements are hand arguments.

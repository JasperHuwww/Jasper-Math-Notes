# From one vanishing centre count to two at separated spectral scales

[JOINT PROOF, provisional hand proof] We use the high-multiplicity comparison from [outer residuals §3](outer-residuals.md) on the original occurrences without a small-score restriction. The target is the **difference** of the two centre counts. In particular a saturation block from [saturation blocks §6](saturation-blocks.md) gives a half host with vanishing unsigned reversals, to which the more restrictive tests for those hosts apply.

## 1. Signed difference

Use the half setting, $N=o(n^3)$, triangles $(a,s,t),(i,b,t),(i,s,c)$ with all outer pairs missing and $K_\sigma^Y$ as in [centre split §1](../centre-split.md). Write $K_3^Y=K_++K_-$, $R_0=1+N/n^2$ and $B_D(j)=\sum_{d\le\lceil j\rceil}\sigma_d(D/n)^2$. Assume $K_\sigma^Y=o(1)$ for either one sign. Let $L\ge1$ with $B_g(L)=o(1)$. Suppose for some $r$,
$$
     r\sqrt n=O(L),\qquad \liminf (B_f(r)+B_h(r))>0.               \tag{1}
$$
Then for any $j\ge1$ with $jn=O(L^2)$ we have
$$
     \boxed{\quad 64 K_3^Y\le
           \sqrt{1-\max\{B_f(j),B_h(j)\}}+o(1).\quad}             \tag{2}
$$
In particular, under (1), a full approximation on just one adjacent side at rank $j$ forces $K_3^Y=o(1)$. A sufficient special case is
$$
             B_f(k)=1-o(1),\qquad B_g(k\sqrt n)=o(1)              \tag{3}
$$
or its transpose, taking $L=\lceil k\sqrt n\rceil,r=j=k$. In (2) with $64|K_+-K_-|$ on the left one only needs $\Pr(m<L)=o(1)$ on the original triangles, in place of (1) and centre vanishing.

**Proof.** By [two heads (2)–(5)](two-heads.md), (1) excludes a dense small-score list. Indeed $B_g(r\sqrt n)=o(1)$ since any fixed multiple of a rank with vanishing energy also has vanishing energy by monotonicity of the singular values. On $m\le C L$ for fixed $C$, the score has vanishing absolute mean with the original denominator. To see this at fixed $a,b$ test $g(p,c)$ against $1_{A_b}(p)g(a,P_b p)$ as in [rectangle floors (2)](rectangle-floors.md). The sum of squared residual errors over $c$ is bounded by $4n\sigma_{\lceil L\rceil+1}(g/n)^2$, each repeated at most $CL$ times. The head costs $O(B_g(L))$ in squared mean since a column has at most $n^2$ lifts. Hence $m/L\to\infty$ in probability. All uses of $m$ in the rest of the proof concern the full law.

Write $\int$ for the sum over triangles and $p\in A_b$ divided by $n^4$, and use
$$
                I=F(p,s),\quad X_0=g(p,t),\quad
                    W=g(p,c)g(a,P_b p).
$$
By [centre split (3)](../centre-split.md), as in rectangle floors §2,
$$
                      K_+-K_-=-\tfrac12\int I X_0 W+o(1).          \tag{4}
$$
Let $D$ be the first $j$ terms of $f$ in entry scale. At fixed $a,b$ use only the columns $s$ that give a triangle of multiplicity at least $L$. There are at most $n/L$ different $c$ among them. On the rectangle with $p\in A_b$, the matrix $W$ has rank at most $n/L$. Thus $(1+D(p,s))W$ has rank at most $(1+\lceil j\rceil)n/L=O(L)$ by the entrywise product rank bound. Its normalized Frobenius norm is at most two with full denominators. Since $s\mapsto P_s a$ is injective, pairing against $X_0$ costs at most $2\sqrt{B_g(O(L))}=o(1)$ by singular value truncation in the variational norm. More precisely use the ceiling of the preceding rank upper bound. The omitted columns cost $o(1)$ for the original bounded integrand.

For now assume $j$ is a separated rank for $f$. For the factor $f-D$ the squared norm on the retained records is bounded above by
$$
              \int (f(p,s)-D(p,s))^2
                         =(1-B_f(j))/16+o(1).                    \tag{5}
$$
At a separated rank (5) follows directly from [central residuals (3)](central-residuals.md) in absolute pair mean and the total triangle count. The number of triangles at $b,s$ is at most $n$, so the pair error remains negligible. Cauchy with $\int 1=1/16+o(1)$ and the two factors $1/2$ in (4) and $I=(1+f)/2$ gives $64|K_+-K_-|\le\sqrt{1-B_f(j)}+o(1)$ at such ranks.

For arbitrary $j$ choose $a_n\to\infty$ slowly with $B_g(C a_n L)=o(1)$ for each fixed $C$, and take a separated rank $j'\in[j,\lceil a_n j\rceil]$ for $f$ by dyadic subdivision, or full rank if the interval reaches $n$. Run the whole argument with $D$ at $j'$. The paired rank is then $O(a_n L)$, still admissible, and $B_f(j')\ge B_f(j)$. Thus it is enough to use (5) at separated ranks. Transpose the host for $h$. This proves (2).

## 2. A short proof for the full adjacent approximation

For (3) one may avoid the directed-pair result in two heads. Suppose the list with $m\le\sqrt n$ has positive mass. With the notation of (4), first $\int_{\rm list} W=o(1)$ by the score estimate above. Also
$$
                      \int_{\rm list} f(p,s)W=o(1).
$$
At fixed $a,b$ replace $f$ by its rank-$k$ approximation, with vanishing cost by the full norm and bounded loads. Pair $g(p,c)$ against $1_{A_b}(p)D(p,s)g(a,P_b p)$ with the column $c$ repeated at most $\sqrt n$ times. Dropping the leading $L=\lceil k\sqrt n\rceil$ terms of $g$ costs $o(1)$ by Cauchy and the bounded load on $p,c$ over all $a,b,s$. Indeed each $b,s,c$ determines at most one triangle. The repeated residual has normalized operator norm at most $n^{1/4}\sigma_{L+1}(g/n)$. Testing with rank $k$ therefore costs $o(1)$ as well.

The vanishing sign and the first comparison force $W=W_0$ on this list up to negligible probe errors by [centre split §2](../centre-split.md), where
$$
      W_0=\tfrac12(f_s+h_s)+\sigma X_0\tfrac12(f_s-h_s),\qquad
                  f_s=f(p,s),\quad h_s=h(s,P_b p).
$$
But $f_sW_0$ equals one on equal types and $\sigma X_0$ on mixed types. The latter integral tends to zero by cut at fixed $b,s$, and type $11$ has positive mass by [outer residuals (3)](outer-residuals.md) with the full mask. This contradicts the second comparison. On the remaining $m>\sqrt n$ use the high pairing of §1 directly with rank at most $(k+1)\sqrt n$. The residual of $f$ costs $o(1)$ by its full norm. Thus (4) again gives $K_3^Y=o(1)$.

## 3. Necessary defect and multiplicity sizes

Whenever §1 gives $K_3^Y=o(1)$ we necessarily have
$$
                 R_0/L\longrightarrow\infty,\qquad
                 m/L\longrightarrow\infty
                      \quad\text{in original occurrence probability}.       \tag{6}
$$
The second conclusion was proved above under (1). For the first, $R_0=O(L)$ on a subsequence would imply $B_g(R_0)=o(1)$, contrary to [Gram window (2)](gram-window.md) with all labels. In particular (3) and $R_0=O(k\sqrt n)$ suffice for a positive lower limit of **each** centre count by applying this argument on contrary subsequences. No hypothesis that either count vanishes is required in that last sufficient criterion.


[DATA] [Checks](check_single_sign_factors.py) include 720 rank comparisons at actual keys $a,b$ on 114 boards and the signed identities with the actual defects included. The singular computations use numerical tolerance. They check the finite pairing in §2 and do not imply any limiting claim.

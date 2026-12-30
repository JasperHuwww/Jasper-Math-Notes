# Resampled differences lie beyond every dispersed adjacent head

[PROOF, provisional hand proof] This argument complements [predictor dispersion](predictor-dispersion.md). It works directly with spectral projections. A projection need not be bounded entrywise. The pair-marginal estimate below is important for that reason.

## 1. Statement

Use the half regime with $N=o(n^3)$ and $K_3^Y=o(1)$ globally. Use the hole experiment of [five reversals §4](five-reversals.md). Namely choose a uniform hole $a,b$ with at least $n/8$ occurrences and independently choose two of its triangles with outer symbols $c,c'$. Write $g_c$ for the column of $g=2G-1$. All matrix and vector norms below use probability measure. Let $\Pi_k$ be projection onto the leading $k$ left singular vectors of $g$.

If $B_f(r)=o(1)$ for $1\le r\le n$, then for each fixed $C>0$
$$
            \mathbb E\|\Pi_{\lceil Cr\rceil}(g_c-g_{c'})\|_2^2
                         =o(1).                                  \tag{1}
$$
In particular [five reversals (5)](five-reversals.md) implies
$$
          \inf_{C>0}\ \liminf_n(1-B_g(Cr))>0 .                   \tag{2}
$$
The dual statement for $B_h(r)=o(1)$ uses resampled rows and right singular vectors. Thus $B_g(Cr)\to1$ and $\min(B_f(r),B_h(r))\to0$ already imply $\liminf K_3^Y>0$ without a configuration rate or a multiplicity condition. The endpoint $1$ can be required along a slowly growing multiple of $r$ if the adjacent head still vanishes at that multiple.

Choose a single ordered singular basis, allowing any basis in a tied block. To prove (1) take a slowly growing $L$ with $B_f(Lr)=o(1)$, using monotonicity of the singular values. Between $\lceil Cr\rceil$ and $Lr$ choose a dyadic $k$ with $k\lambda_{k+1}(g)^2=o(1)$ by [adaptive triangles (6)](adaptive-triangles.md), where $\lambda_j(g)=\sigma_j(g/n)$. Proving (1) at $k$ suffices by contraction. Write $D=\Pi_k g$, $B=B_g(k)$. We will use the uniform estimate
$$
          |\langle f,J\rangle|
           \le\sqrt{B_f(k)}\big(\|J\|_2+k^{-1/2}\|J\|_*\big)       \tag{3}
$$
with normalized Frobenius and nuclear norms. Indeed the residual operator norm after the first $k$ terms of $f$ is at most $\sqrt{B_f(k)/k}$.

## 2. Transfer on active rows

Use the full triangle list of [adaptive triangles §1](adaptive-triangles.md), normalized by $n^3$, with $p$ independently uniform. Write $\int_\tau$ for summation in that normalization, $z=P_b p$ on $A_b$, and $F_s=F(p,s)$. The first active test of [reverse words (6)](reverse-words.md) gives
$$
         \int_{\tau,p}1_{A_b}F_sD(p,c)
                       (g(p,c)-g(a,z))=o(1).                     \tag{4}
$$
Indeed $D$ has column norms at most one, so Cauchy applies to the exceptional positions. We can replace $F_s$ by $1/2$ in both terms.

* For the first term fix $b,c$. The available $s$ are distinct. Apply the cut of $f$ to their set against $1_{A_b}D(\cdot,c)g(\cdot,c)$, whose norm is at most one. A bounded cut-small kernel has probability operator norm $o(1)$.
* For the second fix $a,b$. Use as test on $(p,s)$ the columns $1_{A_b}(p)g(a,z)D(p,c_s)$, taking zero on unused $s$. These have norm at most one regardless of repeated $c_s$, and the matrix has rank at most $k$. Apply (3).

Next replace $g(p,c)$ and $g(a,z)$ by $D(p,c)$ and $D(a,z)$ in the two separate terms after removing $F_s$. For fixed $b,s$, the triangles have $a$ and $c$ each injective, since either one recovers the central edge. Also $p\mapsto z$ is injective. The matrix of weights $D(p,c)$ has rank at most $k$ and normalized Frobenius norm at most one after restricting and padding. Hence each pairing with a residual costs at most $\sqrt{k}\lambda_{k+1}(g)=o(1)$. Thus
$$
         \int_{\tau,p}1_{A_b}D(p,c)(D(p,c)-D(a,z))=o(1).
$$
The integrated squares of the two terms on $A_b$ are equal up to $o(1)$. In fact each is $B/2$ times the triangle mass up to $o(1)$ by [adaptive triangles (5)](adaptive-triangles.md) and the bounded densities of $(b,c)$ and $(a,b)$. This proves
$$
            \int_{\tau,p}1_{A_b}(D(p,c)-D(a,z))^2=o(1).          \tag{5}
$$
The same argument through (5) holds on any triangle list with negligible first active error. Only the subsequent use of five reversals needs the global condition.

## 3. Removing the active-row indicator

Each single draw in the hole experiment is dominated by a constant times full-denominator triangle counting. Thus (5) gives
$$
        \mathbb E_{b,c,c',p}F(p,b)(D(p,c)-D(p,c'))^2=o(1).       \tag{6}
$$
Both $(b,c)$ and $(b,c')$ have masses at most $A/n^2$ per atom with $A$ an absolute constant. No analogous assumption is made on $(c,c')$. Define the matrix on rows and labels
$$
        J(p,b)=n\Pr(b)\,\mathbb E[(D(p,c)-D(p,c'))^2\mid b],
$$
zeroing null labels. Then $0\le J\le4A$ by the two marginal bounds and the full squared row norm at most one. More importantly
$$
                          \|J\|_*\le4A\sqrt k.                     \tag{7}
$$
Write $D(p,c)=U_p^\top\Lambda V_c$ with $\Lambda$ the diagonal of the first $k$ normalized singular values and $\mathbb E_p U_p U_p^\top=\mathbb E_c V_c V_c^\top=I_k$. The vectors $\Lambda U_p$ have norm at most one. Put
$$
   W_b=n\Pr(b)\,\mathbb E[(V_c-V_{c'})(V_c-V_{c'})^\top\mid b].
$$
In positive semidefinite order $0\preceq W_b\preceq4A I_k$, by testing a scalar linear form and applying both marginal bounds. Now $J(p,b)$ is the matrix inner product of $(\Lambda U_p)U_p^\top$ and $W_b\Lambda$. The former has mean squared Frobenius norm at most $k$, and the latter has Frobenius norm at most $4A\|\Lambda\|_{\rm F}\le4A$ for each $b$. Factoring the normalized kernel proves (7). This saves a factor $\sqrt k$ over a bare product-rank bound.

Thus (3) and (6) give $\mathbb E J=o(1)$, proving (1). Finally $\mathbb E\|g_c-g_{c'}\|_2^2$ has positive liminf by five reversals. The component orthogonal to the projected subspace has mean square at most $4A(1-B_g(Cr))$ by the same two marginals. The lower bound obtained this way is independent of the fixed $C$, proving (2).

## 4. A second lower scale on the multiplicities

Assume in addition that $r\to\infty$ and $R=1+N/n^2=r^{o(1)}$. If $K_3^Y=o(1)$ and (1) holds by the adjacent head hypothesis, then on **every** triangle list
$$
                      m/r\to\infty
             \quad\text{in occurrence measure}.                    \tag{8}
$$
Indeed [predictor dispersion (6)](predictor-dispersion.md) gives $Q\to1$. Were $m\le C r$ on positive mass, (2) permits choosing a slowly growing $L$ with $B_g(LCr)$ still bounded below one by a fixed amount. Apply [adaptive triangles (1)](adaptive-triangles.md) with $A=L$ for a contradiction. This also applies if the smaller adjacent head is on $h$, by transposition.

In particular under $\min(B_f(r),B_h(r))=o(1)$ and $R=r^{o(1)}$, the condition $M=O(r)$ on one positive-mass list suffices for $\liminf K_3^Y>0$. This complements the $RM=o(n)$ criterion and has a non-strict comparison at scale $r$. The proofs still allow large $m$ and substantial spectral tails when these numerical conditions fail.

[DATA] [Checks](code/check_codex_projected_resampling.py) on Walsh projections with unequal character multiplicities verified 240 weighted column laws, 3,600 projected entries and 1,920 tests of the quadratic form bound. The arithmetic for the separate [triangle ledger](ramsey/triangle-ledger.md) is also checked in that script.

**Further consequence.** [Two paths (1)](anticommuting-paths.md) gives $B_g(r)=o(1)$ and removes the growth hypothesis on $R$ in (8) by a signed permutation extension of (5).

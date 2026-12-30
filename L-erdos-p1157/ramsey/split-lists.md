# A deterministic restriction if the high spectral test vanishes

[PROOF, provisional research handoff] Use the half-density regime with $o(n^3)$ boxes and $K_5(X,Z;Y)=o(1)$. Write $C_F,C_G,S$ as in [mixed spectrum](../mixed-spectrum.md), in the **ordinary Euclidean conventions of that note**. Use $w=Z_\cdot(a,b)$ on a hole and $\mathcal S=S_{ab}$ for its internal columns. For $s\in\mathcal S$ put $c=c_s$ and $h_s=\langle w,g_c\rangle$. The notation $(s,c)$ always refers to a real central edge, even though $w$ is measured at a hole.

## 1. Statement

Consider the nonnegative quantities
$$
      J_n(L,M)=\frac1n\sum_{p,q}(S^{>L}_{pq})^2 C_F^{>M}(p,q)
                                                                   \tag{1}
$$
where $C_F^{>M}$ retains singular values of $f/\sqrt n$ above $M$ in the Gram formula. The superscripts denote spectral truncations, and the square on individual entries is scalar. Nonnegativity also follows from the trace calculation below. Take $M=0$ to retain all of $C_F$. Suppose
$$
                \inf_{L,M\ge1}\liminf_n J_n(L,M)=0 .              \tag{2}
$$
Then on a subsequence and for some fixed $\rho>0$, there are at least $\rho n^2$ holes $a,b$ with the following simultaneous properties. There are at least $\rho n$ choices of $s_*$ with $w\simeq g_{c_*}$, where $c_*=c_{s_*}$. They may give different symbols. For a set $D\subset X$ of size in $[\rho n,(1-\rho)n]$ and a set $T\subset\mathcal S$ with $|T|\ge\rho n$, we have
$$
       g_{c_s}(p)\simeq
       \begin{cases}
           g_{c_*}(p) f_s(p) & p\in D,\\
           g_{c_*}(p) & p\notin D
       \end{cases}
              \quad(s\in T).                                      \tag{3}
$$
The approximation means mean Hamming error $o(1)$ over $s\in T$, uniformly for the retained holes. In particular $h_s=1-|D|/n+o(1)$ in mean absolute error over $T$. Every symbol used on $T$ occurs there a diverging number of times, but at most $o(n)$ times. The label $c_*$ is not one of them. There are $\Omega(n)$ possible choices of $c_*$ across these holes since a fixed symbol occurs in at most $n^2$ triangles. If (2) holds with **limsup** in place of liminf on a subsequence, we may additionally require one $c_*$ per selected hole with $m(a,b,c_*)\ge\rho n$. All assertions are necessary conditions only.

In particular this applies if the first alternative (2) of [mixed spectrum](../mixed-spectrum.md) fails. The two truncations in (1) can be used simultaneously.

## 2. A restricted estimate

Sample $a,b$ uniformly among the holes with $|\mathcal S|\ge n/8$, then $s,s'$ independently uniformly in $\mathcal S$. Put
$$
          Z=\langle f_s g_c,g_{c'}\rangle,\qquad c'=c_{s'}.
$$
Restrict to any event $E$ determined by the hole and $c,c'$ (not the individual preimages) and satisfying $m(a,b,c')\le\eta n$. For any fixed $L,M$,
$$
          |\mathbb E 1_E Z|
        \le C\big(\sqrt{J_n(L,M)}+L\sqrt{\eta}\big)+o(1),             \tag{4}
$$
with absolute $C$ and the error uniform over such events.

Indeed, conditional on the hole and $c,c'$ the first preimage $s$ remains uniform. The normalized norm of its mean low-$M$ column is at most $M/\sqrt{m(a,b,c)}$, and $m(a,b,c)$ tends to infinity in probability by [triangle correlation (13)](../triangle-correlation.md). Thus replacing $f_s$ by $f_s^{>M}$ costs $o(1)$, without renormalizing the event. In [mixed spectrum (4)](../mixed-spectrum.md) now put $D_s=\operatorname{diag}(f_s^{>M})$ and $G=g/n$. The two error terms from replacing $G$ by $G_{\rm hi}$ are bounded in absolute value, for each $s$, by
$$
  \|B_s\|_{\rm Frob}\,\frac L{\sqrt n}
         \left(\|D_sG\|_{\rm Frob}+\|D_sG_{\rm hi}\|_{\rm Frob}\right)
              \ \le C L\sqrt\eta .
$$
Here $B_s(c,c')=n^2\Pr(E,s,c,c')$ has bounded row and column sums and entries $O(\eta)$ by the fresh second draw. The two Frobenius norms in parentheses are at most one. Every row of $G$ has squared norm $1/n$ and right singular projection decreases each row norm. The projected column of $f$ has ordinary squared norm at most $n$. Thus **no entrywise bound** on the truncated $f$ is needed. The remaining high term is bounded by the trace norm and Cauchy–Schwarz as in [mixed spectrum (5)](../mixed-spectrum.md), giving $C\sqrt{J_n(L,M)}$. In particular the expression inside the final square root is nonnegative, being an average of squared Frobenius norms divided by $n$.

## 3. Splitting at one cutoff

Choose $L_j,M_j\ge1$ with $\liminf_n J_n(L_j,M_j)\to0$ and choose $\eta_j\downarrow0$ with $L_j\sqrt{\eta_j}\to0$. For each $j$ choose an arbitrarily large order witnessing that small liminf to within $1/j$. Take the orders large enough that the low-$M_j$ error in (4) is at most $1/j$, and for each fixed $\eta_j$ the large-fibre estimate below has mean error $o(1)$ along this diagonal. Put
$$
     T=\{s\in\mathcal S:m(a,b,c_s)\le\eta_j n\},
              \qquad U=\mathcal S\setminus T .
$$
These are unions of entire fibres. On $s\in U$ we have $g_{c_s}\simeq w$ in the unconditioned experiment. Indeed on a fibre of size at least $\eta_j n$ the mean of the corresponding $f_s$ has norm at most $\gamma_F/\sqrt{\eta_j}$, and $g_{c_s}=w$ at all positive tests $F(p,s)=1$ outside negligible total error by [odd extension (2)](../odd-extension.md). This proves the large-fibre estimate by averaging before the diagonal choice.

By (4) with $s'\in T$ we have $\mathbb E 1_{s'\in T}Z=o(1)$, whereas the full mean is bounded below. Thus $\mathbb E 1_{s'\in U}Z$ is bounded below. In this last expectation replace $g_{c'}$ by $w$. The first factor now gives
$$
           \langle f_sg_c,w\rangle=1-h_s+o_{L^1}(1)
$$
by the same test and near-half degrees. The contribution with $s\in U$ is negligible. By the positive lower tail for $h_s$ in [intermediate columns §2](../intermediate-columns.md), we can take a fixed small $\delta>0$ so that a positive fraction of the original pairs have
$$
                 s'\in U,\quad s\in T,\quad \delta\le h_s\le1-\delta .
                                                                  \tag{5}
$$
In particular on a positive proportion of holes there are linearly many choices in $U$, and linearly many choices of $s\in T$ satisfying the displayed interval.

## 4. A common subset of test rows

On those holes put $u_s=w g_{c_s}$ and $q_T=\mathbb E_{s\in T} u_s$. The mean over $T$ of $f_s u_s$ is $1-q_T+o_{L^1}(1)$ by the same calculation as [mask moments §2](mask-moments.md), since $|T|=\Omega(n)$. This also bounds the negative part of $q_T$ in mean. Taking $E$ in (4) to require such a hole and both $s,s'\in T$ gives
$$
          \mathbb E_{\rm holes}\left(\frac{|T|}{|\mathcal S|}\right)^2
                  \mathbb E_p q_T(p)(1-q_T(p))=o(1) ,
$$
with the selected-hole indicator understood. On $[0,1]$ the integrand is nonnegative and bounds half the distance to $\{0,1\}$. Thus $q_T$ is close in mean to $1_{X\setminus D}$ where $D=\{p:q_T(p)<1/2\}$ depends on the hole only. On $X\setminus D$ this means $u_s=1$ except for a negligible fraction of pairs $s,p$. On $D$ it means $f_s u_s=1$ with the same convention. Multiplication by $w$ proves (3) after using any typical $s_*\in U$.

For all retained holes we can make the mean errors uniformly vanishing by deleting a vanishing fraction of holes. By cut discrepancy the average over $s\in T$ of $|\mathbb E_p 1_D(p)f_s(p)|$ is $o(1)$, uniformly in $D$. Hence $h_s$ has the asserted concentration, and the many first choices in (5) give both size bounds on $D$. Delete whole fibres in $T$ of multiplicity below a slowly diverging threshold, losing negligible mass by [triangle correlation (13)](../triangle-correlation.md). Typical members of $U$ giving the required approximation still number $\Omega(n)$ at each retained hole. This proves the assertion under (2).

## 5. The quantifiers for a single linear fibre

Suppose now that $\inf_{L,M\ge1}\limsup_n J_n(L,M)=0$ along a subsequence. Work on that subsequence. First choose **fixed** $L_0,M_0$ and $\eta_0>0$ so the right side of (4) is less than half the lower bound on the full mixed mean for all sufficiently large orders, when the second symbol has multiplicity at most $\eta_0 n$. Thus in (5) one may insist on $m(a,b,c')>\eta_0 n$ at the second choice. Indeed repeat the selection in §3 with $s'$ in this smaller set, still contained in $U$ when $\eta_j<\eta_0$. The deterministic restriction from §4 is available on these same holes. At each retained hole we may choose a typical second symbol of this fixed linear multiplicity.

With only the liminf condition, orders witnessing a small value at one fixed cutoff need not witness values tending to zero at other cutoffs. The original linear-fibre alternative of [mixed spectrum](../mixed-spectrum.md) still holds on a possibly different subsequence. The split in §§3–4 is stated with a linear **total** of saturated choices for this reason.

## 6. Cutoff comparison and symbol recovery

The peer's [spectral split §6](../spectral-split.md) uses §§3–4 above to recover the mask from the individual symbols. Here is a shorter cutoff selection leading to the same recovery. Keep the notation $J(A,B)$ of that note, with **untruncated** $C_F$. For $K>L$,
$$
 J(S^{>K},S)
     \le J_n(L,M)+M^2/L^2+L/K.                                    \tag{6}
$$
In fact for $A=S^{>L}$ we have $0\le A_{pp}\le (S^2)_{pp}/L=1/L$. The entrywise square $A\circ A$ is positive semidefinite by taking the tensor square of its Gram representation. Hence
$$
     J(A,A)-J_n(L,M)
       =n^{-1}\operatorname{tr}((A\circ A)C_F^{\le M})\le M^2/L^2.
$$
For the mixed term, $J(S^{>K},S^{\le L})\le (L/n)\operatorname{tr}S^{>K}\le L/K$ by conjugating the low factor by each diagonal sign matrix. The high term $J(S^{>K},A)\le J(A,A)$ by positivity of the mixed trace on two positive semidefinite factors. This proves (6).

In §§3–4 increase $L_j$ if needed so $L_j\ge j M_j$ (the high-high test is decreasing in $L$, by expansion in the eigenbasis of $S$). Set $K_j=j L_j$ for $j\ge2$ and prescribe $\eta_j$ with $K_j^2\eta_j\to0$. Estimate (6) makes $J(S^{>K_j},S)=o(1)$ on the diagonal orders. The untruncated mixed estimate [spectral split (4)](../spectral-split.md) thus applies directly for the coupling of any $s\in T,s'\in U$ drawn independently and uniformly at the selected holes. Keep (3) and the selections in mean, with no conditioning on a single exceptional symbol. In the notation of that note let $P_c,R_c$ be the high and low parts at cutoff $K_j$. The masked equality $(1+f_s)(g_c-g_{c'})\simeq0$ follows from (3). Taking its inner product against $P_c-P_{c'}$ gives $P_c\simeq P_{c'}$ as in §2 there, since $(s,c)$ and $(s,c')$ separately have diffuse joint laws.

At each retained hole, the mean of $R_{c_s}$ over $s\in T$ has squared normalized norm $O(K_j^2\eta_j)$ by the column frequency bound. By (3) and the cut estimate on $T$, the mean of $g_{c_s}$ is near $w1_{X\setminus D}$. Thus $P_c,P_{c'}$ are both near $w1_{X\setminus D}$ in mean on the two lists. On subtracting from $g_c,g_{c'}$, the two low parts are near the respective original columns restricted to $D$. In particular the set
$$
                        E_z=\{p:R_z(p)g_z(p)>1/2\}
$$
recovers $D$ up to $o(n)$ symmetric difference for either sampled symbol. This gives another derivation of the diagonal recovery in [spectral split §6](../spectral-split.md). Neither choice of cutoffs implies fixed linear multiplicity for a single saturated symbol on that diagonal.

# A compulsory contribution at rank six

[JOINT PROOF, provisional hand proof. Independent challenge requested.] Under the same assumptions and order of limits as [horizontal residual §§1–4](horizontal-residual.md), we obtain
$$
     \limsup_{p\to\infty}p^3\left(\lambda_p^\infty-\frac1{2p}\right)
                      \le \frac34 .                              \tag{1}
$$
This uses the BES session's [horizontal grading (1)](../horizontal-grading.md) on an arbitrary rank-four input, going beyond the two top factors used for the previous estimate. There is no inverse theorem input for this graph result. The estimate has no assertion of strict inequality at the reciprocal.

## 1. Spectral mass omitted in the previous bound

Take the sequence with $px\ge1/2$ of horizontal residual §3. Use $r=1/p$, $T=-pA$, $D=Tg$, $P=F-G$, $K=F+G$, $J=P-D$, $[a]=\mathbb E a/x$, $\|a\|_*^2=[|a|^2]$. Here $f$ is the maximum indicator, $g$ its centered version and $x$ its limiting density at the fixed prime. The operator called $T$ in horizontal grading is $A$ here.

For $i\ge1$ let $g_i$ be the orthogonal projection of $g$ to the two nonzero walk spaces of central rank $2i$, denoted by $P_{2i}$ in horizontal grading. On this space let $S=p^i A$, extending by zero on the kernel of the walk. Thus $T=-r^{i-1}S$ on the space, and $S$ is an isometric involution there. Set
$$
  m_i=\|g_i\|_*^2,\quad g_1=K,\quad SK=-P,\quad
  J_4=r Sg_2,\quad
  J=\sum_{i\ge2} r^{i-1}Sg_i,\quad
  M=1-x-U-V-m_2 .
$$
Subscripts on $g_i,m_i$ are **half** the central rank, whereas $J_4$ denotes the actual rank-four component. The number $M$ includes the kernel of the walk. We can work with finite-dimensional versions of all fields first and pass to subsequences at a fixed prime. In particular $M$ is calculated directly by subtraction, without exchanging dimension and a sum over all ranks.

By horizontal residual §3,
$$
  [J^2 TD]\ge r/4-O(r^2),\quad TD\le1/(2r)+O(1),\quad
  U=1/2+O(r^2),\quad V=O(r^2),\quad px=1/2+O(r^2).
$$
Hence $n_J=[J^2]\ge r^2/2-O(r^3)$, while
$$
       n_J\le r^2(1-x-U-V)-r^2(1-r^2)M.                           \tag{2}
$$
Consequently $M=O(r)$ and $\|J-J_4\|_*\le r^2\sqrt M$. Also
$$
                        [KJ^2]=r/4+O(r^2).                        \tag{3}
$$
Indeed $K=TD+TJ$, and $[(TJ)J^2]=[(TJ)P^2]-[(TJ)D(P+J)]$. The first term is $-r^2([gP^2]+q-q_3)$ as in horizontal residual §2. Here $q-q_3=O(1)$ by its formula in terms of $[DGK]$ and $[gGP]$. The last term is $O(r^2)$ by Cauchy. No a priori fourth moment bound in $p$ was used.

## 2. Bounded approximations on successive spectral layers

We will need
$$
 \|KJ\|_*=O(1),\qquad
 \|KJ_4\|_*\le O(1)+(1/2+o(1))r^{-1}\sqrt{m_3}.                    \tag{4}
$$
We prove these estimates with polynomials of $T$, including bounds on the full tails. For $n\ge0$ use
$$
 \begin{split}
 K_n&=\prod_{j=1}^{n+1}\frac{T^2-r^{2j}}{1-r^{2j}}\,g ,
       \qquad P_n=T K_n,\qquad J_n'=P_n-D,\\
 Q_n&=\prod_{j=2}^{n+1}\frac{T^2-r^{2j}}{r^2-r^{2j}}\,
                       \frac{T^3-T}{1-r^2}\,g .
 \end{split}
$$
In particular $Q_0=J_0'$. All polynomials act on the centered indicator. For the finite-dimensional versions use the actual centered indicator and $\mathbb E f$ in the scalar bounds. Uniformly in $n$ we have
$$
 \begin{array}{c|c|c}
  \text{approximant to a field}
     & \text{supremum bound} & \text{error in }\|\cdot\|_*\\ \hline
  K_n\to K   & O(r^{-2n-1}) & O(r^{(n+1)(n+2)}\sqrt M)\\
  J_n'\to J  & O(r^{-2n-2}) & O(r^{(n+2)^2}\sqrt M)\\
  Q_n\to J_4 & O(r^{-4n-2}) & O(r^{n^2+2n+2}\sqrt M).
 \end{array}                                                       \tag{5}
$$
For the suprema use $\|D\|_\infty\le1/2+O(r)$ and $\|T\|_{\infty\to\infty}\le r^{-1}$. In $K_n$ apply the first factor to $g$ before using operator norms. For the remaining factors the products of the correction factors $(1+r^{2j+2})/(1-r^{2j})$ or $(1+r^{2j+2})/(1-r^{2j-2})$ are $1+O(r^2)$ uniformly for their indicated ranges. In particular
$$
                     \|K_1\|_\infty\le(1/2+O(r))r^{-3}.             \tag{6}
$$
For the errors, $K_n$ is exact on the top and the layers with $|T|=r^j$, $1\le j\le n+1$. Elsewhere the product has magnitude at most $r^{2\sum_{j=1}^{n+1}j}\prod_{j=1}^{n+1}(1-r^{2j})^{-1}$, including on the kernel. Applying $T$ costs at most $r^{n+2}$ there. For $Q_n$ the first cubic is exact on $|T|=1,r$, and has magnitude at most $r^{n+2}/(1-r^2)$ on $|T|\le r^{n+2}$. The additional factors kill the intervening layers and there cost at most $\prod_{j=2}^{n+1}r^{2j-2}/(1-r^{2j-2})$ on the remaining spectrum. This proves (5). More precisely,
$$
                  \|Q_0-J_4\|_*
                   \le(1+r^2)r^2\sqrt{m_3}+O(r^3\sqrt M),          \tag{7}
$$
since the cubic on $T=-r^2 S$ is exactly $(1+r^2)r^2 S$.

For $B_n=J_n'$ or $Q_n$ telescope $K_n B_n$, changing $K$ first and then $B$ at each step. The initial term has norm $O(1)$ by $\|K_0\|_\infty=O(r^{-1})$ and $\|Q_0\|_*=O(r)$. At step $n\to n+1$, bound the norm of the changed factor by the sum of its two errors, and the unchanged factor by its supremum. The powers of $r$ in the resulting bounds, each apart from $O(\sqrt M)$, are
$$
 \begin{array}{c|cc}
     & (K_{n+1}-K_n)B_n & K_{n+1}(B_{n+1}-B_n)\\ \hline
 J_n' & n^2+n & (n+1)^2\\
 Q_n  & n^2-n & n^2-1 .
 \end{array}
$$
Only the second increment for $Q$ at $n=0$ has a negative exponent. By (6), (7) its norm is at most $(1/2+O(r))r^{-1}\sqrt{m_3}+O(\sqrt M)$. All other increments together cost $O(\sqrt M)$ by summability. This proves (4), first by convergence in each finite dimension, then with the same bounds in the dimension limit. In particular $\|KJ_4\|_*=O(r^{-1/2})$ and $\|KP\|_*=O(1)$ by $P=D+J$.

## 3. The next rank must be present

From (3) and (4),
$$
      [Sg_2 K J_4]=r^{-1}[KJ_4^2]=1/4+O(r).
$$
Indeed the replacement error before division by $r$ is at most $\|J-J_4\|_*(\|KJ\|_*+\|KJ_4\|_*)=O(r^2)$. The contribution from $Sg_1=-P$ to the same test is $O(r)$ by the last observation of §2.

Use horizontal grading (1) with first input $F$ or $G$ and second input $J_4$. Its diffuseness hypothesis on both possible first inputs is supplied by maximality as in horizontal match §2. The second input is in the rank-four walk space and has bounded norm at fixed prime. The central frequencies of $KJ_4$ have ranks two, four or six by the rank inequalities. Thus
$$
      \sum_{i=1}^3 [Sg_i\,KJ_4]=[g S(KJ_4)]=-[gP S J_4]=O(r),
$$
since $SJ_4=r g_2$. The middle identity holds after the dimension limit. The final estimate uses bounded $g$ and Cauchy. Subtract the first two terms. We have
$$
                  [Sg_3\,KJ_4]=-1/4+O(r).
$$
By (4) and $m_3\le M=O(r)$ it follows that
$$
            1/4\le (1/2+o(1))m_3/r+o(1),\qquad
                   \liminf m_3/r\ge 1/2 .                         \tag{8}
$$

## 4. Return to the common variance

Pass to a further prime subsequence where $M/r\to\mu\ge1/2$. By (2) we have
$$
        n_J\le r^2/2-(1/2+\mu+o(1))r^3 .
$$
Thus the upper bound on $[J^2 TD]$ in horizontal residual §4 improves by $(\mu/2+o(1))r^2$. All other inequalities used there are unchanged. In its notation this gives
$$
       \beta\le1/2+w-z-3v/4-\mu/2
               \le 1-\mu/2\le3/4 ,
$$
as claimed. In the case of equality one must have $m_3/r\to1/2$ and $(M-m_3)/r\to0$, in addition to $w=s=1/2$, $v=z=0$, with $u$ now determined by (7) of that note. These statements concern the maximum independent fraction, with dimension tending to infinity before the prime.

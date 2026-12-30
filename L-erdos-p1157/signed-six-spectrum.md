# Negative eigenvalues and length six over the integers

[PROOF, provisional hand proof, 2026-12-29] The two crossed positions in this note differ from the endpoints in [binary six §4](binary-six.md). This gives a sufficient criterion for a signed relation of length six in any prescribed part. It uses only one subcubic box direction and a spectral test. It does not show that the test always holds. See [odd spectrum](odd-spectrum.md) for a one-threshold variant at longer lengths.

## 1. Three tests

Take a partial Latin table $E$ on $X,Y,Z$ of order $n$ and density at least $\delta>0$. Use $Y$ as the prescribed boundary part. At $b\in Y$ write $P_b:A_b\to B_b$ for the matching from $X$ to $Z$ and $T_b$ for its inverse. The matrix $M_b$ acts by $(M_b v)(r)=1_{A_b}(r)v(P_b r)$. Let $G$ be the zero-one shadow of $E$ on $X,Z$. Use uniform probability norms and set $\sigma_i(G)=s_i(G/n)$, where $s_i$ are ordinary decreasing singular values. Use zero extension beyond the dimensions. Define on $X\times Y$ the symmetric operator with entries
$$
      \Gamma_1((a,b),(r,s))=\frac1n 1_{\{P_b r=P_s a\}} ,
$$
requiring both cells. Define $\Gamma_2$ by exchanging $X$ and $Z$, with $P$ replaced by $T$. Finally let
$$
                L=\mathbb E_b M_b\otimes M_b
$$
from $Z^2$ to $X^2$. All three are contractions. For the two $\Gamma$ take the decreasing lists of magnitudes of their **negative** eigenvalues only. For $L$ take its singular values. Denote any of these three lists by $d=(d_i)$.

Count records with four arms
$$
   (r,b,t),\quad (a,s,t),\quad (p,s,w),\quad (p,b,z)                \tag{1}
$$
and crossed cells $(r,k,w),(a,l,z)$ with $k\ne l$. Write $J$ for this ordered count divided by $n^4$. Require distinct rows $r,a,p$, distinct symbols $t,w,z$ and all four labels $b,s,k,l$ distinct. With $r(e)$ the incidence vector of a cell the identity is
$$
  r(r,k,w)-r(r,b,t)+r(a,s,t)-r(a,l,z)
                        +r(p,b,z)-r(p,s,w)=\mathbf e_k-\mathbf e_l .
$$
For each fixed $j\ge0$, if $\min(C_X,C_Y,C_Z)=o(n^3)$ then
$$
 \boxed{\quad \liminf_n\left[J+\min_d\sum_{i\ge1}d_i
                                  \sigma_{j+i}(G)^2\right]>0 .\quad}     \tag{2}
$$
The bound can depend on $\delta,j$. On any sequence along which each fixed $\sigma_i(G)$ converges, one positive bound works for the displayed lower limits at **all fixed** $j$. The latter bound may depend on the limiting profile. There is no assertion of a simultaneous bound for arbitrary moving $j$.

For example, bounded numbers of negative eigenvalues below each fixed negative threshold on just one of these two operators suffice to give $J=\Omega(1)$. This does not require bounded fourth trace or a bounded number of large *positive* eigenvalues. More generally on any contrary sequence $J\to0$, after taking a subsequence of convergence of each fixed singular value, there are $c,\tau>0$ such that, writing
$$
           R=\min_d\#\{i:d_i\ge\tau\},
$$
we have $R\to\infty$ and
$$
        \liminf_n\sum_{j<i\le R}\sigma_i(G)^2\ge c
                           \qquad\text{for every fixed }j .        \tag{3}
$$
Indeed use (2), charge the tail below $\tau$ by $\tau$, and note that $j$ terms at indices past $R$ cost at most $j/(R+1)$ once divergence is known. A bounded $R$ on a subsequence would cost at most $R/(j+1)$ above the threshold, impossible for large fixed $j$. A positive lower bound on $J$ supplies $\Omega(n^4)$ different six-sets and $\Omega(n^2)$ cell-disjoint relations. Each support has boundedly many orders. For the cell load one can fix any arm in (1), leaving at most two free indices, or fix $(r,k,w)$, choose $b,s$ and recover $t,p,a,z$, and likewise at the other crossing.

## 2. Finite comparison

For real $U,V$ on $X\times Z$, let
$$
        \mathcal K(U,V)= n^{-4}\sum_{p,t,b,s}
                        U(a,z)V(r,w)                              \tag{4}
$$
over the defined arms (1). The form is symmetric by exchanging $b,s$. Write $\mathcal K(U)=\mathcal K(U,U)$. For fixed $b,s$, each crossing is separately an injective reindexing of $(t,p)$, by partial permutations on each axis. Thus
$$
 |\mathcal K(U,V)|\le \|U\|_2\|V\|_2,\qquad
 |\mathcal K(U,V)|\le \sigma_1(U)\sum_i \sigma_i(V).              \tag{5}
$$
The second bound uses operator and nuclear norms on the common restricted rectangle. We claim the finite inequality
$$
               -\mathcal K(U)\le\min_d\sum_{i\ge1}d_i\sigma_i(U)^2 . \tag{6}
$$

For the first test let $B_p(a,b)=1_{A_b}(p)U(a,P_b p)$. Then
$$
             \mathcal K(U)=\mathbb E_p\langle B_p,\Gamma_1 B_p\rangle .
$$
For any orthogonal projection $Q$ of rank $m$ on the space of $B_p$,
$$
          \mathbb E_p\|QB_p\|^2\le\sum_{i\le m}\sigma_i(U)^2 .      \tag{7}
$$
Indeed the matrix with columns $B_p$ at the probability normalization splits as the stack of $U M_b^\top$ over $b$. With ordinary matrices the sum of its first $m$ squared normalized singular values is the sum of the top $m$ eigenvalues of
$$
                 \mathbb E_b M_b(U^\top U/n^2)M_b^\top .
$$
The top-$m$ sum is the maximum trace pairing against a rank-$m$ projection, hence convex. Each partial permutation contracts the sum. This proves (7). Keep only the negative eigenvectors in the lower bound on $\mathcal K$, then sum (7) by parts on their successive initial segments. Exchanging $X,Z$ proves the second test, as it exchanges the two slots in (4) up to renaming.

For the third test, at each fixed $s$ put $B_s'=M_s^\top U$ on $Z^2$ and $C_s'=U M_s^\top$ on $X^2$. Direct expansion gives
$$
               \mathcal K(U)=\mathbb E_s\langle C_s',L B_s'\rangle .
$$
Both families satisfy (7), with $s$ the sample. For $B_s'(t,z)=1_{B_s}(t)U(T_s t,z)$, group the stack by $t$. At fixed $t$ the map $s\mapsto T_s t$ is a partial injection, so the blocks are copies of $U^\top$ with partial permutations on the right. For $C_s'(r,p)$ use $s\mapsto P_s p$ at fixed $p$. In singular bases of $L$, bound each product of coefficients by half the sum of their squares in absolute value. Apply (7) by parts on both sides. This last test even bounds $|\mathcal K(U)|$.

## 3. Positivity on the bounded singular directions

This step has no box or spectral hypothesis. Pass to a sequence with each $\sigma_i(G)^2\to a_i$, so $\sum a_i\le1$. Let $H_k$ be the first $k$ terms of $G$ in nested singular bases and $R_k=G-H_k$. Then
$$
             \liminf_{k\to\infty}\liminf_n
                        \mathcal K(H_k)>0 .                       \tag{8}
$$
This order of limits matters. In particular it does not follow from a bound on the norm of the tail alone.

Here are details. Write $b_k=(\sum_{i>k}a_i)^{1/2}$. The normalized row norms of $H_k$ are at most one by projection on its right singular space. Grouping by a radius-$\epsilon$ net on its row unit ball gives a row partition with bounded size $q=q(k,\epsilon)$ and row averaging $\Pi$ such that
$$
     \|(1-\Pi)H_k\|_2\le2\epsilon,\quad
     \|\Pi R_k\|_2^2\le\sum_{k<i\le k+q}\sigma_i(G)^2.
$$
Since $\Pi G$ takes values in $[0,1]$, clipping $H_k$ to that interval gives a matrix $V_k$ with $\limsup_n\|H_k-V_k\|_2\le b_k$ by taking $\epsilon$ arbitrarily small at this fixed $k$.

Use [internal reversals §2](internal-reversals.md), including the probability weighting on retained diagonal classes. With
$$
     S(W)=n^{-3}\sum_b\sum_{x\in A_b,z\in B_b} W(x,z),
$$
we have $S(G)\ge c_\delta>0$ for large orders by ordinary graph triangle removal on the three shadows. For any $[0,1]$ matrix $W$ constant on $q$ row classes, any other $[0,1]$ matrix $V$ and $0<\alpha,\beta<1$, that finite estimate reads
$$
  \mathcal K(V)\ge\frac{\alpha\beta}{q}
   \left[(S(W)-\alpha-\beta)_+^2-
                       \frac{2}{\alpha}\|V-W\|_1\right].            \tag{9}
$$
It is important that the cost inside the brackets does not grow with $q$.

Choose $\alpha=\beta=c_\delta/8$, then a fixed $\epsilon$ sufficiently small in terms of $c_\delta$, and $k_1$ with $b_{k_1}\le\epsilon$ and $(k_1+1)^{-1/2}\le\epsilon$. Use $W=\Pi G$ at $k_1,\epsilon$ in the preceding construction. It has at most $q_1=q(k_1,\epsilon)$ row classes and $\limsup_n\|W-H_{k_1}\|_2\le3\epsilon$. We have $\liminf_n S(W)\ge c_\delta-4\epsilon$, since each rectangle in $S$ tests $R_{k_1}$ at cost at most $\sigma_1(R_{k_1})$. For every fixed $k\ge k_1$,
$$
                \limsup_n\|V_k-W\|_1\le 5\epsilon
$$
by the bound on $b_{k_1}$ for the intervening fixed singular band. Thus (9) gives $\liminf_n \mathcal K(V_k)\ge c_0>0$ independently of this $k$, with $c_0$ allowed to depend on $q_1$. Equation (5) costs at most $2b_k$ in the upper limit to return to $H_k$. This proves (8).

## 4. The surviving sign of the quadratic form

The mixed term obeys
$$
      \limsup_n |\mathcal K(H_k,R_k)|\le \sqrt{k a_{k+1}}
                      \longrightarrow0                           \tag{10}
$$
by (5) and monotone summability. Thus on this subsequence there is $c>0$ such that for every sufficiently large fixed $k$,
$$
         \liminf_n [\mathcal K(G)-\mathcal K(R_k)]\ge c .
$$
Apply (6) to $R_k$ and decrease the offset $k$ to any prescribed fixed $j\le k$ using monotonicity.

It remains to pass from $\mathcal K(G)$ to $J$. Terms with $b=s$, or $p=r$ or $p=a$, cost $O(1/n)$ in (4) by prescribing three indices. Otherwise $r,a,p$ are distinct, as are $w,z,t$, by the Latin property. Neither added label equals $b$ or $s$. If $k=l$ in the crossed cells, the six cells form a nine-vertex grid with intersection graph $K_{3,3}$, with bounded multiplicity per grid. The [grid supersaturation implication](ramsey/grid-crosses.md) excludes $\Omega(n^4)$ such grids when even one box direction is subcubic. Hence $\mathcal K(G)=J+o(1)$. This proves (2) along every sequence with fixed-mode convergence. For a fixed $j$, any contrary sequence admits just such a subsequence by diagonal extraction.

The argument also gives a version **without** the box hypothesis by keeping $\mathcal K(G)$ instead of $J$. In (2) one can equivalently add a positive penalty for boxes, for example $\min C/n^3$ inside the brackets in the fixed-$j$ assertion, since all its terms are nonnegative.

## 5. Scope

The spectral interval test of [internal reversals §1](internal-reversals.md) needs only hold up to the number of large *negative* eigenvalues of one of the $\Gamma_i$ here, or the number of large singular values of $L$, at every fixed threshold. Indeed if $J\to0$, (3) contradicts this interval condition. One can take a different test at each threshold. The fourth trace bound of the earlier argument follows for $\Gamma_1$ by counting the two-step multiplicities, but bounding the positive spectrum is unnecessary here. In particular any fixed higher even trace, or just its negative part after restricting to negative eigenvalues, also gives an upper rank budget by Markov. This does not subsume the independent heavy-path truncation test.

The proof forces an alignment with escaping singular mass on the actual projection $G$. No estimate ruling out (3) for general positive-density partial Latin tables is known here. The characteristic-two six-sets in [binary six §4](binary-six.md) do not require (3) or its failure.

## 6. Restricting the operators to actual data

The following refinement can matter when a large spectral sector is present but is not sampled by the shadow. Given $U$, compress the two grid operators to the spans of their respective arrays $B_p(U)$ in §2, one span over $p\in X$ and the transposed one over $t\in Z$. These are orthogonal compressions, not restrictions to invariant subspaces. For $L$ compress its source to the span of $B_s'(U)$ and its target to the span of $C_s'(U)$. Use the three spectral lists from these compressions, denoted by $d(U)$. Each has length at most $n$. Formula (6) holds unchanged with these lists. Indeed the three displayed evaluations are unchanged and (7) holds for all projections. Each grid compression also has at most as many eigenvalues below a given negative number as the full grid operator by the variational principle. The singular values of the compressed $L$ are bounded term by term by those of $L$.

One can implement the signed test without diagonalizing any $n^2$ by $n^2$ matrix. For example let $B$ have columns $B_p(U)$ in ordinary coordinates. Take the positive spectrum of $B^\top B$ with orthonormal eigenvectors $V$ and diagonal of positive eigenvalues $\Lambda$. Then use the negative eigenvalues of
$$
 \Lambda^{-1/2} V^\top B^\top \Gamma_1 B V\Lambda^{-1/2}.             \tag{11}
$$
This is because $BV\Lambda^{-1/2}$ has orthonormal columns spanning the desired space. Use two such orthonormal bases for the rectangular compression. Zero spans give zero lists.

On a subsequence with a fixed limiting profile and $\min C=o(n^3)$, the actual conclusion of §4 is
$$
 \liminf_{k\to\infty}\liminf_n
   \left[J+\min_{d(R_k)}\sum_{i\ge1}d_i(R_k)\sigma_{k+i}(G)^2\right]>0.
                                                                    \tag{12}
$$
Here $R_k$ is the tail at the very cutoff used in the test. Consequently if $J\to0$, some fixed $\tau>0$ works as follows. For **every** fixed $m$ and all sufficiently large fixed $k$, each of the three compressions must have more than $m$ values at threshold $\tau$ for all large orders. In fact at most $m$ such values would cost at most $\tau+m/(k+1)$ in (12).

There is also a geometric restriction on the two grid tests. For such a contrary sequence there are $c,\tau>0$ so that for all large fixed $k$ and then all large $n$, at least $cn$ inputs $p$ have
$$
       \|P_- B_p(R_k)\|_2\ge c ,
$$
where $P_-$ is the spectral projection of the compression in (11), regarded in the original matrix space, at eigenvalues at most $-\tau$. Indeed the expectation of the square dominates $-\mathcal K(R_k)-\tau$ and every $\|B_p(R_k)\|_2\le 1$. For each of these inputs the normalized projection $Z_p=P_- B_p/\|P_-B_p\|_2$ satisfies
$$
     \inf_{\operatorname{rank}W\le m}\|Z_p-W\|_2
                   \ge c-\sqrt{m/(k+1)} .                          \tag{13}
$$
Take the best rank-$m$ approximation of $Z_p$ with probability norm at most one. Its pairing with $B_p$ costs at most $\sqrt m\,\sigma_1(R_k)$, as $B_p$ is a column restriction and permutation. The remaining pairing costs at most the approximation error. This proves (13) and also works on the other grid. No assertion is made that each individual negative eigenvector must be of large matrix rank.

[DATA] [Checks](code/check_codex_signed_six_spectrum.py) on 73 full and partial boards verify 1,314 integer contractions, 7,560 numerical Ky Fan comparisons and 1,314 full and 1,314 compressed numerical spectral bounds, together with the intersection graphs of 5,310 grids and 2,256 ordered integer witnesses. Negative tests include the table $(0,1,1),(0,2,2),(1,0,1),(1,1,2)$ of order three with $U(0,1)=-1$, $U(1,2)=1$ and other entries zero. Here $n^4\mathcal K(U)=-2$. The numerical inequalities use Jacobi iteration on small matrices. The limiting argument in §3 is independent of those tests.

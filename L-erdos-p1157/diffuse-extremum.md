# Diffuse vertex weights on free partial Latin tables

[PROOF, provisional hand proof] This is a second extremal problem. Its positivity is equivalent to failure of BES(7,4). We do not identify its numerical value with the uniform extremum. Logs are natural unless a base is displayed.

## 1. Definition, marginal laws and the variational test

On each finite free partial table put probability weights $p_x,q_y,r_z$ on its three parts. Drop vertices of weight zero. Set
$$
     D=\sum_{xyz\in T}(p_x q_y r_z)^{2/3},\qquad
     d_*=\lim_{\epsilon\downarrow0}\sup_{\max(p_x,q_y,r_z)\le\epsilon} D.
                                                                    \tag{1}
$$
The supremum ranges over all such tables and laws. The cutoffs apply to every atom of all three laws. For every set $E$ of entries, Hölder gives
$$
  \sum_E(p_x q_y r_z)^{2/3}
     \le\left(\sum_E p_x q_y\,\sum_E p_x r_z\,\sum_E q_y r_z\right)^{1/3}.
                                                                    \tag{2}
$$
Each sum on the right is at most one by the Latin property. In particular $0\le d_*\le1$. Equal weights within each part give the equal-exponent problem of [extremal names](extremal-names.md).

Assume $d_*>0$ and take **any** sequence attaining the limit, so all maximum atom sizes tend to zero and $D\to d_*$. Use $\mu$ for the probability law on actual entries proportional to the summands in (1). For arbitrary nonnegative uniformly bounded functions $F,G,H$ of one vertex each,
$$
       \mathbb E_\mu FGH
          \le \|F\|_{L^{3/2}(p)}\|G\|_{L^{3/2}(q)}
                    \|H\|_{L^{3/2}(r)}+o(1).                       \tag{3}
$$
Indeed normalize $p F^{3/2},q G^{3/2},r H^{3/2}$ to new laws. When the three normalizers stay bounded below the new weights are still diffuse, so (1) gives (3). When a normalizer tends to zero use the absolute bound one on the new objective. A zero normalizer gives a zero left side. Subsequences give uniformity at any fixed bound.

The three marginals of $\mu$ are within $o(1)$ in total variation of $p,q,r$. In (3) take $G=H=1$ and $F=1+t1_A$ for any subset $A$. The norm is $1+t p(A)+O(t^2)$ uniformly for $|t|\le1/2$. Apply both signs, first with $|t|$ fixed, then tending to zero. This also shows that bounded positive reweightings attaining equality in (3) with nonvanishing norms yield further extremal sequences.

## 2. A single physical scale

There exist $N\to\infty$ such that $\log(Np_x),\log(Nq_y),\log(Nr_z)$ are tight under the corresponding vertex laws. All claims concern masses, so a very large number of extremely light vertices is allowed.

Indeed on entries with $p_x>K q_y$ the sum of $q_y r_z$ is at most $1/K$, hence (2) bounds the $\mu$-mass by $K^{-1/3}/D$. Use all six comparisons. Thus the three random variables $-\log_2 p_x,-\log_2 q_y,-\log_2 r_z$ differ by tight amounts under $\mu$. For a fixed sufficiently large $L$, the event that the first two differ by at most $L$ has $\mu$-mass at least $1/2$. By (2) its independent $p\times q$ mass is at least $(D/2)^3$. Fixing the second value gives an interval $[t_n-L,t_n+L]$ capturing positive $p$-mass. Take $N=2^{t_n}$, which tends to infinity by diffuseness.

If a centered law is not tight, take a subsequence retaining a positive escaping mass, and on it make the three probabilities of distance at most $j$ from $t_n$ converge for every fixed positive integer $j$. Their limiting masses as $j\to\infty$ are a common $\alpha$ by the tight differences and §1. We have $0<\alpha<1$. Choose $j_n\to\infty$ slowly with both $j_n$ and $2j_n$ capturing mass tending to $\alpha$ on every axis. The bits for distance at most $j_n$ then agree with $\mu$-probability $1-o(1)$. Applying (3) to the three indicators and then their complements gives $1\le\alpha^2+(1-\alpha)^2$, a contradiction.

In particular, retaining just the ranges $[1/(KN),K/N]$ on all parts for a sufficiently large fixed $K$ leaves at least half the $\mu$-mass. Each entry costs at most $K^2/N^2$ in (1) and each part has at most $KN$ vertices. This proves the claimed converse to the uniform construction, including comparability of all three retained part sizes. It also permits translating any vanishing weighted error on entries to $o(N^2)$ unweighted errors on such a fixed band.

## 3. Projection costs

Use [half cap §1](half-cap.md) on the three projections of the free table restricted to the bands in §2. For every $A\subseteq X,B\subseteq Y$,
$$
 \sum_{xyz\in T,\ x\in A,\ y\in B} p_x q_y
                \le \tfrac12 p(A)q(B)+o(1)                         \tag{4}
$$
provided the sum is restricted to the band on $Z$. Here one can first restrict the inputs to the bands too, and integrate the rectangle estimate in both weights up to $K/N$. At fixed $K$ the uniform $o_K(N^2)$ error integrates to $o_K(1)$. Inputs outside their bands cost at most their vertex tail masses.

To use (4) simultaneously on all projections, choose $K=K_n\to\infty$ slowly and **restrict the table and renormalize the vertex laws**. This changes $D$ by $o(1)$ by §1, since the total $\mu$-mass lost is $o(1)$. The new entry law is the old one conditioned on survival. Now (4) holds on all three projections without any further restrictions. This diagonal step avoids charging the unweighted third-axis tail against two unrelated weights. One can also keep the original sequence for (3) and pass to this one only for projection costs.

## 4. An information budget on all three pairs

On each board choose any fixed bounded number of classes on each axis, allowing an arbitrary partition. Along any subsequence with a limiting law $(I,J,K)$ of the three class labels under $\mu$,
$$
  \boxed{\quad \mathcal I(I;J)+\mathcal I(I;K)+\mathcal I(J;K)
                     \ \le\ 3\log\frac1{2d_*}.\quad}               \tag{5}
$$
In this display $\mathcal I$ means the relative entropy of the joint law against the product of its marginals. In particular $d_*\le1/2$.

Indeed work after the negligible trimming of §3. On the common space of entries use three subprobabilities $P_{XY}(xyz)=p_x q_y$ and its analogues. Writing $\mathrm{KL}(u\mid v)=\sum u\log(u/v)$ gives exactly
$$
     \sum_{ij}\mathrm{KL}(\mu\mid P_{ij})=-3\log D                   \tag{6}
$$
since the geometric mean of the three $P_{ij}$ is $D\mu$. On each term group by the corresponding two labels. This decreases divergence by convexity of $t\log t$. The grouped comparison measure has each limiting atom at most half the corresponding product by (4) and §1. Taking a further subsequence for these measures, each term costs at least $\log 2$ plus the mutual information in the limit. Use lower semicontinuity at zero atoms, which follows from $s\log(s/t)\ge-t/e$ and the usual positive-atom formula. This proves (5).

For any joint weak limit of real vector observations the same inequality applies to every finite rectangular quantization with null boundaries. In particular for nonsingular continuous Gaussian pair laws it applies to the actual information integrals. To see the lower approximation, on each fixed cube take sufficiently fine rectangular meshes and use continuity and positivity of the pair and product densities there. Outside the cube the negative contribution of all bins is bounded by the outside product mass divided by $e$. Let the cube grow. The restrictions of §3 do not change the limiting laws.

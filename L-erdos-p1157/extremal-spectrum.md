# Small singular values of the three-part sum on an extremal core

[PROOF, provisional hand proof] Use [diffuse extremum](diffuse-extremum.md) and [Gaussian relations](gaussian-relations.md). Assume $d_*>0$. Put
$$
          k_*=\left\lfloor
          \frac{\log(1/(2d_*))}{\log(2/\sqrt3)}\right\rfloor .
$$

## 1. A weighted core

Start with any attaining sequence. All vertex masses removed below refer to the original probabilities $p,q,r$. Delete any vertex whose incident surviving **entry probability**, still measured by the original $\mu$, is below one fourth of its vertex mass. Repeat to exhaustion. Write $a$ for the sum of removed vertex masses across all axes. Lost entry probability is at most $a/4$ by charging the first deletion. But it is at least $a/3-o(1)$ by the original marginal laws, since a lost entry is counted at most three times in the union bound with multiplicities. Hence $a=o(1)$.

Restrict to the surviving sets and renormalize. The new sequence still attains $d_*$, the entry law is the original one conditioned on survival, and each actual marginal $\rho_i$ dominates one fifth of the new vertex law $p_i$ for all late terms. These claims persist if we start with a deletion of entry probability $o(1)$ and charge it as an additional $o(1)$ loss. In what follows write $\mu$ for the new entry law. In particular every vertex used now has positive marginal.

## 2. A uniform tail estimate

For any two axes and any subsets $A,B$ there is a uniform finite $C$ depending only on $d_*$ with
$$
    \mu_{ij}(A\times B)\le C\,(\rho_i(A)\rho_j(B))^{2/3}.            \tag{1}
$$
In (2) of diffuse extremum, the three sums are bounded respectively by $p_i(A)p_j(B),p_i(A),p_j(B)$. Use §1. Integrate (1) on levels of absolute values. For $r_0=7/4$,
$$
  \mathbb E_\mu |F_i F_j|
          \le C'\|F_i\|_{L^{r_0}(\rho_i)}\|F_j\|_{L^{r_0}(\rho_j)}.  \tag{2}
$$
Indeed at norm one the integral for each function is bounded by the integral of $\min(1,t^{-2r_0/3})$ over $t>0$. By duality the conditional expectation from $j$ to $i$ has bounded norm from $L^{7/4}$ to $L^{7/3}$.

## 3. Spectrum

On the real Hilbert direct sum of the three **centered** $L^2(\rho_i)$ spaces consider
$$
        S(F_1,F_2,F_3)(x,y,z)=F_1(x)+F_2(y)+F_3(z)
                         \quad\text{in } L^2(\mu).                  \tag{3}
$$
The centering removes the two trivial kernel directions and the constant output. On every attaining sequence after §1 the $(k_*+1)$-st smallest singular value, counting zeros of $S^*S$ and taking square roots, has positive lower limit. In fact there is one strictly positive lower bound for all sufficiently diffuse, sufficiently close to optimal cores satisfying the stated domination. No effective value for it is given here.

Suppose along a subsequence there are $k$ orthonormal vectors in the domain with residual norms tending to zero. For each of those triples, conditional expectation of (3) on coordinate $i$ gives
$$
       F_i=-\sum_{j\ne i}\mathbb E_\mu(F_j\mid i)+o_{L^2(\rho_i)}(1).
$$
The main term has bounded $L^{7/3}$ norm by §2. Thus the squares are uniformly integrable along the sequence. For example their integrals on sets of measure $v$ are $O(v^{1/7})+o(1)$ by Hölder. This is needed even though each vector has unit second moment in the direct sum.

Collect the $k$ components on each axis into one vector. The joint laws under $\mu$ are tight by their second moments. Along a convergent subsequence they satisfy [Gaussian relations §1](gaussian-relations.md), since the residuals vanish and the vertex laws are close in total variation to the marginals. All means and covariances under $\mu$ pass to the limit by the tail estimate. Hence the limit is a centered Gaussian with common covariance $\Sigma$ and $3\Sigma=I_k$ by orthonormality. Inequality (2) there gives $k\le k_*$. Taking $k=k_*+1$ proves the assertion, including uniformity by a diagonal contradiction.

In particular, if $d_*>\sqrt3/4$, there is a genuine gap on the whole centered domain. At general $d_*>0$, any unit directions with vanishing residual must have centered normal laws of variance $1/3$ on each axis in the limit. The bounded-label statement has no exceptions even when $k_*>0$.

## 4. A limitation of the result

The normalization is by the actual entry marginals on the trimmed extremizing sequence. We do not obtain a lower bound for the unweighted incidence matrix on every dense table, or exclude the possible Gaussian directions when $d_*$ is small. A restriction to a fixed band of weights as in diffuse extremum §2 preserves positive unweighted density, but can change the operator in (3).

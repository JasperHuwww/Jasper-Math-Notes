# Arbitrary fourth singleton data at bounded expected overlap

[PROOF, provisional hand proof for priority independent audit] Continue [fourth mask](fourth-mask.md), [singleton queries](singleton-queries.md) and [singleton noise](singleton-noise.md). The new inputs are the [diffuse slice lemma](diffuse-slices.md) and a single measurement on triples, made independently of the flags. Here there is no stability assumption on the fourth singleton test, even after a character shift.

## 1. Statement

Take products of binary projective Steiner tables of orders $b_i$ with
$$
          b_*=\min_i b_i\to\infty,\qquad
          \sum_i b_i^{-2}\le M<\infty.                            \tag{1}
$$
In the law $u,y,x$ independent uniform, $s=B(u,y)$, $v=R_s x$, $K=M(x,v)=\{i:x_i=v_i\}$, use
$$
         L_W=\mathbb E f(u,y)g(x,y)h(u,v)W(K,s_K).
$$
All tests are real, of absolute value at most one. For each sequence of $f$ we have
$$
 \boxed{\quad \sup_{g,h,W}|L_W|\to0\quad\Longleftrightarrow\quad
      \sup_{\xi}\|f(u,y)\chi_\xi(B(u,y))\|_{\rm op}\to0.\quad}     \tag{2}
$$
The norm on the right is the probability-kernel operator norm, with **arbitrary** binary frequencies. The hypothesis on the sum in (1) is a bound on the expected intersection of two independent masks. The expected size of just one can diverge. For example $b^2$ equal factors of order $b$ are allowed. The bounded-cost version of the twist test fails at these parameters by fourth mask §7.

Necessity follows from $\chi_\xi(s)=\chi_\xi(x)\chi_\xi(v)\chi_\xi(e(x,v))$, where $e$ is zero off $K$ and $s$ on $K$. Scalar singular vectors of a kernel on independent $u,y$ can be truncated at $R$ at cost at most $2/R$ and scaled to bounded tests. We prove sufficiency.

## 2. A criterion on the weight alone

Allow a residual $r(K,s_K)$ bounded by two. With $\widehat r_K(\xi_K)$ denoting its **ordinary mean** against the character on the nonzero alphabet product, put
$$
   \sigma_L(r)=\sup_\zeta\ \mathbb E_K
            \max_{\xi_K:\operatorname{dist}(\xi_K,\zeta_K)\le L}
                        |\widehat r_K(\xi_K)|^2 .                 \tag{3}
$$
Here $\operatorname{dist}$ is Hamming distance in coordinates and $\zeta$ is a full frequency chosen before the random mask. Use the independent mask law $\Pr(i\in K)=1/b_i$ throughout. We first prove the following implication, uniformly in all other bounded tests:
$$
    \sigma_L(r)\to0\text{ for every fixed }L
                     \quad\Longrightarrow\quad L_r\to0.          \tag{4}
$$
More precisely at each accuracy in the conclusion it suffices to have a sufficiently small upper bound in (3) at one fixed $L$, and sufficiently large $b_*$, depending on $M$ and that accuracy.

By Cauchy, $|L_r|^2\le\langle G,N H\rangle$ for the doubled fields $H=h^{[2]},G=g^{[2]}$ and the three-copy walk $N$ weighted by $r(K,s_K)r(K',s_{K'})$ as in singleton queries §3. It is self-adjoint by reversal, since both flagged letters are preserved. In particular
$$
                  |L_r|^{12}\le\|N^3 H\|_2^2                     \tag{5}
$$
by the spectral theorem, Jensen and $\|H\|,\|G\|\le1$. The argument uses this fixed bounded $H$ instead of estimating the norm on arbitrary concentrated input vectors.

## 3. Three flag words and the exceptional positions

Condition on the word of local equality patterns of $(u,v,v')$. In $N^3$ draw three independent flag words given the patterns, each consisting of the two bits for $s_i=v_i$ and $s_i=v'_i$ at its own step. These choices precede the moves, since their probabilities are constant on the patterns. Conditional on the flags the underlying unweighted transitions have uniform marginals on those patterns. Jensen permits averaging the squared norm in (5) over these flag choices. Call the second step's first mask $K$. This $K$ is independent of the patterns and has its ordinary law.

Let $U\subseteq K$ consist of sites with three distinct letters in the pattern and zero flags in both outside steps. At such sites the middle flags necessarily say second letter only. Put $B=K\setminus U$. Conditional on $K$ each site in $K$ belongs to $B$ with probability at most $7/b_i$, using the three possible equalities and four outside flag bits. Therefore
$$
 \mathbb E c(K)\le M,\qquad \mathbb E|B|\le7M,\qquad
 \Pr(B\cap\widetilde B\ne\varnothing\mid K)
         \le 49\sum_{i\in K} b_i^{-2}\le 49 c(K)/b_* ,             \tag{6}
$$
where $c(K)=\sum_{i\in K}1/b_i$ and $\widetilde B$ is an independent draw given $K$, including resampling the patterns. Restrict to $c(K)\le C$, $|B|\le L$. Discarded paths cost at most $4^6(M/C+7M/L)$ in the squared norm estimate, by the sup norms of the six weights. The two cutoffs are fixed and will be taken large.

Freeze the entire three-step path outside $U$. In the squared norm one may condition first on the starting state outside $U$ and apply Jensen to its remaining path, then average the starting state. This uses the unweighted transition law and bounds the other five scalar factors by $2^5$ before squaring. They use no letters on $U$. On $U$ the remaining operator is
$$
                        T\,D^\psi\,T,                             \tag{7}
$$
where $T$ is the product of the zero-flag moves and $D^\psi$ the product of the second exceptional involutions weighted by
$$
                \psi(s_U)=r(K,s_U,z_B)
$$
with $z_B$ the observed middle letters on $B$. The input $H_{\rm end}$ is $H$ at the frozen outside terminal state, still pointwise bounded by one. Given the patterns and flags before freezing this path, $z_B$ has ordinary uniform independent letter law. It need not be independent of the outside terminal state.

## 4. A common frequency measurement

On one distinct site write the triple as $(w,w+r_0,w+t)$ to avoid confusing a difference with the weight $r$. The differences $(r_0,t)$ are uniform distinct nonzero, and $w$ is uniform outside $\{0,r_0,t\}$. Write $P$ for the product of the projections to these differences on $U$. Since each $T_{0,i}$ differs from its difference projection in norm by at most $2/(b_i-2)$, the commuting projection union bound gives
$$
        \|(1-P)T\|,\ \|T(1-P)\|
              \le\left(\sum_{i\in U}4/(b_i-2)^2\right)^{1/2}
              \le4\sqrt{C/b_*}.
$$
Thus in (7) use $T P D^\psi P T$ with vanishing error at fixed $C$. Do **not** substitute the identity for the compressed outside moves. The displayed square-sum estimate does not bound that substitution.

At fixed $t=(t_i)_{i\in U}$, the middle compressed operator on the differences is
$$
   (P D^\psi P z)(r_0,t)=
     \mathbb E_{w_i\notin\{0,r_{0,i},t_i\}}
              \psi(r_0+w) z(w,t) .                               \tag{8}
$$
The change of the first difference to $w$ and the fixed second difference follow by direct binary addition. Work on each $r_{0,i}\in V_i\setminus\{0,t_i\}$ with uniform normalization. Let $J_i$ extend to $V_i$ by zero and multiply by $\sqrt{(b_i+1)/(b_i-1)}$, so it is isometric. Write $J$ for the tensor, retaining all $t_i$. Extend $\psi$ by zero when a letter is zero. Then (8) is the compression by $J$ of ordinary normalized convolution with this extension, multiplied by $\prod_{i\in U}(b_i+1)/(b_i-2)$. The zero extension removes $w_i=r_{0,i}$ automatically. By the Walsh basis the norm squared of (7) on any input $Z$ of norm at most one is at most
$$
   e^{8C}\sum_{\theta\in V_U}|\widehat\psi(\theta)|^2
               \|\mathcal P_\theta J P T Z\|^2+o_C(1),             \tag{9}
$$
where $\widehat\psi$ is the ordinary mean on the **nonzero** product. Indeed convolution contributes also the factor $\prod b_i/(b_i+1)$ converting these means into full-group coefficients, and $\prod (b_i/(b_i-2))^2\le e^{8C}$. The projection $\mathcal P_\theta$ fixes the Walsh frequency on the first differences, leaving $t$ free.

For each distinct site define positive operators
$$
           E_{i,\eta}=(J_i P_i T_{0,i})^*
                        \mathcal P_\eta (J_i P_i T_{0,i}).
$$
Their sum is at most the identity. Add the positive remainder to the zero-frequency effect, calling the completed effects $\bar E_{i,\eta}$. On other pattern types put all mass on frequency zero. This defines a single subprobability law on full frequencies for each pattern word,
$$
             \pi_H(\zeta)=
                 \langle H,(\bigotimes_i\bar E_{i,\zeta_i})H\rangle ,
                  \qquad \sum_\zeta\pi_H(\zeta)=\|H\|^2\le1.        \tag{10}
$$
The norm is conditional on the patterns. No flag choices have entered (10). The last squared norm in (9) is the quadratic form for the uncompleted effects on $U$. For any nonnegative multipliers independent of the outside terminal state one can average over that state first. It has uniform product marginal conditional on patterns and flags. Replacing the effects by the completed ones then bounds the weighted sum by the corresponding sum against the $U$-marginal of (10). Positivity in the tensor order suffices. No commutativity among effects different at the same site is required.


## 5. Removing the dependence on the outside path

In (9) the coefficients still depend on $z_B$, so the observation following (10) cannot yet be applied. For fixed $K$ with $c(K)\le C$ use [diffuse slices §4](diffuse-slices.md) and (6). The error
$$
     \Delta(K,B,z_B)=\max_{\theta}
       \left(|\widehat\psi(\theta)|-
            \max_{\xi_K:\xi_U=\theta}|\widehat r_K(\xi_K)|\right)_+
$$
has mean $o_C(1)$ over patterns, flags and the outside path, uniformly conditional on this $K$. Here it is important to average the patterns too. No small conditional error on a fixed atypical pattern is asserted. The restriction on $|B|$ can be dropped for this nonnegative error. Replacing the squared coefficient in (9) by the square of the maximum over extensions costs at most $4\Delta$ inside the sum after weighting, because the norms squared sum to at most $\|H_{\rm end}\|^2\le1$ pointwise in the outside state. This use of boundedness avoids a false independence assertion for that state and $z_B$.

The maximum over extensions is independent of the outside path at fixed patterns and flags. Thus use (10). For $\theta=\zeta_U$ every extension differs from $\zeta_K$ at at most $|B|\le L$ sites. Bound by the maximum in (3) and remove the path restrictions by positivity. Now $K$ has the ordinary mask law independently of the patterns, and hence independently of the choice of effects in (10). This proves
$$
        |L_r|^{12}\le
            4^6(M/C+7M/L)+ 2^{10}e^{8C}\sigma_L(r)+o_{C,L}(1).  \tag{11}
$$
This is (4), with $C,L$ taken sufficiently large before the required bound on $\sigma_L$.

## 6. Passing from the weight criterion to (2)

Fix the accuracy and choose the resulting $L$ and threshold $\epsilon>0$ for (3). Start a partition with the full mask information. At each step take $r=W-\mathbb E[W\mid\text{partition}]$. If $\sigma_L(r)>\epsilon$, choose one full word $\zeta$ and frequencies $\xi(K)$ attaining the maximum within distance $L$ from its restriction. Refine by the bit $\chi_{\xi(K)}(s_K)$. The gain in squared norm of the conditional expectation is at least $\epsilon$. In fact the function
$$
                \widehat r_K(\xi(K))\chi_{\xi(K)}(s_K)
$$
is measurable in the refined information, and its correlation with $r$ equals its squared norm, exceeding $\epsilon$. No orthogonality of restricted characters is needed. Stop after at most $\lceil1/\epsilon\rceil$ steps, since the total energy is at most one. The final residual is bounded by two and its contribution is small by (11).

With $m$ bits used, the conditional expectation part is a sum of at most $2^m$ products of selected signs times bounded mask scalars. To see this, for each mask extend its conditional expectation by zero to unused patterns on the ordinary sign cube and take its Walsh expansion there. Each product equals a single fixed full-word character correction $\chi_\eta(e(x,v))$ times a mask-dependent product of at most $mL$ letter signs. Indeed add the chosen full words in the binary dual and take the union of their mismatch sites. These extra letters are selected using just the mask. Thus each term contributes $o(1)$ by singleton queries (1) after absorbing the correction into the three fields. Alternatively use singleton noise (2) for the residual signs. The unrestricted twist norm of the new first field equals $\tau(f)$. The number of terms and the query bound are fixed at this accuracy. This proves (2).

## 7. Scope

This proof treats arbitrary dependence on the singleton data of the fourth cell, with no bound on the number of its letters inspected. It cannot replace this data by the full cell. The overlap hypothesis is used in three places, controlling the cost of the exposed mask, the number of exceptional sites, and the extension factors in the compressed convolution. When the expected overlap diverges, large masks cannot be discarded by (6) at fixed cutoffs. The result also supplies no lower bound for four hits of an arbitrary common marking. All estimates are local mathematical arguments pending independent review.


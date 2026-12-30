# Replacing coupled parameters in a nonnegative rectangle test

[PROOF, provisional] This argument uses a trace hypothesis on one family of operators and a commutative decomposition on the other. It avoids any bound on the number of large twisted blocks. The inputs may depend on the assignment.

## 1. Operator statement

Let $T_s$ be contractions on a finite-dimensional Hilbert space, with $s$ sampled from a finite probability space. For some fixed $l\ge1$ assume uniform integrability of
$$
   N(s_1,\ldots,s_{2l})=
       |\operatorname{tr}(T_{s_1}T_{s_2}^*\cdots T_{s_{2l-1}}T_{s_{2l}}^*)|
                                                                    \tag{1}
$$
for independent draws with replacement, along the sequence. Use ordinary trace. On the auxiliary Hilbert space let $U_t$ be diagonal contractions in one common orthogonal decomposition, allowing a fixed unitary before and after each diagonal. Thus $U_t=L(\sum_\theta d_t(\theta)P_\theta)R$ with $|d_t(\theta)|\le1$. For unit-bounded vectors $X,Y$ in the tensor product suppose
$$
    B(s,t)=\langle X,(T_s\otimes U_t)Y\rangle\ge0,\qquad
                  \mathbb E_{s,t} B(s,t)=o(1)                       \tag{2}
$$
for independent draws with the given marginals. Then $\mathbb E B(s,t)=o(1)$ for **every coupling** of those marginals. The same holds when $B$ differs from a nonnegative function by $o(1)$ in mean absolute value under every coupling. This version allows deleting an invariant exceptional set of negligible relative size for bounded functions. We can replace $s$ by the coupled pair and use the same $T_s$ through the first projection. Thus it suffices to treat a deterministic parameter $t=t(s)$, while the independent mean uses $s$ and a separate copy $s'$.

Absorb the two fixed unitaries into the vectors. Write $Y_\theta=(1\otimes P_\theta)Y$, $w_\theta=\|Y_\theta\|^2$, $\sum w_\theta\le1$. Let
$$
                   v_s=(\sqrt{w_\theta}\, d_{t(s)}(\theta))_\theta .
$$
For each $\delta>0$ the parameter space admits a partition into at most $C(\delta)$ classes such that for $v'_s=v_s-\mathbb E[v_s\mid\text{class}]$,
$$
                  \big\|\mathbb E_s v'_s(v'_s)^*\big\|_{\rm op}\le\delta .
                                                                    \tag{3}
$$
In fact the uncentred second moment has trace at most one. Project to its eigenvalues above $\delta/4$ and partition the projected unit ball into sets of diameter at most $\sqrt{\delta}/2$. On this subspace the conditional residual has squared norm at most $\delta/4$. On the complement conditional centring cannot increase any mean squared projection. Splitting a general testing vector proves (3). The partition depends on $Y$.

## 2. The residual

Write $r_s(\theta)$ for the deviations of $d_{t(s)}(\theta)$ from the class averages and $A_\theta=\mathbb E_s r_s(\theta) T_s$. The square of the norm after applying this residual operator to $Y$ is bounded by $\sum_\theta w_\theta\|A_\theta\|^2$. Raising the bound to $l$ and using Jensen with zero padding gives at most
$$
   \sum_\theta w_\theta \operatorname{tr}((A_\theta A_\theta^*)^l)
   \le \mathbb E\,N\,\left|\sum_\theta w_\theta
                 r_{s_1}(\theta)\overline{r_{s_2}(\theta)}\cdots
                 r_{s_{2l-1}}(\theta)\overline{r_{s_{2l}}(\theta)}\right|.
$$
The sum in absolute values is at most $2^{2l}$. Its absolute first moment is at most $2^{2l-1}\sqrt\delta$ by fixing all but the first draw and using (3). The other vector in this pairing has coordinates of modulus at most $2^{2l-1}\sqrt{w_\theta}$. Thus the residual pairing is bounded by
$$
 \left(2^{2l}\mathbb E N1_{N>A}
                   + A\,2^{2l-1}\sqrt\delta\right)^{1/(2l)}.       \tag{4}
$$
There is no independence between $N$ and the residuals. The truncation is made before using the unweighted first moment.

## 3. The class averages

These give the expectation of the original $B(s,t(s'))$ on first choosing a class with its actual probability and then two independent conditional draws from that class. This is a coupling of the original marginals. For classes of probability below $\tau$ the total cost is at most $C(\delta)\tau$ since the operator coefficients have modulus at most one. On the other classes the joint density with respect to independent draws is at most $1/\tau$. The upper cost there is at most $\tau^{-1}\mathbb E_{s,s'} B(s,t(s'))_+$, vanishing for fixed $\tau$. The negative part also vanishes in the allowed approximation version. Choose $A$ large, then $\delta$ small and finally $\tau$ small, all fixed before taking the sequence limit. This proves §1.

An alternative finite statement is useful. If all $B$ are nonnegative then for every deterministic assignment
$$
 \mathbb E_s B(s,t(s))\le
 \left(2^{2l}\mathbb E N1_{N>A}+A\,2^{2l-1}\sqrt\delta\right)^{1/(2l)}
        + C(\delta)\tau+\tau^{-1}\mathbb E_{s,s'} B(s,t(s')).        \tag{5}
$$
This compares scalar tests. It does not assert that the difference of the two operators has small norm.

## 4. Invariant good sets

In particular take $T_s$ to be the base rectangle pullbacks restricted to a common invariant set of proportion $1-o(1)$ on which the uniform-integrability test holds. In (1) the ordinary trace counts fixed rectangles since adjoints are inverse permutations. Use full probability normalization in the projections of $X,Y$. For unit-bounded functions and an auxiliary contraction the removed part costs at most the exceptional proportion by Cauchy, uniformly in $s,t$. If $B$ before restriction is nonnegative, the approximation version of §1 applies. No spectral gap of the base was used in this transfer itself.

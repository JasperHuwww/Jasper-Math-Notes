# Repeated rank reduction for conditional means of tensor products

**Update.** [Fresh flip](fresh-flip.md) now rules out the joint hypotheses $K_3^Y=o(1)$ and $N=O(n^2)$ at half density. The conditional arguments below are retained for their methods. Statements at arbitrary density or with weaker count hypotheses have separate scope.

[PROOF, provisional hand proof for audit] This uses the positive mixed test in [intermediate scales §3.1](intermediate-scales.md), the selection of two vector lists in the parallel thread's [anchor walk §2](ramsey/anchor-walk.md), and a local projection inspired by §4 there. The iteration below works on arbitrary Hilbert-valued functions of a single symbol. It does not require the estimates on the entries of powers of the walk.

## 1. Statement

Assume the one-colour half regime on $X,Y,Z$, each of size $n$, with $N=O(n^2)$ actual four-edge configurations on at most seven vertices. Use the signs $f,g,h$ on $XY,XZ,YZ$, and the reversal statistic $K_3^Y$ of [reverse words §3](reverse-words.md). For $J=f,h$ let $\lambda_i(J)$ be the decreasing singular values of $J/n$ and put
$$
          E_J(k)=\sum_{i\le k}\lambda_i(J)^2,\qquad
          D(J)=\sum_i\lambda_i(J)^4 .
$$
If $K_3^Y=o(1)$ then for **every fixed** $0<\alpha<1$,
$$
        \liminf_n\min\{E_f(\lfloor n^\alpha\rfloor),
                         E_h(\lfloor n^\alpha\rfloor)\}>0.          \tag{1}
$$
In particular for every fixed $\epsilon>0$,
$$
                   n^\epsilon\min\{D(f),D(h)\}\longrightarrow\infty .
                                                                    \tag{2}
$$
For (2) use $E_J(k)^2\le k D(J)$ with $\alpha<\min(1,\epsilon)$. Thus **any** polynomial decay of either of these fourth sums forces $\liminf K_3^Y>0$ by passage to a subsequence. No rate on the third fourth sum $D(g)$ is needed. The sign matrices still have vanishing cut discrepancy, so for each fixed $k$ both $E_J(k)$ tend to zero. The constants in (1) may depend on $\alpha$.

We prove the $f$ assertion. Swapping $X,Z$ preserves $K_3^Y$ and gives the $h$ assertion with transposed matrices. All Hilbert spaces below are real, finite-dimensional and may vary with $n$. On the rows $X$ use the uniform probability inner product. Products of sign vectors are entrywise unless a tensor product is specified.

## 2. A fixed law with a positive mixed test

Fix any $\xi>0$. We use the following law constructed once, for this fixed tolerance. Its roots are holes $H=(a,b)$ in $XY$. At each root take a uniform occurrence on a selected list of triangles
$$
                       (a,s,t),\quad(r,b,t),\quad(r,s,c)
$$
with all outer pairs missing. Write $c$ for its output, and $\pi$ for the marginal law of $c$. For the occurrence write
$$
                U=1_{A_b}f_s g_c,\qquad A_b=\{p:F(p,b)=1\},
$$
where $F$ is the $XY$ projection. Use primes for an independent occurrence given the same root. We need just
$$
   \Pr(b,s,c)\le C_\xi n^{-3}\quad\text{at each triple},\qquad
   \Pr\big(\langle U,g_{c'}\rangle<\lambda\big)\le\xi+o(1),
                   \qquad \lambda=10^{-6}.                        \tag{3}
$$
Here and below constants may depend on the sequence as well as fixed tolerances. The positive threshold $\lambda$ is independent of the tolerance.

For clarity, [active gap](active-gap.md), [reverse words (18)](reverse-words.md), [activation cap](ramsey/activation-cap.md) and [overlay moments §5](ramsey/overlay-moments.md) supply a positive mass of triangles of sublinear multiplicity $m\le M_n=o(n)$ and $Q_Y\ge1/5$. Keep a positive fraction of the $n^2$ holes each having at least $\rho n$ such occurrences for fixed small $\rho>0$. Use the uniform law on those holes. As in [anchor walk §2](ramsey/anchor-walk.md), select a constant fraction of each list so the two random vectors $U,g_c$ both have covariance operator norm at most a fixed $\omega>0$. For a projection of variance above $\omega$, split by the sign of its centred value. Its mean absolute deviation exceeds $\omega/2$ by boundedness, each side has mass at least $\omega/8$ and the sum of the two squared mean norms increases in some child by at least $\omega^2/4$. That sum is at most two, giving a depth bound.

The positive mixed mean on any fixed positive fraction of the retained holes is at least $1/81920-o(1)$ by [balanced scales §5.2](ramsey/balanced-scales.md), with the same argument as [intermediate scales §3.1](intermediate-scales.md) and the larger threshold $1/20$ in the definition of the test set. In particular apart from a vanishing fraction of holes the conditional mean is at least $1/100000$, since any positive fraction below this would violate the same assertion on that fraction. The conditional variance of $\langle U,g_{c'}\rangle$ is at most $2\omega$ by independence given the root and the two covariance bounds. Choose $\omega$ in terms of $\xi$ to obtain (3). Finally $b,s,c$ recover the first triangle by linearity, giving the first bound of (3). No choice of a later tensor or subspace affects this law.

## 3. Two projections

Suppose along a subsequence $E_f(l)=o(1)$ for $l=\lfloor n^\alpha\rfloor$. For any orthogonal projections $B_c$ of rank at most $l$ on the row space, (3) gives
$$
                    \mathbb E\|B_c U\|^2\le C_\xi E_f(l)=o(1).    \tag{4}
$$
Indeed at fixed $b,c$ the diagonal multiplier by $1_{A_b}g_c$ is a contraction. For uniform $s$ the covariance without centring of $f_s$ has eigenvalues $\lambda_i(f)^2$. Testing it against a positive contraction of rank at most $l$ costs at most $E_f(l)$, by the spectral decomposition. Sum using the atom bound. This estimate is uniform over the chosen projections.

For a feature map $Y:c\mapsto Y_c$ into any Hilbert space, with $\|Y_c\|\le1$, put
$$
   (\mathcal P Y)(H)=\mathbb E(Y_c\mid H),\qquad
   D_\pi(Y)=\sum_{c,d}\pi(c)\pi(d)\langle Y_c,Y_d\rangle^2 .
$$
The second quantity is the sum of squared eigenvalues of $\sum_c\pi(c)Y_c\otimes Y_c$, using $v\otimes v$ for the corresponding rank-one operator in this formula. All norms of functions of $H$ use the root law.

For any $1\le k\le n$, consider a bound
$$
    \|\mathcal P Y\|_2\le e_k
             \quad\text{for all such maps with }D_\pi(Y)\le1/k.   \tag{5}
$$
It gives the following approximation for **every** map $Z$ of pointwise norm at most one, without the restriction on $D_\pi$. There are coefficients $L(H,d)$ such that
$$
 \begin{split}
 \left\|\mathcal P Z-\sum_d\pi(d)L(\cdot,d) Z_d\right\|_2
                                     &\le e_k,\\
               \mathbb E_H\sum_d\pi(d)L(H,d)^2 &\le k .
 \end{split}                                                       \tag{6}
$$
To see this take the first $k$ positive eigenvalues $\rho_i$ of the feature covariance in decreasing order, or all if fewer, with orthonormal eigenvectors $u_i$. The residual feature after projecting off these directions has pointwise norm at most one and $D_\pi\le1/k$ since the total trace is at most one and $\rho_{k+1}\le1/k$ if present. Its conditional mean costs at most $e_k$. Put $\phi_i(d)=\langle Z_d,u_i\rangle/\sqrt{\rho_i}$, orthonormal on $\pi$. The coefficients
$$
                  L(H,d)=\sum_i(\mathcal P\phi_i)(H)\phi_i(d)
$$
give exactly the projected conditional mean. The second bound in (6) follows from orthonormality and contraction of conditional expectation. We will also use (6) with $k=n$ and **zero** error at the first step, since the feature covariance has rank at most $n$. This last assertion does not assume (5) with zero error.


## 4. One reduction of rank

Suppose (6) is available at rank $k$ with error $e$. For every unit-ball map $Y$ we have
$$
      \lambda\|\mathcal P Y\|_2^4
            \le (1+\lambda)\xi+e+
                       \sqrt{kD_\pi(Y)/l}+o(1).                  \tag{7}
$$
The vanishing error is uniform over all feature spaces, maps and ranks at this fixed law.

Indeed consider
$$
        I=\mathbb E\langle U,g_{c'}\rangle
                                  \langle Y_c,Y_{c'}\rangle^2 .
$$
By (3) and the nonnegative weight bounded by one,
$$
        I\ge\lambda\|\mathcal P Y\|_2^4-(1+\lambda)\xi-o(1),
$$
since the mean of the unsquared feature inner product is $\|\mathcal P Y\|_2^2$ by the two independent draws at each root.

For each $c$ project onto the first $l$ directions of the positive operator
$$
           W_c=\sum_d\pi(d)\langle Y_c,Y_d\rangle^4
                                           g_d\otimes g_d .
$$
Denote the projection by $B_c$ and put $R_c=1-B_c$. One has
$$
          \mathbb E_{c\sim\pi}\operatorname{tr}W_c\le D_\pi(Y),
      \qquad
          \|R_c W_c R_c\|_{\rm op}\le \operatorname{tr}(W_c)/l .
$$
Replace $U$ by $R_c U$ in $I$ at cost $o(1)$ by (4). It is important that this replacement is made **before** the next approximation.

Use (6) on the single map
$$
                       Z_d=g_d\otimes Y_d\otimes Y_d .
$$
The remaining expression is the mean inner product of $R_c U\otimes Y_c\otimes Y_c$ with $(\mathcal P Z)(H)$, by the conditional independence of the second occurrence. The error in (6) costs at most $e$, even though $c$ is sampled at the same root, because the first tensor has norm at most one. After the substitution the absolute value is bounded by
$$
 \begin{aligned}
 &\mathbb E\left|\sum_d\pi(d)L(H,d)
        \langle R_c U,g_d\rangle\langle Y_c,Y_d\rangle^2\right|\\
 &\quad\le
 \left(\mathbb E_H\sum_d\pi(d)L(H,d)^2\right)^{1/2}
 \left(\mathbb E\langle R_c U,W_c R_c U\rangle\right)^{1/2}
 \ \le\ \sqrt{k D_\pi(Y)/l}.
 \end{aligned}
$$
Neither independence between $H$ and $c$ nor an entrywise bound on $L$ is needed. This proves (7).

## 5. Iteration

Let $k_0=n$ and $k_{j+1}=\lceil k_j/\sqrt l\rceil$. For a fixed integer $r>2/\alpha+2$ one has $k_r=1$ for all large $n$. Indeed $k_j\le n l^{-j/2}+(1-l^{-1/2})^{-1}$ and $k_j$ is a positive integer. At every step $k_j/(k_{j+1}l)\le l^{-1/2}$.

Start with zero error in (6) at rank $k_0$. Apply (7) to features with $D_\pi(Y)\le1/k_{j+1}$, so the square-root cost is at most $l^{-1/4}=o(1)$. This proves (5) at rank $k_{j+1}$ and hence (6) there. More explicitly define
$$
        a_0=0,\qquad
        a_{j+1}=\left(\frac{(1+\lambda)\xi+a_j}{\lambda}
                                                     \right)^{1/4}.
$$
By induction the errors in (6) can be bounded by $a_j+o(1)$ and the bounds (5) at each positive step by $a_j+o(1)$. These are only finitely many steps. Choose $\xi>0$ **before constructing the law**, small enough that $a_r<1/2$, possible by continuity at zero. There is no dependence on the fraction retained in (3) except in vanishing errors. At $k_r=1$ apply (5) to $Y_c=1$ for every $c$. Its $D_\pi$ and conditional mean norm are both one, a contradiction. This proves (1).

## 6. Scope

More generally the proof excludes (3) whenever there are projections of a polynomially growing allowed rank for which the **uniform upper bound** in (4) tends to zero, for every fixed sufficiently small tolerance. The only role of the $f$ matrix beyond the list construction is this upper bound. In particular (1) is a requirement on singular mass and is stronger than excluding polynomial decay of $D(f)$.

The number of steps used here depends on the fixed power $\alpha$. One cannot let it grow with $n$ on the basis of an unspecified vanishing error in the original comparison tests. This leaves potential concentration of positive spectral mass at ranks growing more slowly than every power of $n$. Also the argument forces a three-step reversal under its spectral hypothesis. It does not convert the resulting signed relation to an actual four-edge configuration.


# Physical vertex cost of a Gaussian direction

[PROOF, provisional hand proof] Use [diffuse extremum](diffuse-extremum.md), $d_*>0$, its attaining sequence and any scale $N$ from §2 there. A nontrivial Gaussian parameter imposes a counting requirement even far in its tails.

## 1. Conclusion

Suppose along a subsequence that a real additive observation as in [Gaussian relations](gaussian-relations.md) has nonzero limiting covariance of rank $k$. Project, center and whiten once so the three limiting laws are standard normal on $\mathbb R^k$. Use $X,Y,Z$ for the whitened observations, $\phi$ for the standard normal density, $a,b,c$ for their values in the limit. The limit has $a+b+c=0$. Pass to any further joint limit on entries with the three real statistics
$$
                  U=\log(Np_x),\qquad V=\log(Nq_y),\qquad W=\log(Nr_z)
$$
using tightness and marginal comparison. In this limit the laws of
$$
    U-\log\phi(a)\mid X=a,\qquad V-\log\phi(b)\mid Y=b,\qquad
    W-\log\phi(c)\mid Z=c                                             \tag{1}
$$
are **uniformly tight in the input**, outside null sets. In fact their two tails are $O(\exp(-t/3))$ at distance $t$, with constants allowed to depend on this limiting law.

In particular on **each** axis the number of positive-weight vertices divided by $N$ tends to infinity. Hence if there is a uniform bound on this ratio on even one part, every tight approximate additive relation is asymptotically constant, for each fixed dimension. This gives a spectral gap on the whole centered domain in [extremal spectrum §3](extremal-spectrum.md) under that size hypothesis. Indeed trimming preserves the upper size bound and the same scale up to negligible renormalization. Any unit direction with vanishing residual would give rank one by the tail argument there. Likewise the triangular conclusion in [triangular relations](triangular-relations.md) then allows only constants for tight fixed-dimensional labels.

## 2. A comparison on small boxes

In the limit consider three cubes about $a,b,c=-a-b$ with common side $h$ and sides parallel to the coordinate axes. Their individual Gaussian probabilities are $u,v,w$. In the finite approximants restrict entries to these three cubes and also to
$$
                          p_x>K\phi(a)q_y/\phi(b).
$$
For such entries the sum of $q_y r_z$ is at most $\phi(b)/(K\phi(a))$ times the sum of $p_x r_z$. The three pair sums are bounded by the corresponding products of physical cube masses. Thus (2) of diffuse extremum, on taking limits at fixed cube and using open sets for the strict inequality, gives
$$
 \Pr\bigl(\text{three cubes},\ U-V>\log K+\log\phi(a)-\log\phi(b)\bigr)
 \le d_*^{-1}(uvw)^{2/3}\left(\frac{\phi(b)u}{K\phi(a)v}\right)^{1/3}.
                                                                       \tag{2}
$$
Here open cubes have null boundaries. Crucially all three marginal densities remain in the estimate until after passing to small cubes.

The joint density of the first two Gaussian coordinates against $da\,db$ is
$$
                   (2/\sqrt3)^k(\phi(a)\phi(b)\phi(-a-b))^{2/3}.
$$
The intersection window in these two coordinates has volume $(3/4)^k h^{2k}$, by the area of $|s|,|t|,|s+t|<1/2$ in each coordinate. Divide (2) by the three-cube probability and let $h\downarrow0$. At almost every pair of centers we obtain
$$
  \Pr(U-\log\phi(a)>V-\log\phi(b)+\log K\mid a,b,c)
                       \le (2/\sqrt3)^k d_*^{-1} K^{-1/3}.           \tag{3}
$$
For precision on this differentiation, first use the event $U-V>q$ for each fixed rational $q$ and take $K=\exp(q)\phi(b)/\phi(a)$ in (2). The window is a dilate of a fixed neighborhood with bounded eccentricity, so differentiation applies simultaneously to these countably many densities. Approximate a real threshold from above. This also applies to the other five orders.

## 3. Anchoring and counting

By [conditional relations §1](conditional-relations.md), each individual conditional marginal in (3) depends only on its own input. To get a uniform tail comparison **without any conditional independence of $U,V$**, first note the following averaged bound. Write $\widehat U=U-\log\phi(a)$ and likewise on the other axes. For almost every pair $a,b$,
$$
  \Pr(\widehat U>t\mid a)\le
              \Pr(\widehat V>s\mid b)+C\exp(-(t-s)/3),
                 \qquad t>s .                                       \tag{4}
$$
This gives uniform tightness by fixing a typical $b$ and then taking $s$ large, and by reversing signs for the lower tails.

## 4. A refinement with intervals

In fact $\widehat U,\widehat V,\widehat W$ are bounded **above** by a common finite constant, and the lower tails in (1) are $O(e^{-2t/3})$. To justify the local estimates let $I,J,L$ be intervals for the three hatted statistics with conditional probabilities $\alpha,\beta,\chi$ under their individual input laws. At almost every triple of inputs, put
$$
      R=\Pr(\widehat U\in I,\widehat V\in J,\widehat W\in L\mid a,b,c).
$$
The following estimates hold simultaneously, with $C=(2/\sqrt3)^k/d_*$.
$$
\begin{aligned}
 R^3/C^3&\le(\alpha\beta)(\alpha\chi)(\beta\chi),\\
 R^3/C^3&\le(\alpha\beta)(\alpha\chi)
                   e^{\sup J-\inf I}(\alpha\chi),\\
 R^3/C^3&\le e^{2\sup I-\inf J-\inf L}(\beta\chi)^3.                  \tag{5}
\end{aligned}
$$
In the second line replace the $YZ$ sum by the $XZ$ sum times the bound on $q_y/p_x$. In the third line replace both the $XY$ and $XZ$ sums by the $YZ$ sum times the respective bounds on $p_x/r_z,p_x/q_y$.

More explicitly, do the small-box calculation of §2 first with fixed intervals for **unshifted** $U,V,W$ from a countable dense endpoint list avoiding atoms of the limiting marginal laws, allowing infinite endpoints. Each physical restricted cube mass divided by its unrestricted mass tends after differentiation to the corresponding conditional probability. The factors from the cube masses convert $e^{\sup J_{\rm raw}-\inf I_{\rm raw}}$ to $e^{\sup J-\inf I}$ by multiplication by $\phi(a)/\phi(b)$, and likewise in the third line. This proves (5) at all typical centers for the countable list. Approximation from either side there gives any intervals in hatted variables, including half-open conventions. Infinite right sides can be ignored. The use of probabilities conditional on **one** input in this computation agrees with the marginals in the first paragraph by [conditional relations](conditional-relations.md).

For the upper bound put $P(t)$ equal to the largest of the three essential suprema of the upper tails. It tends to zero by §3. Estimate $\Pr(\widehat U>t\mid a)$ by splitting $\widehat V$ at $t/2$ and $t$, with $\widehat W$ unrestricted. For the first two pieces use the second line of (5). For the last piece use the first. Permute the variables and take essential suprema to obtain
$$
       P(t)\le C P(t)\left(e^{-t/6}+P(t/2)^{1/3}+P(t)^{1/3}\right).
$$
Thus $P(t)=0$ for all large $t$.

For the other tail write $Q_j$ for the largest essential supremum of the probabilities of a value strictly below $-j$, for integers $j\ge0$. Bound the probability that $\widehat U<-j$. The part where either other variable is also below $-j$ costs at most $2C Q_j^{4/3}$ by the first line. Otherwise split each partner into $[0,\infty)$ and $[-l-1,-l)$ for $0\le l<j$. Apply the third line of (5) and sum. This gives
$$
       Q_j \le 2C Q_j^{4/3}+ C e^{-2j/3}
                \left(1+\sum_{l=0}^{j-1} e^{(l+1)/3}Q_l\right)^2 .
$$
Let $T_j$ be the parenthesis times $e^{-j/3}$. Then $T_j\to0$ since $Q_j\to0$, and $Q_j=O(T_j^2)$ by absorption. Thus $T_{j+1}=e^{-1/3}T_j+Q_j$ first gives $T_j=O(e^{-j/4})$, and substituting this back gives $T_j=O(e^{-j/3})$ by geometric summation. This proves the claimed lower-tail estimate.

## 5. Returning to actual vertex counts

If $U\le H+\log\phi(a)$ almost surely, then for every bounded open ball $B$ in parameter space
$$
 \liminf \frac{\#\{x:X_x\in B\}}{N}
    \ \ge\ \mathbb E[1_{X\in B}e^{-U}]
    \ \ge\ e^{-H}\operatorname{vol}(B).                              \tag{6}
$$
Indeed the finite expectation under $p$ equals that ratio. Use marginal convergence, truncate the exponential and use lower semicontinuity. Balls of arbitrarily large fixed radius give the conclusion. Even if one discards sets of vanishing vertex mass before counting, the same inequality holds by the truncated test. The argument works in each joint-limit subsequence, which suffices to rule out any subsequence with a fixed bound on one size ratio. The constants above have no asserted uniformity over different limits.

# An explicit inverse-moment estimate for the weighted group law

[JOINT PROOF, provisional hand proof for independent audit] This makes the distributional part of [axis boundary §2](axis-boundary.md) quantitative in the **energy deficit**. It uses p1157 [group scores (4)–(5)](../group-scores.md) and the lower tail of [hidden centres (7)](hidden-centres.md). No rate in the half-regime cut errors is required.

## 1. Application to every positive label bias

Use the half regime, $N=o(n^3)$, $v_*=n/(1+N/n^2)$ and either fixed sign with $K_\sigma^Y=o(1)$. Write $S=|Q_X|+|Q_Y|+|Q_Z|$ and $d_{bs}$ as in [axis saturation §1](axis-saturation.md). For any fixed $0<d\le1$ set
$$
             \eta=(d/20)^{9/2},\qquad \gamma=(d/20)^9.
$$
After arbitrary occurrence deletion or weighting in $[0,1]$, with $m$ the **remaining** weight at a tip and $C_0>0$ fixed,
$$
 \boxed{\quad\frac1{n^3}\sum_\tau w_\tau
       1_{\{d_{bs}\ge d,\ S\ge1-\eta,\ m\le C_0 v_*^\gamma\}}
                   \ \longrightarrow\ 0 .\quad}                  \tag{1}
$$
This extends the explicit results to arbitrarily small fixed positive $d$. For the particular thresholds $.15,.18$ one may instead use the parameters of axis saturation (2). The exponent in (1) goes to zero at $d=0$. The fixed-density exclusion at zero in axis boundary §4 has no numerical parameters.

## 2. Convex comparison with unequal means

Take the diffuse posterior law on $i$ and use the notation of axis boundary §2 before imposing energy equality. Work in a subsequential limit. Write $\mu_p,\mu_q$ for the vertex laws of the two occupation probabilities, and $\nu_p,\nu_q$ for their edge laws. They are still given by $2x\,d\mu_p(x),2x\,d\mu_q(x)$. Write
$$
 e_p=\int(2x-1)^2\,d\mu_p(x),\quad e_q=\int(2x-1)^2\,d\mu_q(x),
       \qquad \lambda=2/3-e_p-e_q .
$$
Here $\lambda$ denotes the deficit, distinct from the posterior atom cap in axis boundary. By the overlap estimates, $\lambda\ge0$. The means $P,Q$ of the two edge laws are $(1+e_p)/2,(1+e_q)/2$. Put
$$
            D_p=1-P/2-Q,\qquad D_q=1-Q/2-P .
$$
Both are nonnegative, by $e_p+2e_q,2e_p+e_q\le1$, and $D_p+D_q=3\lambda/4$.

For the weighted tournament at the first side, its score $r_i$ (including half its own weight) is at most $1-q$ in mean positive excess in the edge law. Indeed the only out-neighbours counted while the corresponding cross is occupied are on double positives, and the half diagonal costs a vanishing amount. The mean score is exactly the edge mean of $p/2$ by conditioning on the active set. Hence the mean absolute discrepancy from $1-q$ tends to $D_p$. The transpose costs $D_q$.

Consequently, for every continuous convex test $\phi$ on $[0,1]$ of Lipschitz constant $L$,
$$
     \nu_q(\phi)\le \nu_p(T^*\phi)+L D_p,\qquad
     \nu_p(\phi)\le \nu_q(T^*\phi)+L D_q,\qquad
            (T^*\phi)(x)=\int_0^1\phi(1-ux)\,du .
$$
The weighted tournament comparison is exact before the discrepancy is inserted. Each application of $T^*$ preserves convexity and at least halves the Lipschitz bound. Iterate to the fixed law $\beta$ of density $2x$ as in axis boundary, summing the errors in alternating order. For either edge law $\nu$,
$$
    \nu(\phi)\le\beta(\phi)+L\lambda,\qquad
             |\nu(x)-\beta(x)|\le\lambda ,                       \tag{2}
$$
since $(D_p+D_q/2)/(1-1/4)\le\lambda$ and likewise after the exchange. Here the last notation means the difference of the means. This is a one-sided estimate for convex functions, with a two-sided estimate for affine functions.

## 3. Recovering a lower hinge bound from the inverse moment

Let $\mu$ be the vertex law corresponding to $\nu$. For $\lambda\le1/10$ we claim
$$
      \boxed{\quad\int |2x-1|\,d\mu(x)
                 \ge 1/2-4\lambda^{2/9}-7\lambda.\quad}           \tag{3}
$$
At zero deficit use axis boundary (2). For positive deficit define for all real $t$
$$
         \Delta(t)=\int(t-x)_+\,d(\beta-\nu)(x).
$$
By (2), $\Delta\ge-\lambda$. As in axis boundary both measures have inverse moment exactly two. It follows that
$$
       \int_0^1 2t^{-3}\Delta(t)\,dt=\int x\,d(\beta-\nu)(x)
                                         \le\lambda .
$$
The two separate nonnegative hinge integrals are finite by that same inverse-moment identity. To control the negative part, use $\mu([0,t])\le7t$ from hidden centres (7) for $t<1/2$ by continuous enlargement, and the trivial bound thereafter. Since $2x(t-x)_+\le t^2/2$ on the support, the negative part of $\Delta$ is at most $7t^3/2$. Integrate this bound to $r=\lambda^{1/3}$ and the bound $\lambda$ afterwards:
$$
         \int_0^1 2t^{-3}\Delta(t)_+\,dt
                 \le \lambda+7r+\lambda/r^2\le\lambda+8\lambda^{1/3}.
                                                                    \tag{4}
$$

Now $g=\Delta+\lambda$ is nonnegative on the whole real line, and $g(t)-t^2$ is concave. Indeed the second derivative of the positive hinge term is the density of $\beta$ bounded by two, whereas the subtracted term is convex. In particular at every point a supporting slope $v$ gives $g(t+h)\le g(t)+vh+h^2$ for all $h$. Nonnegativity implies $|v|\le2\sqrt{g(t)}$, so $\sqrt g$ is 1-Lipschitz by exchanging the two points in the resulting upper estimate.

Put $H=\Delta(1/2)_+$. Then $H\le1/24$ by the hinge of $\beta$. If $H>0$, at displacement $s$ from $1/2$ with $|s|\le\sqrt H$ the positive part is at least $((\sqrt H-|s|)^2-\lambda)_+$. This is a symmetric lower bound on an interval inside $(0,1)$. Convexity of $2t^{-3}$ gives paired average weight at least 16. Thus
$$
 \int_0^1 2t^{-3}\Delta(t)_+\,dt
        \ge 16\left(\frac23 H^{3/2}-2\lambda\sqrt H\right).
$$
In (4) use $\sqrt H\le1/4$ and $8\lambda^{1/3}+9\lambda\le(32/3)\lambda^{1/3}$ for $0\le\lambda\le1/10$. It follows that $H\le\lambda^{2/9}$.

Finally use $\int x\,d\mu=1/2$, so $\int|2x-1|\,d\mu=\int (2-1/x)_+\,d\nu$, with value zero at zero. The test on the right is
$$
        4(x-1/2)_+-\int_{1/2}^1 2t^{-3}(x-t)_+\,dt .
$$
Its integral under $\beta$ is $1/2$. The loss in the first hinge is at most $H+\lambda$ by changing from $(t-x)_+$ to $(x-t)_+$ and using (2). The integral of the other hinges can increase by at most $3\lambda$ by (2). This proves (3). Neither the edge law nor the vertex law was assumed symmetric.

## 4. Inserting the disagreement test

On a contrary list for (1) keep one sign pattern as in axis saturation §2. The two other scores cannot sum to $.8$ in the limit by axis probes (1), so the vanishing-bit baseline makes the sign at $Y$ positive on the selected sublist up to negligible exceptions. Put $G_*=2(\eta+12\sqrt\gamma)=26\eta$. The endpoint deficit in axis saturation (5) is at most $G_*$. Apply (3) at that endpoint to the selected private history. For fixed probe parameters and bin accuracy, the likelihood trimming at the chosen prefix supplies a diffuse posterior law with the same limiting energies and mean absolute prediction. Use (3) on the component indexed by the opposite endpoint, then send the probe parameters and bin errors to their limits as in axis saturation (7). The estimate is continuous in the deficit. With $u$ that prediction, the cap argument there gives
$$
 \frac12-4G_*^{2/9}-7G_*
       \le\liminf\mathbb E|u|
       \le \frac{1-d}{2}
            +7l+\sqrt{7(1+\log(1/(2l)))}(\sqrt{G_*}+2\eta).
$$
This notation can be read on any convergent subsequence of the fixed-parameter scalar averages. The term $(1-d)/2$ is the upper bound on the mean of the selected disagreement profile, since (1) uses the **representation** bias. There is no cost for changing to a uniform label-pair law.

Take $l=d/1000$. Then $1+\log(500/d)\le8/d$ by $\log 500<7$ and $\log(1/d)\le1/d-1$. We have
$$
     4G_*^{2/9}<.413d,\qquad
     7G_*<.001d,\qquad
     \sqrt{G_*}+2\eta<.0061\,d^{9/4}.
$$
The square-root coefficient is at most $8/\sqrt d$. The total error on both sides is consequently at most $(.413+.001+.007+8\cdot.0061)d<d/2$, which is a contradiction. This proves (1).

**Scope.** The rate in (3) is a stability estimate for limiting posterior laws. It does not impose any finite rate of convergence to the half regime. Neither (1) nor (3) forces a positive density of near-boundary scores.


## 5. Checks

[DATA] [Stability checks](check_axis_stability.py) verify the displayed constants by rational powers, 10,201 grid comparisons and 456 concavity checks on midpoint laws with their exact size biases. The finite discrepancy identity was checked on 114 boards, with a nonzero negative part on 70 boards before paying for the double positives. No limiting step is certified by these computations.


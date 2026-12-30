# Arbitrary balanced weights on the three scores

[JOINT PROOF, provisional hand proof] The exclusion in [ordered conflicts §5](ordered-conflicts.md) applies to both extremal weight patterns in [axis probes (1)](axis-probes.md). A single estimate then covers weights chosen separately at each tip. This section uses the minority-sign proof only at the two ends of the score with vanishing centre count.

## 1. Statement

Assume the half regime, $N=o(n^3)$ and $K_\sigma^Y=o(1)$ for either one sign. Let $q_i=|Q_i|$ for $i=X,Y,Z$. Define
$$
      B=\max_{1\le w_i\le2}\frac{\sum_i w_i q_i}{\sum_i w_i}
       =\max\left(\frac{2x+y+z}{4},\frac{2x+2y+z}{5}\right)
$$
where $x\ge y\ge z$ are the ordered scores. Indeed the ratio is monotone or constant in each weight separately with the others held fixed. The all-equal average is no larger than the first displayed corner, and the corner allocations are maximized by doubling the largest scores. Thus the same maximum covers every positive weighting of ratio at most two.

For $0<\xi\le1$ let
$$
 \rho=\xi/64,\quad \delta=\rho/2,\quad
 k=10\lceil\log_2(1/\delta)\rceil+61,\qquad
 r=\delta/(2^{15}k^3),\qquad b=r^6/2^{60}.
$$
For any weights $0\le R_\tau\le1$ on the occurrences with missing outer pairs and own multiplicities $m_R$, and every fixed $C_0>0$,
$$
  \boxed{\quad\limsup_n n^{-3}\sum_\tau R_\tau
       1_{\{B\ge1/3-b,\ m_R\le C_0 v_*^{b^2}\}}\le\xi.\quad}      \tag{1}
$$
In particular any list of positive original density with maximum remaining multiplicity $v_*^{o(1)}$ and mean $B\to1/3$ forces all six signed counts to have positive lower limits. Indeed the zero-exponent upper bound holds in mean positive excess by axis probes. On any contrary subsequence with a vanishing signed count, choose $\xi$ smaller than the lower density in $n^3$ units. Convergence of $B$ in probability then violates (1).

A stronger version uses $b=r^3/2^{27}$ for the maximum over those corners where the unique exceptional weight is at $X$ or $Z$, with $Y$ the qualifying part. If two or more parts have vanishing signed counts, this stronger parameter works for the entire maximum in (1). The qualifying part can be chosen after fixing the corner.

## 2. Localizing the energy deficit

Suppose the contrary event has weight greater than $\xi n^3$ along a subsequence. Restrict to one of the six maximizing corners $w$ with positive mass at least $\xi n^3/6$, let $h$ denote the index with exceptional weight, and put $H=\sum_i w_i\in\{4,5\}$, $\gamma=b^2$. The upper bound on the sum of any two moduli is $.8$ in mean positive excess by axis probes (1) at these parameters. If $q_Y$ tends to zero, then a four-weight corner is at most $.8+.45+o(1)$ before division by four, and a five-weight corner is at most $1.6+o(1)$ before division by five. Here the single cap $.45$ follows from [private probes (2)](private-probes.md). These leave fixed margins. Thus $Q_Y$ is positive up to negligible exceptions by the single-bit baseline which bounds its negative part. Keep one of the four other sign choices with weight at least $\xi n^3/32$ and remove outer symbols of remaining weight less than $\rho n^2$. This leaves mass at least $\rho n^3$. For the stronger version with $h\ne Y$, exchange $X,Z$ first if needed so that $h=Z$. Use this orientation for the symbol removal.

Use private histories with equal probability of probing either incident sign, as in [axis saturation §3](axis-saturation.md). Write $e_{ij}$ for the full predicted sign energy at vertex $i$ tested on part $j$. For $i,j,l$ distinct let $D_{ij}$ be the active squared error between the predictions at $i,j$, after applying the selected score sign at $l$. The cost of the two projections for a single score is at most $4\sqrt\gamma$ in the limiting estimates. Thus
$$
  \sum_i R_i+\sum_{i<j} w_l D_{ij}
           \le 2H(b+4\sqrt\gamma)\le50b=:G',
  \qquad
  R_i=(w_j+w_l)/3-w_l e_{ij}-w_j e_{il}.                        \tag{2}
$$
The sum on the left equals $2H/3$ minus twice the weighted sum of the signed predicted products. Each $R_i$ is nonnegative by $2e_{ij}+e_{il},e_{ij}+2e_{il}\le1$. All scalar estimates can be taken on the same iterated limits as in ordered conflicts (7). The true occurrence weights $R_\tau$ are distinct from the deficits $R_i$.

At $h$ the two incident weights agree. Hence $\lambda_h=2/3-e_{hi}-e_{hj}\le G'$ and $|e_{hi}-1/3|\le2G'$ by the two overlap bounds. For each of the other vertices $i$,
$$
    |e_{ih}-e_{hi}|\le2\sqrt{D_{ih}}\le2\sqrt{G'} .
$$
Indeed the two full energies equal the active energies in the limit by the private cut estimate. Apply Cauchy to the difference of the two squares, using sign adjustment before subtraction. Solving for the last directed energy at $i$ gives
$$
    |e_{ij}-1/3|\le G'+2|e_{ih}-1/3|
       \le5G'+4\sqrt{G'},\qquad
    \lambda_i\le7G'+6\sqrt{G'}\le13\sqrt{G'} .                    \tag{3}
$$
No lower bound on the smallest score was assumed in this calculation.

## 3. Using only one endpoint

Set $b_0=r^3/2^{26}$. For the general value $b=r^6/2^{60}$ we have
$$
   \lambda_Z\le13\sqrt{50b}\le(r/80)^3,\quad
   D_{XZ}\le50b\le26b_0,\quad\sqrt\gamma\le b_0.
$$
For the stronger value $b=r^3/2^{27}$ at $h=Z$ the first bound follows instead from $\lambda_Z\le G'=50b\le26b_0\le(r/80)^3$. The two remaining bounds are unchanged. These are precisely the inputs used at the qualifying matching in ordered conflicts §§4–5. In detail the lower hinge test gives minority weight $P_0\ge r^2/48$, and its projection costs
$$
      2b_0\sqrt{P_0}+(\sqrt{2rP_0}+b_0)\sqrt{26b_0}<rP_0 .
$$
The symbol weight floor and the ordered conflict estimate at tolerance $8r$ make the terminal charge at least $2rP_0$, a contradiction. This proves both versions of (1). The stronger test uses only an energy deficit at one end and the alignment error on the qualifying matching. It need not use a fourth-power bound on the joint score sum.


[DATA] [Checks](check_weighted_boundary.py) used 56,875 rational weight tests, 3,600 energy identities, 3,600 separate estimates at small deficit and 314 threshold checks. These are scalar checks. They do not generate hosts meeting the asymptotic assumptions.


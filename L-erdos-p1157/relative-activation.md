# Reweighting the lower rows in the two rectangle counts

[PROOF, provisional hand proof] We sharpen the uniform exponent for [tips](uniform-tip-power.md) and [mask removal](power-mask-removal.md). The lower rows of the four rectangles are drawn only when needed. The cost of this change of law in any single error is at most quadratic. In prediction we use the total mass of a pushed subprobability to improve the bound on nearly deterministic histories.

## 1. Range

Write $R=1+N/n^2$ and $v=n/R$, under the half-regime hypotheses of uniform tip power §1. Put
$$
          \gamma_1=6\cdot10^{-20},\qquad \sigma_1=58\cdot10^{-10}.
$$
With one active test, for every fixed $C<\infty$ the number of occurrences with own tip multiplicity $\le C v^{\gamma_1}$ is $o(n^3)$. Likewise [power mask removal (2)](power-mask-removal.md) holds with $\gamma_1$. Thus if $R=O(v^{\gamma_1})$, all the unmasked, representative and swap conclusions of the two notes hold. In particular
$$
 \boxed{ N=O(n^{2+2^{-64}})\quad\Longrightarrow\quad
     \liminf_n\inf_{|S|\ge\rho n} K(S)>0
                     \quad\text{for every fixed }0<\rho\le1 . }   \tag{1}
$$
This is conditional on half density. It is an unsigned reversal statement. No lower bound on $N$ at this scale follows from (1) alone.

## 2. Two levels of activation

We prove [uniform tip power §2](uniform-tip-power.md) with $\sigma_1$ in place of $2^{-44}$. Suppose a dense table $C(a,i)$ remains after imposing the approximation
$$
         g(p,C(a,i))=u_a(p)v_i(p)
              \quad\text{with at most }\sigma_1 n
                       \text{ errors on }A
$$
at each position. Here $|A|=(1/2+o(1))n$, the entries are distinct in each column, and the maximum symbol multiplicity within a row is $M=o(v)$. We can always shrink a larger test set first. At a uniform $y$ call $c$ active if $T_y c$ exists in $A$. Remove symbols for which the activation probability differs from $1/4$ by more than a slowly vanishing tolerance. This costs $o(n^2)$ positions by the cut of $G$ and column uniqueness.

For a pair of table columns $i,j$ let $d(i,j)$ be the fraction of rows with both entries present, and $d_y(i,j)$ the fraction with both also active. Use $b_y=d_y/d$ with zero at $d=0$. Define
$$
                  \theta=2/25,\qquad
                  h_y(i,j)=\min(1,b_y(i,j)/\theta).
$$
For each root symbol $q$, let $H_q(i,j)=1$ if the row $a$ with $C(a,i)=q$ exists and has $c=C(a,j)$ defined. Let $H_{yq\epsilon}(i,j)$ equal $h_y(i,j)$ if $H_q=1$, both $q,c$ are active and
$$
            J_y(q,c)=g(T_y q,c)g(T_y c,q)=\epsilon
                          \quad (\epsilon=\pm1),
$$
and zero otherwise. The available top pairs and bottom pairs come from the same table. In particular
$$
 \begin{split}
 \mathbb E_{y,q,i,j}\sum_\epsilon H_{yq\epsilon}(i,j)
  &=\mathbb E_{y,i,j} d(i,j)b_y(i,j)h_y(i,j)\\
  &\ge (1/16-\theta/4-o(1))\mathbb E_{q,i,j}H_q(i,j).
 \end{split}                                                       \tag{2}
$$
Indeed $b\min(1,b/\theta)\ge b-\theta/4$. The average of $d_y$ is the mean square row degree of the activated graph in probability units. At each row Jensen bounds its mean square below by $(1/16-o(1))$ times the original squared row degree. Also $\mathbb E_{i,j}d=\mathbb E_{q,i,j}H_q$ by column uniqueness.

Restrict all these matrices to the entries with
$$
      \mathbb E_y\sum_\epsilon H_{yq\epsilon}(i,j)
                \ge \zeta H_q(i,j),\qquad \zeta=4249/100000.
$$
Write $D_q,D_{yq\epsilon}$ for the restrictions. Since $\zeta<1/16-\theta/4$ and the original mean is bounded below, $\mathbb E D_q\gg1$ in the full denominator. For the normalized four-cycle count $\mathcal C$ of uniform tip power (5) let $\mathcal R=\mathbb E_q\mathcal C(D_q)\ge(\mathbb E D_q)^4$. Then
$$
        \mathbb E_{y,q}\sum_\epsilon \mathcal C(D_{yq\epsilon})
                \ge (8\zeta^4-o(1))\mathcal R.                     \tag{3}
$$
In fact, at each retained root the nonzero matrices are supported on the event that $q$ is active. The measure on $y,\epsilon$ with uniform $y$ and counting measure on the two signs, restricted to this event, has total mass at most $1/2+o(1)$. Jensen for the fourth power of the Schatten 4-norm costs the **cube** of this mass in the denominator. The mean matrix dominates $\zeta D_q$ entrywise, giving (3).

## 3. Paying for the bottom rows in pairs

Expand $\mathcal R$ with indices $q,i_0,i_1,j_0,j_1$. At each of the four slots $(\alpha,\beta)$ the root $q$ and $i_\alpha$ determine $a_\alpha$. The top companion is $c_{\alpha\beta}=C(a_\alpha,j_\beta)$. Given these indices, choose a bottom row independently per slot, uniformly on the $nd(i_\alpha,j_\beta)$ possibilities. This is the prior law before choosing $y$.

On the activated side of (3), take instead the uniform law on active bottom rows. An empty set gives zero weight. The change of measure for a single bottom row, **including** the factor $h_y$ for its slot, has density at most $1/\theta$ relative to the prior, since $h_y/b_y\le1/\theta$ when $b_y>0$. For an unused bottom row integrate it out at cost at most one. At any fixed $y$ at most one colour contributes to the whole product.

Use precisely the three rectangle comparisons of [uniform tip power §2.2](uniform-tip-power.md). In each of the 32 evaluations per comparison, the testing argument and the entry being tested together involve at most two bottom rows. There are eight evaluations involving only top slots, sixteen involving one bottom row, and eight involving two. Fix the needed prior rows before drawing $y$. Each evaluation error costs at most $\sigma_1$ by injectivity of $y\mapsto T_y c$ for the testing symbol $c$. The final four companion evaluations involve only top slots. The total comparison error is therefore at most
$$
              [24(1+1/\theta)^2+4]\,\sigma_1\mathcal R .           \tag{4}
$$
The exceptional angle charges still vanish. For precision, discard first any top arrays with one of the four $d(i_\alpha,j_\beta)<\eta$ for a fixed $\eta>0$. Their full mass is at most $4\eta$ since $\mathbb E_q H_q(i,j)=d(i,j)$ before restriction. On the rest the needed one or two prior bottom rows cost at most $\eta^{-2}$ relative to free rows. The atom bounds for distinct-rectangle pairs in uniform tip power §2.2 therefore still apply with a fixed factor depending on $\eta,\theta$. Bottom pairs and top-bottom pairs cost $o_\eta(1)$ by the two-sided flip. For the three pairs of companions use $O(M/n^2)$ atoms and the double-positive bound, costing $o(1)$ since $M=o(v)$. Send $\eta$ to zero after $n$.

To recall the parity, each product over sixteen pairs in a comparison is positive. The root-root term and two root-companion terms multiply to one. The twelve pairs involving bottom slots have product one by the flips. Thus each of the other three companions must have the same two cross signs against $c_{00}$. They are both negative by the double-positive bound and negligible coincidences. At $T_y c_{00}$ the four companion signs then have product $-1$ although the four approximations force $+1$. This contradicts (3)–(4) since
$$
              [24(1+1/\theta)^2+4]\sigma_1<8\zeta^4.               \tag{5}
$$
The same separation on weighted positions follows by the thinning of power mask removal §2.

## 4. A mass-weighted prediction tail

Use the law of [uniform tip power §3](uniform-tip-power.md) and its notation $q(z)=\min(\theta(z),1-\theta(z))$ for uncertainty at a fresh uniform coordinate. For every fixed $0<\lambda\le1/100$ we claim
$$
                        \Pr[q(z)\le\lambda]\le21\lambda+o(1).      \tag{6}
$$
The almost-positive set has mean size at most $2\lambda/(1-\lambda)^2+o(1)$ in normalized units by the first two-draw argument there. For the almost-negative set, write $D$ for its mean fraction. With the notation of the second argument, $b_y$ is the pushed mass, $d_y$ the test fraction and $a_y$ the positive integral in the pushed comparison. Thus
$$
       \mathbb E b_y=1/2+o(1),\qquad \mathbb E b_y d_y=D/4+o(1),
       \qquad \mathbb E(b_y d_y-a_y)\le\lambda D+o(1).
$$
Retain $b_y\ge\eta$ at fixed $\eta>0$. The two-draw inequality, weighted by $1/b_y$ on this event, gives
$$
       \mathbb E 1_{b_y\ge\eta}a_y^2/b_y
                  \le 2\mathbb E (b_y d_y-a_y)+o_\eta(1).
$$
Indeed the unweighted charge from one missing opposite cell is at most $b_y(b_y d_y-a_y)$ by dropping the other activation and integrating the other draw. The collision and double-positive errors cost at most $1/\eta$ times their original vanishing bound. The square on the left comes from Jensen in the second fresh label conditional on the parameter and $y$. Apply weighted Cauchy with $\mathbb E b_y$ and restore the omitted part of $\mathbb E a_y$ at cost at most $\eta$. After sending $\eta\downarrow0$ we obtain
$$
                   (1/4-\lambda)^2D^2\le\lambda D+o(1).
$$
Together the two coefficients sum to less than $21$ throughout the indicated range, proving (6).

## 5. Product calculation

Use either the normalized low-multiplicity list in uniform tip power §2.3 or the normalized retained law in power mask removal §3. Write $\mu$ for the actual marginal on the input vertex $a$ and take
$$
 \pi=.99\mu+.01\,{\rm Unif},\quad
 m=\lfloor(7/5)\log v\rfloor,\quad
 \lambda_0=2^{-35},\quad t=9\cdot10^{-12}.
$$
For each of the $m$ probes use $b_j=(X_j-\nu_j)/(2\max(q_j,\lambda_0))$ as in those proofs, with conditional means under $\pi$. The number of histories is at most $v^{(7/5)\log 2}\le v^{.98}$. Discard histories of $\pi$-mass below $v^{-.99}$, so (6) applies after averaging the remaining conditional laws, as in uniform tip power §4. In the actual law
$$
          \Pr[q_j<\lambda_0]\le22\lambda_0+o(1),
             \qquad \mathbb E b_j^2\le560
$$
for large orders. For the latter bound, under $\pi$ the conditional variance is at most $1/\max(q_j,\lambda_0)$. Integrate its tail bound using (6) from $100$ to $1/\lambda_0$, and dominate the actual law by $1/.99$ times $\pi$. The limsup is at most
$$
        \frac{100+21\log(1/(100\lambda_0))}{.99}<560.
$$
This use of limsup under the integral is valid by boundedness on a fixed interval. Uniformity over probe indices follows by testing any sequence of indices.

Use (5)'s separation in the same signed baseline comparison as before. In either application we have
$$
       \mathbb E b_jY_j\ge2(\sigma_1-22\lambda_0)-o(1)
                                \ge 103\cdot10^{-10}
$$
for large orders. Since $t/\lambda_0<1/2$, the product of $1+t b_jY_j$ has expectation at least
$$
       \exp\big[m t(103\cdot10^{-10}-560t)\big],\qquad
       (7/5)t(103\cdot10^{-10}-560t)>\gamma_1 .                    \tag{7}
$$
It still has integral one under the prior at fixed terminal data. Domination of uniform measure now costs $100$. With the stated multiplicity or density cutoff this gives an upper bound $O(v^{\gamma_1})$, contradicting (7). The rest of both proofs applies by slow diagonalization. For (1) use $2^{-64}<(1-2^{-64})\gamma_1$.

## 6. Finite accounting

[DATA] [Exact checks](code/check_codex_relative_activation.py) passed for the displayed rational constants, 405 root inequalities on 90 tables (1,464 fractional weights), and 600 pushed laws with collisions and double positives retained. The small tables use thresholds adjusted to their activation probabilities. They test the counting inequalities separately from the limiting parity argument.

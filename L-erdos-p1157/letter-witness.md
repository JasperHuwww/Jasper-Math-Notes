# Summing inverse distances for a real fourth entry

[PROOF, provisional hand proof] This is a quantitative refinement of the parallel [shared pin §§1–4](ramsey/shared-pin.md). It retains a distribution of distances at one key and sums the prefix costs before taking any cutoff in distance. The result gives a sufficient criterion for a fourth **actual** entry at any fixed positive density. It is separate from the guaranteed three-owner supply in [letter pages](letter-pages.md).

**Update, 2027-01-01.** [Common answers §§2–5](word-mass-witness.md) improves the entropy coefficient in (2) and (3) by four using the Round 8 one-sided charge. It also gives information tests on nonuniform row laws. The formulas below record the earlier estimates.

## 1. Sampling and scales

Use the raw matrices $A=A_1$ on $X$ and $B=A_1$ on $Y$ of letter pages. Write $m_X=\sum A/n$, $m_Y=\sum B/n$, $r_X=\sum A^2$, $r_Y=\sum B^2$ with entrywise sums. On a nonempty table $m_X,m_Y\ge d^8$. Use the sign $f=2F-1$ on $XY$. The **probability** query law here is $B(y,t)/(n m_Y)$ and the row answer is $f(x,y)f(x,t)$. Write $D(x,x')$ for disagreement probability, with no dummy query. In particular
$$
     \eta=\frac{m_Y}{n}\sum_{x,s} A(x,s)D(x,s)
$$
is the raw negative four-corner mass in [transported fourth §1](transported-fourth.md).

Take a uniform $Y$ key $E$ and uniform $s\in X$ and let $z=P_Es$ be the endpoint of the three-step path, discarding undefined cases. Put $p=\Pr(P_Es\text{ defined})$. At fixed $E,s,z$ assign masses
$$
      v_y=\lambda_E(y)H(y,z),\qquad (x_y,y,z)\in T
                                  \quad(v_y>0).
$$
Use zeros for the entire vector at undefined paths. Denote the one-draw measure by $\pi$ and take $y,t$ with product mass $v_yv_t$ to form $\Pi$. The total masses satisfy
$$
 M_1=\mathbb E\sum_y v_y=m_X,\quad
 M_2=\mathbb E(\sum_y v_y)^2\ge m_X^2/p.
$$
Indeed the projection of $\pi$ to $(x_y,s)$ is $A/n$. To check, write the seven entries on an open path and a closed page as
$$
 (s,a,u),(j,b,u),(j,c,z),
 (i,a,v),(l,b,v),(l,c,w),(i,y,w).
$$
At $X$ key $(i,l,j)$ we have the closed path $a,v,b,u$ with output $s$, and open path $y,w,c,z$. Its closing output is $x_y$. This reversible reading preserves repetitions. The second assertion follows by Cauchy over the defined paths. At fixed $E,z$ at most one $s$ is possible. At fixed $x_y,y$ the value $z$ is determined. Therefore each of $(x_y,y,t),(x_t,y,t),(z,y,t)$ under $\Pi$ has mass at most $B(y,t)/n^2$ pointwise. These are the projections needed from shared pin.

Let $H_*$ count the two positive crosses on the support of $(z,y,t)$ in $\Pi$, with weights $B(y,t)/n^2$, repetitions included. If $Q_*$ is the **unweighted ordered count of distinct-arm hits** on this support,
$$
               H_*\le K/n+\sqrt{r_Y Q_*/n^3}.                      \tag{1}
$$
Indeed the diagonal costs at most $\operatorname{tr} B/n$, and at most $n$ copies of any pair are used. Each distinct hit has $B(y,t)>0$, $(A^2)(x_y,x_t)>0$ and gives a four-set on at most seven vertices. The number of descriptions of any four-set is bounded by an absolute constant.

## 2. A prefix inequality

Fix $0<a\le1$. For any collection of restrictions $\mathcal R_j$ on $(x_y,s)$, $0\le j<l$, set
$$
  \rho_j=\int_{\pi} 1_{\mathcal R_j}(1-D(x_y,s))^j .
$$
Let $H_j$ be $H_*$ further restricted to pairs admitting a common realization with both $(x_y,s),(x_t,s)$ in $\mathcal R_j$. Then
$$
   \boxed{\quad
   \sum_{j<l}\left(\frac{(\rho_j-\sqrt{a r_X})_+^2}{p}
                      -2H_j\right)_+
                   \le 2m_Y\big(\log_2(1/a)+4\big).\quad}          \tag{2}
$$
The $p$ denominator and the one budget for all lengths are useful for a distance distribution with several scales.

Draw a library of $j$ independent queries. Keep a single draw at the pin if it passes $\mathcal R_j$ and $x_y,s$ have the same answer word of frequency at least $a$ on uniform $X$. The expected mass is at least $(\rho_j-\sqrt{a r_X})_+$ by the first projection and at most $a n^2$ ordered pairs inside common lighter words. Take the same test on the second draw. Conditional on $E,s$ and the library, the two weights multiply. Cauchy on the defined paths gives the first term inside the positive part of (2) as a lower bound for retained mass.

Choose one uniform representative $w$ of every word, with the same choice at all occurrences. Predict at $y,t$ by $f(w,y)f(w,t)$ using the word of $s$. Conditional on $E,s$ and all the choices, this answer is positive on at least half the retained mass by summing the squares of the two sign-class masses. Since both actual row answers are the two crosses, the positive predictions cost at most $H_j+2m_Y e_j$, where $e_j$ denotes the mean prediction error on heavy words for a uniform row and an independent fresh query. Indeed at each actual row the representative is the one for that row, so we may drop the other restrictions using the two row projections.

For a word whose next query splits it in proportions $t,1-t$, its representative error is $2t(1-t)$. The expected increment of negative log frequency clipped at **four** bits is at least $4t(1-t)$. When $1/16\le t\le15/16$ this is the binary entropy inequality of [letter entropy §2](letter-entropy.md). Otherwise just take the smaller branch with clipped contribution four times its probability. Along every input the clipped increments at heavy parents sum to at most $\log_2(1/a)+4$, by telescoping before the last heavy parent. It follows that $4\sum e_j\le2(\log_2(1/a)+4)$, proving (2) even with the positive parts.

## 3. A truncated reciprocal moment

Let $(X_i,S_i)$ for $i=1,2$ be independent with law $A/(n m_X)$ and let $D_i=D(X_i,S_i)$. For any integer $l\ge1$ put
$$
          G_l(u)=\sum_{j<l}(1-u)^j,\qquad 0\le u\le1.
$$
Take all restrictions full in (2), and put $a=((1+r_X)l^2)^{-1}$. Removing the cutoff inside each square costs at most $2m_X/l$. Since $1-(1-D_1)(1-D_2)\le D_1+D_2$, we obtain
$$
 \frac{m_X^2}{p}\mathbb E G_l(D_1+D_2-D_1D_2)
 \le 2l H_*+2m_Y(\log_2((1+r_X)l^2)+4)+2m_X/p .                  \tag{3}
$$
The kernel on the left is comparable to $\min(l,1/(D_1+D_2))$, including the value $l$ at two zeros. For example $G_l(u)\ge(1-e^{-1})\min(l,1/u)$ by the geometric sum and $1-u\le e^{-u}$. This controls the cumulative contribution of close pairs rather than only the maximum over one distance scale. In particular, if $d$ is bounded below and $lH_*=O(1)$, the sum of $2^j\Pr(D_1\le 2^{-j})^2$ over $0\le j\le\lfloor\log_2 l\rfloor$ is $O_d(1+\log((1+r_X)l^2))$. For the last implication sum the geometric weights until $2^j\max(D_1,D_2)>1$.

## 4. A coefficient for the raw test

On any sequence with $d$ bounded below, $r_X\to\infty$ and $H_*\to0$, we have
$$
         \boxed{\quad \liminf
              \frac{4p\,\eta\,\log_2 r_X}{m_X^3}\ge1 .\quad}        \tag{4}
$$
In fact let $L=\log_2 r_X$ and take $l=\lfloor C L\rfloor$ in (3). On any subsequence where $\eta L$ stays bounded, pass to limits $b$ of $\eta L$, $m$ of $m_X$, $m'$ of $m_Y$, and $p_0$ of $p$. All but possibly $b$ are positive. Jensen gives $\mathbb E(1-D_1)^j\ge (1-\eta/(m_Xm_Y))^j$. Dividing (3) by $L$ yields
$$
         (m^2/p_0)\int_0^C\exp(-2b t/(mm'))\,dt\le2m'.
$$
Take $C\to\infty$ to obtain $b\ge m^3/(4p_0)$.

In particular under $K=o(n)$, if the quotient in (4) stays below one by a fixed margin, then $Q_*=\Omega(n^3/r_Y)$ by (1). When $r_X$ is bounded, $\eta=o(1)$ suffices by fixing a large $l$ in (3) and letting $l$ increase after the sequence limit. In the half-density regime with $S_0+w=o(1)$, [letter pages §3](letter-pages.md) gives $p\to1/8$ and $m_X\to1/256$, hence the necessary lower bound is $\eta\log_2 r_X\ge2^{-23}-o(1)$ for vanishing $H_*$ and growing $r_X$. This is a sufficient test under observable hypotheses. We have no general upper estimate at this scale and no sharpness claim for the coefficient in (4).

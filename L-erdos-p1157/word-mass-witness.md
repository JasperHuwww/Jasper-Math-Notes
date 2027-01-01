# Reweighting common answers at a physical matching

[PROOF, provisional hand proof] The one-sided charge and the first two criteria below are due to the [Round 8 report, §§1–2](literature/round8/04-actual-witnesses.md). This is a local verification on the raw table. Sections 4–5 use a further change of measure on each **whole prefix cell**. It improves the unconditional information coefficient without any degree regularity.

## 1. The pin and the two independent laws

Use the notation and reversible seven slots of [letter witness §1](letter-witness.md), from [shared pin §1](ramsey/shared-pin.md). On a partial Latin table of order $n$ and density $d>0$, set $f(x,y)=2F(x,y)-1$ with $F$ the occupied $XY$ projection. Use the same raw page matrices $A,B$ on $X,Y$. Write
$$
 M=m_X,\quad m'=m_Y,\quad P=A/(nM),\quad Q=B/(nm'),\quad
 \lambda=P_X=P_S,\quad U(x)=1/n .
$$
Here $M,m'\in[d^8,1]$ and both laws are symmetric. A query $(y,t)$ reads $f(x,y)f(x,t)$ on row $x$. Let $D(x,s)$ be the chance of disagreement under $Q$, $d_0=\mathbb E_P D$ and $\eta=Mm'd_0$. Write $I=I_P(X;S)$ in bits and $r_X=\sum A^2$, $r_Y=\sum B^2$ entrywise.

At a uniform key $E$ on $Y$ and independent uniform $s$ use the event that the three-step path to $z=P_Es$ exists, of probability $p$. At this pin assign weights $v_y=\mu_E(y)H(y,z)$ to actual $(x_y,y,z)$, where $\mu_E$ is the raw page subprobability and $H$ is the occupied $YZ$ projection. Use zero off the event. In particular $0\le\sum v_y\le1$. Keep the **same pin** in the measures $\pi$ of one draw and $\Pi$ of two draws with weights $v_y$ and $v_yv_t$ respectively. The exact projections used here are
$$
 \pi_{x_y,s}=MP,\qquad
 \Pi_{x_y,y,t},\quad\Pi_{x_t,t,y},\quad\Pi_{z,y,t}\ \le\ m' U\otimes Q.       \tag{1}
$$
Use the uniform law on the relevant output part in each bound. In the first identity read the four slots for $y$ and the three slots from $s$ as the two pages of the row key with the actual closing slot $(x_y,y,z)$. In each upper estimate at fixed $E$ there is at most one $s$, since $x_y,y$ or $x_t,t$ determine $z$ and the path is injective. For any row set $C$,
$$
 M\lambda(C)\le p_C:=\Pr(\text{active pin},s\in C)\le U(C).
$$

Use $H_*$ for the mass of records $(z,y,t)$ on the support of $\Pi$ with **both** crosses occupied, charging $B(y,t)/n^2$ once per record, including repeats. Thus
$$
 H_*\le \operatorname{tr} B/n+\sqrt{r_Y Q_*/n^3},\qquad \operatorname{tr} B\le K. \tag{2}
$$
Here $Q_*$ counts ordered distinct-arm hits in this support and $K$ is the ordinary ordered cube count divided by $n^4$. For (2) use at most $n$ pivots per ordered pair. Each distinct hit yields four distinct entries on at most seven letters with bounded description multiplicity.

## 2. A one-sided prediction charge

Take a library of independent $Q$ queries, independent of all pins. For fixed first $j$ queries write $C$ for an answer cell on rows. Keep only draws with $s,x_y$ in the same cell, allowing any further single-draw restriction or thinning. Let $R_C$ be the resulting two-draw mass in $C$, and $m_C$ its single-draw mass. Thus $R_C\ge m_C^2/p_C$ by Cauchy, with zero terms omitted. Let $H_C$ be the actual two-draw mass of hits retained there. Then $\sum H_C\le H_*$.

For an independent next query let $t_C$ be the positive answer proportion for uniform rows in $C$. We have
$$
 R_C\ \le\ 2H_C+2m'U(C)\,\mathbb E_Q t_C(1-t_C).                         \tag{3}
$$
Choose one uniform representative of $C$, shared across the pin experiment. For each fixed representative the two masses split by its signs on the columns, so at least half the retained square has positive prediction. Outside actual hits, a positive prediction fails on at least one of the two arms. The first-arm failure requires $F(x_y,y)=1,F(x_y,t)=0$ **in this order**. Drop the restrictions except $x_y\in C$ and use (1). Its expected price is at most
$$
 m'\mathbb E_Q t_C\sum_{x\in C} U(x)1_{\{F(x,y)=1,F(x,t)=0\}}.
$$
Now and only now interchange $y,t$. The independent $Q$ and $t_C$ are unchanged and the two ordered indicators sum to the negative answer indicator. Hence the price is at most $m'U(C)\mathbb E_Q t_C(1-t_C)/2$. The other arm has the same upper bound. This proves (3) without interchanging an occupied arm and its cross in the pin law.

The same proof with any representative law $\nu$ conditional on $C$ replaces $U(C),t_C$ by $c\nu(C)$ and the $\nu$-proportion if the single-draw thinning is at most $\min(1,cn\nu(x_y))$. Keep the weight on the failing arm and bound the other by one. Zero $\nu$ cells then have zero retained mass.

## 3. Two consequences of (3)

First restrict to cells of uniform mass at least $a>0$. For any row-pair restrictions $\mathcal R_j$ use $\rho_j=M\mathbb E_P 1_{\mathcal R_j}(1-D)^j$ and $H_j$ as in [letter witness §2](letter-witness.md). Cauchy over at most $a n^2$ pairs in smaller cells loses at most $\sqrt{a r_X}$ in mean single-draw mass. Cauchy on active pins and (3) give
$$
 \sum_{j<l}\left(\frac{(\rho_j-\sqrt{a r_X})_+^2}{p}-2H_j\right)_+
             \le\frac{m'}2\big(\log_2(1/a)+4\big).                    \tag{4}
$$
Indeed the entropy paid at each split dominates $4t_C(1-t_C)$ even clipping each log increment at four bits. This is the binary entropy inequality of [letter entropy §2](letter-entropy.md) when both branches have probability at least $1/16$, and otherwise follows from the smaller branch alone. The cumulative cost on a row before the final heavy parent telescopes, and that last step costs at most four. Each prefix estimate has a nonnegative budget, allowing the positive parts.

Taking $a=((1+r_X)l^2)^{-1}$ and $D_1,D_2$ independent copies under $P$ yields
$$
 \frac{M^2}p\sum_{j<l}\mathbb E ((1-D_1)(1-D_2))^j
 \le 2l H_*+\frac{m'}2(\log_2((1+r_X)l^2)+4)+2M/p .
$$
The last term restores at most $1/l$ inside each square. Thus for $d$ bounded below, $H_*\to0$, $r_X\to\infty$,
$$
                   \liminf p\eta\log_2(r_X)/M^3\ge1.                \tag{5}
$$
Put $L=\log_2 r_X$ and $l=\lfloor CL\rfloor$. On a subsequence with bounded $\eta L$ take limits of the masses and $\eta L\to b$. Jensen on each copy and division by $L$ give in limiting notation $(M^2/p)\int_0^C\exp(-2bt/(Mm'))\,dt\le m'/2$. Send $C$ to infinity. At half density with $S_0+w=o(1)$ the limits $p\to1/8$, $M\to1/256$ give $\liminf\eta\log_2 r_X\ge2^{-21}$.

Second, use $\nu=\lambda$, $w(x)=\min(1,cn\lambda(x))$, $\sigma=\mathbb E_\lambda w$ and all words. Denote by $h_2$ binary entropy in bits. Then
$$
 \frac{M^2}p\sum_{j<l}(\mathbb E_P w(X)(1-D)^j)^2
 \le 2l H_*+\frac{c m'}2 (I+l h_2(d_0)).                              \tag{6}
$$
Indeed the entropy of the length-$l$ answer of $X$ given the whole library is at most $I$ plus the entropy conditional also on $S$, by data processing. The word of $S$ and the disagreement vector recover the word of $X$. Subadditivity bounds this last cost by $l h_2(d_0)$. Take the chain rule in prefix order. For fixed $c>0$, $I\to\infty$, $d$ bounded below and $H_*\to0$ we obtain
$$
              \liminf c p\eta I/(\sigma^3 M^3)\ge1.                 \tag{7}
$$
Apply the same limit as in (5) with $L=I$ and Jensen on $wP/\sigma$, whose mean distance is at most $d_0/\sigma$. Here $\sigma$ is bounded below since $n\lambda\ge1/2$ on at least half of $\lambda$ by mass. At $c=1$, $\sigma\ge3/4$ by $a(1-a)_+\le1/4$, giving $27/64$ for the coefficient of $p\eta I/M^3$. If $\lambda$ approaches uniform in total variation the coefficient is one.

## 4. Changing measure on a whole answer cell

Here we keep every draw with matching prefix, without individual thinning. At a fixed prefix use the weight $w_C=\lambda(C)/U(C)$ in (3). It lies in $[0,1/M]$. With $\rho=\sum m_C$ at this library, we claim
$$
 \sum_C w_C R_C\ge\frac{\rho^3}{M(p-M+\rho)}.                         \tag{8}
$$
In fact $m_C\le M\lambda(C)$, since the one-draw marginal of $s$ is $M\lambda$. By Hölder applied to three nonnegative lists,
$$
 \rho^3\le\left(\sum_C w_C m_C^2/p_C\right)
           \left(\sum_C U(C)\right)
           \left(\sum_C m_C p_C/\lambda(C)\right).
$$
The last sum is at most $M\rho+M(p-M)$ by writing $p_C=M\lambda(C)+(p_C-M\lambda(C))$. This proves (8), using the continuous value zero at $\rho=0$. The right side increases convexly in $\rho\ge0$, as is seen by differentiating $x^3/(a+x)$ for $a\ge0$. Use Jensen over the prefix library with $\mathbb E\rho=M\mathbb E_P(1-D)^j$.

The entropy expense after this change is still controlled by the original $I$. Indeed write $u_C$ for the split proportion under $\lambda$ and $t_C$ for the uniform proportion, on the **same** next query. Use
$$
 t_C(1-t_C)\le u_C(1-u_C)+|t_C-u_C|.
$$
With $\mathcal L$ the whole independent library, $W$ the answer word, and relative entropies in bits, the chain rule gives
$$
 \sum_{j<l}\mathbb E\sum_C\lambda(C)\,\mathrm{KL}_2(u_C\Vert t_C)
 =\mathbb E_\mathcal L \mathrm{KL}_2(\lambda_{W|\mathcal L}\Vert U_{W|\mathcal L})
 \le\mathrm{KL}_2(\lambda\Vert U)\le\log_2(1/M).
$$
The left uses Bernoulli laws and ignores zero $\lambda$ cells. The first inequality is grouping rows by word, the last follows from $M\lambda\le U$. The second derivative in the first argument of Bernoulli relative entropy in nats is at least four, so Cauchy bounds the summed absolute errors by $\sqrt{l(\ln 2)\log_2(1/M)/2}$. The first summand uses the entropy budget of (6).

Consequently with $\kappa=M/p$, $b_j=\mathbb E_P(1-D)^j$, we have at every $l\ge1$
$$
 \boxed{\quad
 \frac{M^2}{p}\sum_{j<l}\frac{b_j^3}{1-\kappa+\kappa b_j}
 \le \frac{2lH_*}{M}
 +\frac{m'}2\big(I+l h_2(d_0)\big)
 +2m'\sqrt{\frac{l\ln(1/M)}2}.\quad}                              \tag{9}
$$
The actual hit term uses $\sum w_C H_C\le H_*/M$ separately at each length. In particular no positive true hit is discounted by the swap argument.

## 5. The information criterion on nonuniform marginals

Suppose $d$ stays bounded below and $H_*\to0$. Then along $I\to\infty$,
$$
 \boxed{\quad\liminf\left(\frac{p\eta I}{M^3}-\Phi(M/p)\right)\ge0,
 \qquad
 \Phi(\kappa)=2\int_0^1\frac{t^2\,dt}{1-\kappa+\kappa t}
            \ge \frac23+\frac{\kappa}{6}.\quad}                    \tag{10}
$$
Indeed take a subsequence with bounded $\eta I$, passing to limits of all masses and $\eta I\to b$. Put $l=\lfloor CI\rfloor$ in (9) and use $b_j\ge(1-d_0)^j$. After division by $I$ the square-root cost vanishes and $h_2(d_0)\to0$. The limiting inequality in the same notation is
$$
 \frac{M^2}p \int_0^C\frac{\exp(-3bt/(Mm'))}
 {1-\kappa+\kappa\exp(-bt/(Mm'))}\,dt\le m'/2 .
$$
Letting $C$ increase excludes $b=0$. Substitute $u=\exp(-bt/(Mm'))$ to get (10). The integrand in $\Phi$ increases with $\kappa$ and is dominated by $2t$ including at $\kappa=1$. The lower bound follows from $1/(1-x)\ge1+x$. In particular this gives more than $2/3$ at every fixed positive density, and the coefficient tends to one as $\kappa\to1$. Use also (7) for any fixed $c$ when that is better.

In the same density regime, if $I$ is bounded and $\eta=o(1)$, fixed large $l$ in (6) rules out $H_*\to0$. For bounded $r_X$ one can also use $I\le\log_2(r_X/M^2)$, by the entropy bound against the uniform product and Jensen. Thus with $K=o(n)$ each of the following suffices for $Q_*=\Omega(n^3/r_Y)$, and for that order of actual unordered four-sets using at most seven letters:

* $r_X\to\infty$ and a fixed gap below one in (5).
* $I\to\infty$ and a fixed gap below the corresponding coefficient in (7) or (10).
* $I=O(1)$ and $\eta=o(1)$.

Otherwise a subsequence with $Q_* r_Y/n^3\to0$ contradicts the preceding estimates via (2). The projections and the lower bounds do not give a general upper bound on the tested quantity. The distinction between the physical pins and the independent queries remains essential.

## 6. Finite checks

[Raw pin test](code/check_codex_word_mass.py) reconstructs the two page Grams independently. On 925 partial tables of orders 2 through 11 it checks 202,572 nonzero upper projection entries in (1), 7,074 cell charges (3), and 3,606 weighted bounds (8), in integer or rational arithmetic. The unthinned small examples had nonpositive $R_C-2H_C$, so the checker also restricts to three supported arms at a pin with no reciprocal pair, thinning each to one unit. This gives 482 positive tests of (3) over 18,944 retained pin occurrences, repetitions across libraries included. These checks cover finite steps only.

## 7. A single filtered draw at half density

Here we impose a **stronger hypothesis** than vanishing actual hits. Use $S_0(Y)$ for the raw one-shift success on $Y$ from [transported degree §1](transported-degree.md) and $S_0$ for the maximum over the three choices. Put
$$
   r=1-1/\sqrt2,\qquad
   \psi(t)=\begin{cases}
     t^2&0\le t\le r,\\
     2rt-r^2&r\le t\le1,
   \end{cases}
 \quad C_* = 8\int_0^1\frac{\psi(t)}t\,dt
      =8\left(\frac{r^2}{2}+2r(1-r)+r^2\ln r\right)>2.814 .
$$
If $\Delta=(1/2-d)_+=o(1)$ and $S_0=o(1)$, then, on any two designated distinct axes,
$$
          \liminf \eta\, I\ge 2^{-21} C_* .                       \tag{11}
$$
If also $r_X\to\infty$, this remains true with $\log_2 r_X$ in place of $I$ since $I\le\log_2(r_X/M^2)$ and on any putative countersequence with bounded product we have $\eta=o(1)$. We treat diverging $I$ first. The bounded-information case follows in §8 by showing that $\eta$ then approaches its maximum and $I$ is at least one bit up to $o(1)$.

To prove (11), take the $c=1$ thinning in (6) on the first draw alone. Let $V=\sum v_y$ at a pin and let $U_j$ denote the total mass retained after thinning the first draw and requiring its row to have the answer word of $s$. We do **not** screen the second draw. For a fixed representative of this word split $U_j=u_++u_-$ and $V=v_++v_-$ by the sign on the sampled column. Since $0\le u_\pm\le v_\pm$ the positive prediction mass satisfies
$$
             u_+v_++u_-v_- \ \ge\ V^2\psi(U_j/V).                   \tag{12}
$$
Use zero when $V=0$. To verify it normalize $V=1$, put $t=U_j$, let $b\le t/2$ be the smaller retained mass and assign all unretained mass to this sign to minimize the left side. This gives
$$
             b^2+(t-b)^2+b(1-t)=t^2+(1-3t)b+2b^2.
$$
The minimum is $t^2$ up to $1/3$ and $t^2-(3t-1)^2/8$ thereafter. The latter is concave, and the tangent to the first piece at $r$ passes through $(1,1/2)$. This proves (12) with an increasing convex function of Lipschitz constant below one.

At a positive prediction charge just the first arm. Its actual positive cross has total mass bounded by
$$
   \sum_{(x,y,z)\in T,t}\frac{B(y,t)}{n^2}F(x,t)H(t,z)=S_0(Y)
$$
by (1) with the $z$ projection. This includes all repeats. A false positive on the first arm costs the single ordered charge in §2, because the representative used by $s$ is the representative for $x_y$. We need no comparison of words at $x_t$. The entropy chain at (6) therefore gives
$$
     \sum_{j<l}\mathbb E V^2\psi(U_j/V)
        \le l S_0(Y)+\frac{m'}8\big(I+l h_2(d_0)\big).               \tag{13}
$$
Expectations include the independent library. In contrast with (6), the right side uses a single positive cross, which does not certify a fourth entry.

For the half-density limits [letter pages §3](letter-pages.md) and [transported degree §3](transported-degree.md) give
$$
 p\to1/8,\quad M,m'\to1/256,\quad
      \|\lambda-U\|_{\rm TV}=o(1),\qquad
      \mathbb E |V-(M/p)1_{\rm active}|=o(1).
$$
Indeed in the $X$ page notation the row sums of $A$ are $n\mathbb E_D b_D\lambda_D(x)$. Replacing $b_D$ by $1/16$ costs $o(1)$ in mean absolute error, and $a_x\to 1/16$ in mean absolute error. At the $Y$ pin the signed degree of $\mu_E$ against $H(\cdot,z)-1/2$ is small in mean square on uniform $E,z$ by transported degree (2). The active $(E,z)$ law is dominated by that uniform law, and $\sum\mu_E\to1/16$ in mean. These facts give the stated estimates.

On active pins replace $V$ by $M/p$ in (12), capping $U_j$ there as necessary. The mean error is $o(1)$ uniformly in $j$, by the Lipschitz bound and concentration just proved. The same cap changes the first moment by $o(1)$. Since $\sigma=1-o(1)$, Jensen gives
$$
   \mathbb E V^2\psi(U_j/V)
       \ge (M^2/p)\psi((1-d_0)^j)-o(1).
$$
Here $\mathbb E U_j=M\mathbb E_P w(X)(1-D)^j\ge M((1-d_0)^j-1+\sigma)$, so there is no need to exponentiate a rounding error.

On a subsequence with $I\to\infty$ and $\eta I\to b<\infty$, take $l=\lfloor CI\rfloor$ in (13). Dividing by $I$ gives in limiting notation
$$
       \frac{M^2}p\int_0^C\psi\big(\exp(-bt/(Mm'))\big)\,dt\le m'/8 .
$$
Sending $C$ to infinity excludes $b=0$ and gives $pb/M^3\ge C_*$. This proves the claimed coefficient. Restricting the second draw as well would replace $\psi(t)$ by $t^2/2$ and $C_*$ by two.

## 8. Bounded information at half density

Retain $\Delta+S_0=o(1)$. On the uniform row-pair space introduce
$$
      J(x,s)=1-2D(x,s)
          =\frac1{m'}\mathbb E_E
            \left(\sum_y\mu_E(y)f(x,y)f(s,y)\right)^2 .
$$
Thus $0\le J\le1$ pointwise. With $w$ the maximum mean absolute line error from half, one has
$$
 \mathbb E_{U\otimes U} J\le \frac4{m'}\sqrt{S_0(Y)+w}.              \tag{14}
$$
Indeed expand the square to get the $\mu_E(y)\mu_E(t)$-weighted sum of squared uniform inner products of columns $f_y,f_t$. Put
$$
    R_E=\sup_{|a_y|\le1}\left\|\sum_y a_y\mu_E(y)f_y\right\|_{L^2(U)}.
$$
For each fixed $t$ the weighted sum over $y$ of **absolute** inner products is at most $R_E$ by choosing their signs. This dominates the squared sum. For any $0\le\rho\le\mu_E$, [transported degree (2)](transported-degree.md) on $\rho$ gives
$$
     \left\|\sum_y\rho(y) f_y\right\|_2^2
       \le 4\left(S_Y(\mu_E)+\sum_y\mu_E(y)|d_y-1/2|\right).
$$
Split signed weights into two such terms and use $\mathbb E_E\mu_E(y)\le1/n$ to get (14).

Since $\lambda\le U/M$, relative entropy in bits of $P$ against $U\otimes U$ is at most $I+2\log_2(1/M)$. In particular with $a=\mathbb E_{U\otimes U}J$ and $0<a<t<1$ we have
$$
    \mathbb E_P J\le t+\frac{I+2\log_2(1/M)+1}{\log_2(t/a)} .         \tag{15}
$$
Use Markov under the uniform law and group the divergence according to the event $J>t$, losing at most one bit. This proves $\mathbb E_P J=o(1)$ for bounded $I$, so $\eta=Mm'(1-o(1))/2\to2^{-17}$.

Finally define
$$
   T_0(x,s)=n^{-1}\sum_{y,z}T(x,y,z)F(s,y)G(s,z).
$$
Under $P$ this has expectation $S_0(X)/M=o(1)$. Under $U\otimes U$ its mean tends to $1/8$ by the triangle count of the three shadows, all cut-close to $1/2$ by [letter pages §3](letter-pages.md). Moreover $T_0\le n^{-1}\sum_y F(x,y)F(s,y)=1/4+o(1)$ outside $o(n^2)$ pairs. The codegree assertion follows by taking the first two moments, counting the two-edge path and the four-cycle by cut telescoping. Thus for a sufficiently slowly declining $\epsilon_n>0$ the event $T_0\le\epsilon_n$ has $P$-probability tending to one and uniform probability at most $1/2+o(1)$. Its $\lambda\otimes\lambda$ probability obeys the same upper bound by §7. Grouping relative entropy on this event gives $I\ge1-o(1)$. The product on bounded-information subsequences therefore has lower limit at least $2^{-17}$, which exceeds (11). No separate claim that $I$ must diverge follows.

The [same finite check](code/check_codex_word_mass.py) tests (12) in 58,904 integer splits through total mass 32. It also recomputes the charged prediction failures when only the first draw is screened with the actual $\lambda$-thinning. There are 2,148 strictly positive single-arm costs. No limit statement is verified by these finite examples.

# Quarter deletion forces a positive score covariance if the power conclusion fails

[JOINT PROOF, provisional hand proof] The starting question is [round 3 structural bridges §3](../literature/round3/structural-bridges.md), which asks about the score and the ordered label bias of the canonical excess. We keep part of the monochrome excess in [joint profiles (5)](joint-profiles.md) and pay for the order bias by the paired label estimate there. This gives a sufficient condition on the **score alone**, relative to the actual mean without a monochrome assumption. The score hypothesis is open.

## 1. Statement

Use the half regime, $N=o(n^3)$ and $K_+^Y=o(1)$ as in [vertex signs §1](vertex-signs.md). Use uniform probability on all $M_0$ missing-tip occurrences, original multiplicity $m$, score $Q=Q_Y$, $v_*=n/(1+N/n^2)$ and $\bar Q=\mathbb E Q$. Write $\epsilon=\bar Q-1/3\ge-o(1)$. For any $0\le D\le1$ let $e=\mathbb E D$, $R=1-D$, $p=1-e$, $m_R$ its remaining multiplicity and $\theta=\mathbb E R\log^+m_R/\log v_*$. All covariances below use the original occurrence law.

For explicit $A>.1548127$, $L<.2190074$ in §2 we have
$$
 \boxed{\quad \operatorname{Cov}(D,Q)
    \ge A-(L+1/3)e+(.27-e)\epsilon
                  -2.867\sqrt{p\theta}-o(1).\quad}               \tag{1}
$$
In particular take $D=(1-T/m)_+$ for $T=\lfloor C_0v_*^\gamma\rfloor$ with $C_0>0$ fixed. If $e\le1/4+o(1)$ and $0\le\gamma\le 1/16900$, then
$$
 \boxed{\quad \operatorname{Cov}(D,Q)
   \ge \tfrac14(.06691-3\cdot2.867\sqrt\gamma)+.02\epsilon-o(1).\quad} \tag{2}
$$
Consequently any **one** of the following suffices for positive original excess after arbitrary quarter deletion at the specified exponent. For a conclusion at every fixed multiplier assume the condition for each fixed multiplier, or use the uniform variance test. These are sufficient conditions on a hypothetical sequence.

* At $\gamma=10^{-10}$ the limiting upper excess-weighted score advantage $\mathbb E DQ/e-\bar Q$ is at most $.06682$. Alternatively the limiting upper standard deviation of $\mathbb E[Q\mid m]$ is at most $.03858$.
* At $\gamma=10^{-6}$ the corresponding thresholds are $.05830$ and $.03366$. At $\gamma=1/40000$ they are $.02390$ and $.01380$.
* At $\gamma=1/16900$ even an advantage of at most $.00074$ suffices. In particular a nonpositive advantage suffices, with **no assumption on the label bias of the excess**. At $\gamma=1/160000$ a nonpositive advantage suffices even for deletion of $27\%$.

The conditional score is only used when $e>0$. A subsequence with $e\to0$ already contradicts (1) at these parameters. One may replace the variance of the conditional score by the larger variance of $Q$. The unconditional deletion result without such a hypothesis is [row charge §1](row-charge.md).

## 2. Vertex estimate with some monochrome excess unspent

Take
$$
 z=.17,\quad y=.585,\quad \sigma=32/(4+y)^2-1,\qquad
 \alpha=\sigma(1-z)^2/2,\quad \beta=\sigma-\alpha,\quad
 b=.60-\alpha,\quad W=b+.20 .
$$
Thus $0<\alpha<.18$, $\beta>\alpha$, $W<.621$. Use
$$
 B=.210852,\quad r=.73,\quad A=1/3-Bb-\alpha/2,\qquad
                   L=z\sigma+8y^2/(4+y)^2 .
$$
For each vertex use $D_i,c_i,\epsilon_i$ of vertex signs (2). The $D_i$ are absolute bias means, unrelated to the deletion mask. At every price $0\le w\le W$,
$$
      wD_i-r\epsilon_i
                 \le wB+.41(w-b)_+^2                           \tag{3}
$$
in mean positive excess. Indeed if $c_i\le c_*=(1+\sqrt{73})/36$ then $D_i\le(1+c_*)/6+\epsilon_i\le B+\epsilon_i$. Otherwise set $s=c_i-c_*>0$. Eliminating $D_i$ in vertex signs (2) gives $\epsilon_i\ge.31s+2s^2/3$, as in its §3. Hence the excess over $wB$ is bounded by
$$
       (w/6-.31(r-w))s-\tfrac23(r-w)s^2.
$$
The linear coefficient is negative at $b$ and its positive part is at most $k(w-b)_+$ with $k=(W/6-.31(r-W))/(W-b)$. Completing the square costs at most $3k^2/(8(r-W))<.41$ times $(w-b)_+^2$. All comparisons use bounded coefficients on the original integrated errors.

Use the two row maximizers as in joint profiles §§1–3. With the median deviation $v$ put $u=(v-\alpha)_+$. The moment bounds of [vertex signs (5)](vertex-signs.md) imply
$$
                 \mathbb E(u-b)_+^2\le2(b-\mathbb E u)
$$
on every row. Indeed on $v\ge\alpha$ the square is bounded by $(v-.60)^2$ and below $\alpha$ we have $(v-.60)^2\ge2(\alpha-v)$, since $\alpha\le.18$. Therefore the own row mean is at most $b$ and the transposed column mean at most $1-\alpha$. Their average $w_i$ is at most $W$. Upon averaging over both classes of vertices,
$$
       \langle(w_i-b)_+^2\rangle
                \le\tfrac14\mathbb E(u-b)_+^2
                \le\tfrac12(b-\langle w_i\rangle)
$$
by Jensen on the opposite columns. Since $.41/2<B$, (3) bounds $\langle w_i D_i\rangle$ by $Bb+r\langle\epsilon_i\rangle+o(1)$. Here $\langle\epsilon_i\rangle=\epsilon+o(1)$ by cycle bias §2. This retains a fraction $.27$ of the actual monochrome excess on subtraction.

For clarity the unmodified profile step of joint profiles (2)–(5) gives, with $r_F=\mathbb E F(1-d_{bs})/2$ for either mask,
$$
 \mathbb E R Q\le\langle w_iD_i\rangle+\alpha r_R+\beta r_D
            +e\,8y^2/(4+y)^2+2.867\sqrt{p\theta}+o(1).
$$
It uses the original disagreement profiles and both orientations, with no restriction on the dependence of $D$ on the occurrence. In [joint profiles (9)](joint-profiles.md) the ratio condition holds since $\beta/\alpha=1+2z(2-z)/(1-z)^2$. Hence $\alpha r_R+\beta r_D\le\alpha/2+z\sigma e+o(1)$. Subtract the last two estimates from $\bar Q$ and then subtract $e\bar Q$ to obtain (1).

## 3. From a score condition to arbitrary deletions

At the canonical cap, $\theta\le p(\gamma+o(1))$. If $e\le d+o(1)$ for fixed $d\le.27$ and $2.867\sqrt\gamma<L+1/3$, (1) yields
$$
 \operatorname{Cov}(D,Q)
 \ge M(d,\gamma)+(.27-d)\epsilon-o(1),\qquad
    M(d,\gamma)=A-(L+1/3)d-2.867(1-d)\sqrt\gamma .
$$
Use $4A-L-1/3>.06691$ at $d=1/4$. The score advantage multiplied by $e$ is precisely this covariance. Also $D$ is a function of $m$, so
$$
 \operatorname{Cov}(D,Q)^2\le e(1-e)\operatorname{Var}(\mathbb E[Q\mid m]).
$$
The thresholds in §1 use strict inequalities against $M(d,\gamma)/d$ or $M(d,\gamma)/\sqrt{d(1-d)}$. Thus a contrary subsequence with limiting excess at most $d$ is impossible. The original excess fraction $e=M_0^{-1}\sum(m-T)_+$ has lower limit strictly above $d$. Every deletion of mass at most $d M_0$ leaves at least $(e-d)M_0$ positive excess above $T$. For fractional deletion and a real threshold one can use twice the multiplier before flooring as in row charge §4, assuming the score condition at that multiplier.

The obstruction also applies to whole multiplicity tails. On any subsequence with canonical $e\le d+o(1)$ at exponent $\gamma$, fix $\gamma'>\gamma$ and take $D'=1_{\{m\ge v_*^{\gamma'}\}}$. Then $\mathbb E D'\le e/(1-T/v_*^{\gamma'})\le d+o(1)$ and $\theta'\le(1-\mathbb E D')\gamma'$. The very same lower bound with exponent $\gamma'$ holds for $\operatorname{Cov}(D',Q)$. For example, failure at a quarter and exponent $10^{-10}$ forces **every** fixed threshold exponent in $(10^{-10},10^{-6}]$ to have upper-tail conditional mean at least $.05830$ above the full mean along the failing subsequence in the limit. The actual weighted threshold and the whole-tail event need not have identical laws.

## 4. A separate cycle comparison

The $h/3$ improvement in [round 3 arbitrary deletion §4.1](../literature/round3/arbitrary-deletion.md) and [structural bridges §1](../literature/round3/structural-bridges.md) is valid. In fact in each orientation use the product of the three retention weights on the cycle. At least one of the three agreements holds, so the sum of retained agreements dominates the product. If $H_j$ is the consecutive omission product mean and $J_j$ the three-omission product mean, expanding and rotating gives
$$
    \mathbb E R\bar q \ge 1/3-e+(H_X+H_Z)/2-(J_X+J_Z)/6-o(1)
                  \ge1/3-e+(H_X+H_Z)/3-o(1).
$$
Use the original arc marginals in [common cuts §1](common-cuts.md), and $J_j\le H_j$ pointwise after averaging. This is the retained-cycle count in [cycle surplus](cycle-surplus.md) before relaxing it to a function of retention alone. It uses no centre hypothesis for the auxiliary score $\bar q$. Passing to $Q$ uses $K_+^Y=o(1)$. This comparison does not imply the covariance hypothesis.

[DATA] [Checks](check_excess_covariance.py) use rational arithmetic for the five parameter claims, 501 prices, 2,474 tail comparisons and 2,197 cycle comparisons. They include the conditional variance inequality on 100 finite lists. They do not prove an upper bound on the actual covariance or variance.


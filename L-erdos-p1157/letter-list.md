# Arbitrary readings on a partial Latin table

[PROOF, provisional hand proof] The change of sampling in [letter address §2](letter-address.md) is the same incidence behind [shared pin §1](ramsey/shared-pin.md). By retaining the mass at a fixed open path we can work directly with any partial Latin table. The reading can depend on the entire cell, including the fresh column. A prediction list, in place of a single binary prediction, recovers the logarithm of the reciprocal collision probability. We use bits for information and logarithms throughout.

## 1. Definitions

Take a partial Latin table on $X,Y,Z$ of common order $n$ and density $d>0$. Use [letter witness §1](letter-witness.md) with its unnormalised raw matrices $A,B$ on $X,Y$. For a uniform $Y$ key $E$ and independent uniform $s\in X$, take $z=P_Es$ on the domain of the three-step path. Conditional on $E,s$ put
$$
     v_y=\lambda_E(y)H(y,z),\qquad (x_y,y,z)\in T
                                  \quad(v_y>0).
$$
Use zeros off the domain. The measure $\pi$ uses one draw of weight $v_y$, and $\Pi$ uses $v_yv_t$. The three needed facts are
$$
 \pi_{x_y,s}=A/n,\qquad \pi_{x_y,z}\le1/n^2,\qquad
                   \Pi_{y,t,z}\le B(y,t)/n^2 .                   \tag{1}
$$
The first identity is the two readings of the eight entries in letter witness. For the last inequality fix $E,z$ and use injectivity of $P_E$. For the middle one use the same injectivity and the unique owner $y$ at $(x_y,z)$, then $\mathbb E_E\lambda_E(y)\le1/n$. These formulas include all coincident indices.

Put $w_x=\sum_s A(x,s)$, $m=\mathbb E_x w_x\ge d^8$, $\zeta=\mathbb E_x w_x^2\ge m^2$. Let $I$ be the mutual information of the two inputs under the probability law $A/(nm)$, with $r_X=\sum_{x,s}A(x,s)^2$. Thus $I\le\log_2(r_X/m^2)$ by Jensen using the uniform product as reference. The $\pi$ marginal at $x$ has density $w_x\le1$ relative to uniform.

Take **any** total reading $C:X\times Z\to\mathcal A$ on a finite alphabet. Only its values on entries matter at the pin. Define
$$
 p=\frac1{n^2}\sum_{x,s,z} A(x,s)1_{\{C(x,z)\ne C(s,z)\}},\qquad
 a=\int_\Pi 1_{\{C(x_y,z)=C(x_t,z)\}}.                            \tag{2}
$$
The fresh disagreement $p$ samples a uniform query independently of a raw pair. The collision $a$ uses one common key and one actual column. It includes repetitions. In particular $0<a\le1$ by positive mass and finiteness.

## 2. A finite list inequality

For every integer $l\ge1$ and real $b>1$,
$$
  \boxed{\quad m(I+1)\ \ge\
     l\log_2 b \left(\zeta-\sqrt{ba}-\frac{3l-1}{2}p\right).\quad} \tag{3}
$$
One may replace $I+1$ by $I+\log_2(l+1)$ and $(3l-1)/2$ by $l$.

Draw a library of $l$ independent uniform $Z$ queries. For a row drawn from the marginal of $A/(nm)$, use its answer word at the first $j$ queries. For each such word and the next query, list the answers with conditional probability greater than $1/b$ inside that word class. The list has size at most $b$. Use the empty list on a null class. Call the realized answer small if it is outside the list. All probabilities of answers here are with the library fixed.

Run the pin $\pi$ for the next query $z$, with the preceding $j$ queries independent. Its integral of $w_{x_y}$ is $\zeta$. The cost of the two previous words at $x_y,s$ disagreeing is at most $jp$ by (1), even keeping this weight. If they agree, use the list at $s$ for the next answer at $x_y$. At fixed $E,s$ and previous queries the list is fixed independently of the draw $y$. Its success mass without the weight is bounded by
$$
  \sqrt{b\sum_\alpha
    \left(\sum_{y:C(x_y,z)=\alpha}v_y\right)^2}.
$$
The average of this expression is at most $\sqrt{ba}$ by Cauchy. By the middle projection in (1), integrating the small-answer event with weight $w_{x_y}$ at the pin is dominated by drawing the actual row from the marginal of $A/n$ and an independent uniform fresh query. Hence under this latter subprobability the event has mass at least $\zeta-jp-\sqrt{ba}$.

Couple a second row using $A/n$. Removing pairs with unequal full words loses at most $lp$. On the remaining pairs the negative base-two log frequency of the common word is at least $\log_2 b$ times the number of small steps, by multiplying the conditional probabilities. To bound its integral, at a fixed library let $f$ be this negative log frequency on equal words and zero elsewhere. Under the product of the two probability marginals, $\mathbb E 2^f\le2$, since the contribution of the equal words is exactly one. Thus under $A/(nm)$ we have $\mathbb E f\le I+1$ by Jensen applied to $2^f$ times the ratio of product to joint mass on the joint support. Multiplying by $m$ and summing the lower bounds for $0\le j<l$ proves (3).

Alternatively use the log frequency of the longest common prefix. The exponential moment on the product law is at most $l+1$ by summing over possible lengths. A small step at time $j+1$ only needs agreement through that time. Charge $(j+1)p$ in place of $lp$. The average of $jp+(j+1)p$ is $lp$.

## 3. Uniform-density and actual-hit consequences

At $d\ge d_0>0$ and $0\le p\le\zeta/8$ this gives
$$
          \log_2(1/a)\ll_{d_0} 1+pI,\qquad
          a\ge c_{d_0}(2+r_X)^{-C_{d_0}p}.                       \tag{4}
$$
For small $a$, use $b=a^{-1/2}$ so the square root costs at most $\zeta/4$. For small positive $p$ take $l=\lfloor\zeta/(4p)\rfloor$, using arbitrary $l$ at zero. The range of $p$ ensures $l\ge2$ in the positive case. No estimate for larger $p$ is claimed.

With $d$ bounded below, $a\to0$, $p\to0$, taking $b=a^{-1+o(1)}$ with $ba\to0$ and $l=\lfloor\zeta/(2p)\rfloor$ in the prefix version gives
$$
          m p I\ \ge\ (\zeta^2/4-o(1))\log_2(1/a).              \tag{5}
$$
Here $p\log_2(l+1)=o(1)$ and $p=0$ is excluded for late terms by (3). All estimates also hold for a fixed subset of the pins by zeroing $v_y$ on its complement **in the list step**, subtracting the discarded weighted single mass from $\zeta$ there. The library comparison still uses the original $A$.

Let $F$ be occupancy on $XY$. Write $e$ for the part of $a$ where $F(x_y,t)F(x_t,y)=0$. Then
$$
        a\le e+K/n+\sqrt{r_Y Q_C/n^3},                           \tag{6}
$$
where $Q_C$ counts actual ordered distinct hits at this pivot on the support of $\Pi$ with equal readings. Use the last projection of (1) and [letter witness (1)](letter-witness.md). This is a criterion for actual entries. For example, when $p\le\zeta/8$, if $e+K/n=o((2+r_X)^{-C_{d_0}p})$, it implies
$$
           Q_C\gg_{d_0} (n^3/r_Y)(2+r_X)^{-2C_{d_0}p}.
$$
In particular $p=o(1)$ and polynomial decay of $e+K/n$ in $n$ give $\Omega_{d_0}(n^{3-o(1)}/r_Y)$ distinct hits since $r_X\le n$. Neither the small-disagreement condition nor the needed small value of $e$ has been deduced from general density.

For a concrete sufficient hypothesis, let $C(x,z)$ on true pairs label a partition of the matching at $z$. It suffices that two arms in a common class which the same key can produce always have both crosses, with arbitrary behaviour on pairs outside that support. This gives $e=0$. Another option is a reading $C(x,z)=g(y)$ on entries with any extension to missing pairs. The collision $a$ is then at most the ordinary $B/n$ collision of $g$ by (1). When $g$ separates all letters it is at most $K/n$, so any such extension at $d\ge d_0$ obeys
$$
           \log_2(n/K)\ll_{d_0} 1+pI
                     \quad\text{if } p\le\zeta/8.
$$
This is a limitation on stable predictions. It places no requirement on the alphabet in (3).

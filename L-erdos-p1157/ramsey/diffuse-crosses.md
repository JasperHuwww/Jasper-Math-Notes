# Four cross patterns for two diffuse lists

[PROOF, provisional, priority independent review] This is a weighted use of the common-input argument in [activation cap §1](activation-cap.md) and [overlay moments §5](overlay-moments.md). We condition on the two arms separately. The bound will be used with a matching sampled **after** the lists are specified.

## 1. Statement

Let $T$ be a partial Latin table on $X,Y,Z$, each of size $n$. Write $G$ for its $XZ$ shadow, $g=2G-1$, $N$ for its number of unordered four-entry sets on at most seven points, and
$$
          D=1+N/n^2 .
$$
Assume the normalized cut norm of $g$ tends to zero, as holds on every axis by [half cap §7](../half-cap.md) when $|T|/n^2\to1/2$ and $N=o(n^3)$. Let $w_{abc},v_{pbz}$ be two nonnegative arrays on triples. For either array require pair sums at most one, and put
$$
 d(w)=n^{-2}\sum_{a,b,c}w_{abc}^2,\qquad
                   D(d(w)+d(v))=o(1).
$$
They need not be supported on $T$ or on holes. Write
$$
 s_{ab}=\sum_c w_{abc},\quad t_{pb}=\sum_z v_{pbz},\quad
 s_b=\mathbb E_a s_{ab},\quad t_b=\mathbb E_p t_{pb}.
$$
For each $\sigma,\tau\in\{-1,1\}$ let
$$
 C_b^{\sigma\tau}=n^{-2}\sum_{a,c,p,z}
    w_{abc}v_{pbz}\,1_{\{g(p,c)=\sigma,\ g(a,z)=\tau\}}.
$$
With uniform means on the indicated full parts,
$$
 \boxed{\quad C_b^{\sigma\tau}\ \ge\
 \frac{s_b t_b}4\left(1-\sqrt{(1-s_b/2)(1-t_b/2)}\right)
 \ \ge\ \frac{s_b t_b(s_b+t_b)}{16}.\quad}                       \tag{1}
$$
The first inequality holds up to errors whose absolute mean over $b$ is $o(1)$, equivalently the mean positive deficit tends to zero. This applies simultaneously to every pair of subweights of the original arrays, in the sense that the mean of the per-pivot supremum of the deficit is $o(1)$. Indeed one can assemble the maximizing subweights independently at every pivot, still dominated by the originals. No independence of the *choice of arrays* from $T$ is assumed. The product in the sum defining $C$ is essential.

In particular for $w=v$ of density $\alpha=n^{-2}\sum w$, every pattern has total weight at least $(\alpha^3/8-o(1))n^3$. At half this gives $n^3/64-o(n^3)$ for **each** pattern, in each available orientation. Equal first or equal last coordinates cost $O(n^2)$ in the full sums by the pair caps.

## 2. A collision estimate for the actual matchings

For $(a,b)$ of positive mass use $\pi_{ab}(c)=w_{abc}/s_{ab}$, and write
$$
 h_{ab}(p)=\sum_c \pi_{ab}(c)G(p,c),\qquad
                   L_{ab}=\mathbb E_p t_{pb}h_{ab}(p).
$$
Zero-mass conditionals can be arbitrary. Take independent $c,c'$ from this law. Draw $y$ uniformly in $Y$. At symbol $c$ the actual table sends $y$ to $p$ when $(p,y,c)\in T$. Let $E_{ab}$ be the probability both outputs exist and both crossed $XZ$ pairs are occupied, **including** repetitions. We claim
$$
                  \mathbb E_{a,b}s_{ab}E_{ab}=o(1).              \tag{2}
$$
For any $\lambda>0$, discard draws of $c'$ with $\pi_{ab}(c')>\lambda$ for this estimate. For fixed $0<\kappa<1$ the discarded mass with the indicated outer weight is at most $\kappa+d(w)/(\kappa\lambda)$, by separating $s_{ab}<\kappa$ and using $\sum\pi^2/\lambda$ elsewhere. For each $(c,c')$ the remaining joint mass is at most $\lambda/n$, since $\mathbb E_{a,b}w_{abc}\le1/n$. At most $n^2+12N$ triples $(c,c',y)$ count. For distinct symbols the two ordered arms determine the two further entries uniquely, and an unordered four-set has at most twelve ordered choices of the arms. The remaining cost is therefore at most $12D\lambda$. For instance take $\lambda=\sqrt{d(w)/D}$ and $\kappa=(Dd(w))^{1/4}$ for positive sufficiently small $Dd(w)$. The zero array is immediate. The same proof applies to $v$.

## 3. Averaging over both arms

For the first draw at $y$ assign weight $t_{pb}$ when the output $p$ exists, zero otherwise. The mean is $L_{ab}$ by Latin uniqueness. The mean product with the second draw at the same $y$ is at least $L_{ab}^2$ by Jensen. Except for the charge $E_{ab}$, at least one of the outputs misses the other symbol. Keep that output weight and bound the other by one. Summing over the first output and its unique input gives
$$
 L_{ab}^2\ \le\ 2\mathbb E_p t_{pb} h_{ab}(p)(1-h_{ab}(p))+E_{ab}. \tag{3}
$$
No lower bound on $s_{ab}$, on $t_b$, or on an individual degree is used here.

Put $r_{ab}(p)=2h_{ab}(p)-1$. For each $b$ the cut bound gives
$$
 \mathbb E_a s_{ab}L_{ab}=\tfrac12s_b t_b+o(1)
$$
uniformly, since the functions on $p,c$ are $t_{pb}$ and $\sum_a w_{abc}$, both in $[0,1]$. Consequently $\mathbb E_a s_{ab}L_{ab}^2\ge s_b t_b^2/4-o(1)$, by the tangent at $t_b/2$. By (2)–(3),
$$
 \mathbb E_{a,p}s_{ab}t_{pb} r_{ab}(p)^2
 \ \le\ s_b t_b(1-t_b/2)+o_{L^1(b)}(1).
$$
Interchange the arrays for the analogous bound on the conditional sign $r'_{pb}(a)$ with $s_b$ in the parenthesis. Conditional on $a,p,b$ the product law factors, so the signed cross product has normalized sum $\mathbb E_{a,p}s_{ab}t_{pb}r_{ab}(p)r'_{pb}(a)$. Apply Cauchy, using continuity of square root on bounded intervals, or use the arithmetic mean for the weaker polynomial bound. Each single sign has sum $o(1)$ uniformly per $b$ by the same cut calculation. Expanding the two indicators proves (1).

## 4. Only one diffuse side

Suppose $Dd(w)=o(1)$ with arbitrary pair-capped $v$, for instance an actual table. The calculation on $w$ alone gives (1) with just $\sqrt{1-t_b/2}$ under subtraction. There is also the bound
$$
                C_b^{\sigma\tau}\ \ge\
             \frac{s_b t_b^2}{2(4+t_b)}-o_{L^1(b)}(1).            \tag{4}
$$
In (3) replace the output test by $u_{ab}(p)=\sum_z v_{pbz}1_{\{g(a,z)=\tau\}}$. Write $H_{ab}=\mathbb E_p u_{ab}(p)$ and $L=\mathbb E_p u_{ab}(p) h_{ab}(p)$. Then $L^2\le2L(1-L/H_{ab})+E_{ab}$ by Cauchy, using zero at $H_{ab}=0$. Thus $L\le2H_{ab}/(2+H_{ab})+\sqrt{E_{ab}}$. By the cut bound $\mathbb E_a s_{ab}H_{ab}=s_b t_b/2+o(1)$ uniformly. Concavity, or the tangent at $t_b/2$, and (2) give $C_b^{+\tau}\le 2s_b t_b/(4+t_b)+o_{L^1(b)}(1)$. The two single signs are balanced, so the other three pattern masses follow by subtraction and applying the upper bound also to the other $\tau$. This proves (4), yielding $1/72$ at $s_b=t_b=1/2$.

These statements constrain two independent choices given a pivot. They give no unconditional estimate on two entries of the same adaptive integral assignment.

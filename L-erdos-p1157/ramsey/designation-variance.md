# A sharp variance obstruction for the designated positions

[Local hand proof and construction.] The analytic part uses only the binary line system and a cut condition. Its interpretation as an equality condition on four-colourings is via [designated prices (3)–(4)](designated-prices.md).

## 1. Statement

Designate one point on every line of the binary projective Steiner system. Write $r(z)$ for the fraction of lines through $z$ on which it is designated. Then $\mathbb E r=1/3$. Let $P(x,y)$ indicate that $x+y$ is designated, and suppose $b(x)\in\{-1,1\}$ has mean tending to $m\ge0$ and
$$
          \Delta_2\big(P(x,y)b(x+y)\big)=o(1).
$$
All pair expectations involving $P$ are on ordered distinct nonzero pairs. Then
$$
    \frac{9\operatorname{Var} r}{1+9\operatorname{Var} r}
                      \ge 2m^2-o(1).                              \tag{1}
$$
In particular, at the lowest possible quadratic price $143/4536$ in the one-part uniform permutation problem of designated prices with ordinary cuts and minimum sails, $m=2/7$ and
$$
                      \operatorname{Var} r\ge 8/369-o(1).          \tag{2}
$$
Equality in (2) is attained. It forces, for some hyperplane $H$ and $\kappa=49/123$,
$$
 r(x)=\begin{cases}
          \kappa+o_{L^2}(1)&x\in H,\\
          \kappa(1-\tfrac47 b(x))+o_{L^2}(1)&x\notin H.
       \end{cases}                                                \tag{3}
$$
The means of $b$ on these two parts tend respectively to $0$ and $4/7$. Thus the designation probability need not vanish anywhere. Equality in (2) refers to a sequence satisfying the sign condition with mean $2/7$, not to arbitrary schedules with that variance.

## 2. Two tests and the Fourier argument

Set $\lambda=\mathbb E r/\mathbb E r^2\le3$ and $u=(1-\lambda r)b$. Pass to the full binary space for Walsh analysis by setting $u(0)=b(0)=0$. This changes all bounded averages by $o(1)$. First, for every character $\chi$, the cut test with the two factors $\chi(x),\chi(y)$ gives
$$
               \mathbb E_z r(z)b(z)\chi(z)=o(1)
$$
uniformly, since $\chi(x)\chi(y)=\chi(x+y)$. Second, using $b$ on the two endpoints, we have
$$
          \mathbb E_{x,y} b(x)b(y)b(x+y)=o(1).
$$
Indeed the product is symmetric in all three points, and inserting $P$ reduces its mean on ordered distinct nonzero pairs by exactly a factor of three.

It follows that $\|\widehat b-\widehat u\|_\infty=o(1)$ and
$$
 \sum_\xi \widehat u(\xi)^3
       =\sum_\xi \widehat b(\xi)^3+o(1)=o(1),\qquad
 \|\widehat u\|_2^2
       =1-\frac{(\mathbb E r)^2}{\mathbb E r^2}+o(1).              \tag{4}
$$
The first replacement uses $|s^3-t^3|\le(3/2)|s-t|(s^2+t^2)$ and Parseval. The choice of $\lambda$ minimizes the square norm. The trivial coefficient of $u$ tends to $m$. The remaining coefficients cancel its cube. By the comparison of the third and second norms they cost at least $m^2-o(1)$ in squared norm. This proves (1).

When $m=2/7$ and equality holds, all but $o(1)$ of this latter squared mass is on a single nontrivial character with coefficient $-m+o(1)$. Indeed the negative of the smallest nontrivial coefficient times the remaining squared norm bounds the negative cubic sum. Thus for some nontrivial $\chi$,
$$
                       u=m(1-\chi)+o_{L^2}(1).
$$
Put $H=\ker\chi$. The constant and $\chi$ coefficients of $b$ have the same limits as those of $u$, yielding the stated conditional means. Multiplying by $b$ and using $\lambda^{-1}\to\kappa$ gives (3).

A version with errors is useful. Suppose a surviving pair sign in a fixed numbering has ordinary cut discrepancy $o(1)$ after multiplying by $P$, and disagrees with $b(z)$ on fraction $e$ of the lines. The first test above then has absolute mean at most $2e/3+o(1)$ and the second at most $2e+o(1)$. Thus $\|\widehat b-\widehat u\|_\infty\le2e+o(1)$ and $|\sum_\xi\widehat u(\xi)^3|\le8e+o(1)$. Writing $a=(|\mathbb E b|-2e)_+$ gives the explicit bound
$$
  \frac{9\operatorname{Var} r}{1+9\operatorname{Var} r}
             \ge a^2+(a^3-8e)_+^{2/3}-o(1).
$$
For the sign and $A$ in designated prices §3 one can take $b=1-2A$, with $e/3+(7/3)(p-5/14)^2$ bounded by the mean local price excess over $143/84$ up to $o(1)$.

## 3. Sharp example with positive designation frequencies

Let $H$ be a fixed hyperplane, $O$ its outside coset, $a=4/7$, $\kappa=49/123$ and $q=(1+a)/2=11/14$. Take independent signs $b$ of mean zero in $H$ and mean $a$ on $O$. On an all-$H$ line choose a uniformly random designated point. All other lines have one inside point and two outside points $y,z$. Put $c=\kappa/q$. Designate $y$ with probability
$$
             c\,1_{b(z)=1}\,(1-a b(y)),
$$
and $z$ by the symmetric formula. Give the inside point the remaining probability. Use independent line seeds. When both outside signs are positive the sum is $2c(1-a)<1$, when exactly one is positive the sum is $2\kappa<1$, and otherwise it is zero.

For every fixed pair of endpoints the product $P(x,y)b(x+y)$ has conditional mean zero given the two signs at the endpoints. For an inside third point its own sign is independent of its selection. For an outside third point use $\mathbb E b(1-ab)=0$ on $O$. As in [sign schedule §3](sign-schedule.md), four generic pairs on a rectangle have four independent fresh third types and independent line seeds after conditioning on the four endpoint signs. The expected four-corner product average is $O(1/n)$, which gives the ordinary cut condition in probability.

At an outside point, conditional on its own sign, the expected designated fraction is $\kappa(1-a b)$. At an inside point, the mean is
$$
                  \tfrac12\left(\tfrac13+1-2\kappa(1-a^2)\right)
                       +o(1)=\kappa+o(1).
$$
For any fixed point the other two points of its incident lines are disjoint pairs, so conditional concentration followed by a union bound gives these estimates uniformly. Together with the two sign means this proves $\mathbb E r^2\to \kappa^2(1-a^2/2)=49/369$ and equality in (2). The three limiting fractions are $\kappa,7/41,77/123$. Fix realizations with these conclusions. The construction of designated prices §3 then gives the lower price endpoint. Only after this choice are the independent uniform permutations applied.

## 4. The whole feasible range of the mean

The same designation problem has an exact answer for every limiting sign mean. Reversing the signs allows $m\ge0$. The necessary and sufficient range is $0\le m\le1/2$. In this range the sharp limiting minimum of the **second moment** of $r$ is
$$
 \boxed{
 \begin{cases}
  [9(1-2m^2)]^{-1}, &0\le m\le1/\sqrt6,\\[2mm]
  (1/4-m^2)/2+2(1/12+m^2)^2, &1/\sqrt6\le m\le1/2 .
 \end{cases}}                                                     \tag{5}
$$
Subtract $1/9$ for the variance. The second branch uses competition for the single designation on lines through two points of an outside coset.

### 4.1 A hyperplane forced above mean one third

For any fixed $\epsilon>0$ there is a bounded-codimension subspace $L$ on whose cosets, except a fraction at most $\epsilon$, every nonconstant normalized Walsh coefficient of $b$ has absolute value at most $\epsilon$. Here is a proof to specify the uniformity needed. Start with the full space. If the property fails, choose one offending frequency on each bad coset and intersect all their kernels in the current subspace. The new partition by cosets refines the old one. On each bad coset it retains the square of the chosen coefficient in addition to the squared mean. Thus the mean squared conditional mean increases by more than $\epsilon^3$. It is at most one. At codimension $j$ the additional codimension is at most $2^j$. This gives a bound independent of the ambient dimension.

Use the whole field of binary vectors for this argument, with arbitrary value at zero. On every ordered triple of cosets with quotient sum zero, the mean of $b(x)b(y)b(x+y)$ conditional on the first two cosets is $o_\epsilon(1)$. Indeed insert in turn the three oriented designation indicators, keeping the cosets of the two ends of the surviving pair by unary tests. These two cosets already prescribe the third. The sum of the three contributions is the desired mean since exactly one position is designated. Degenerate triples have negligible conditional mass, and the denominator loss is bounded at fixed $\epsilon$. This holds even for repeated cosets.

On three good cosets the difference between this mean and the product of their three means is at most $\epsilon$. Expand using characters of $L$, choosing representatives of the third coset by adding the first two representatives. The nonconstant terms cost at most $\epsilon$ by one supremum norm and two applications of Parseval with Cauchy. It follows that the set $S$ of good quotient elements whose mean has magnitude above $(2\epsilon)^{1/3}$ is sum-free for all sufficiently late boards. Its density $s$ is at least $m-o(1)-\epsilon-(2\epsilon)^{1/3}$, and at most $1/2$ by disjoint translation by any element of $S$. This proves necessity of $m\le1/2$.

If $m>1/3$, take $\epsilon$ small enough for $s>1/3$. A nontrivial character of the quotient has coefficient at most $-s^2/(1-s)$ on $1_S$, by the zero triple sum of the cubes and total nontrivial square mass $s(1-s)$. On its negative coset the mass of $S$ in full units is at least $s/(2(1-s))>1/4$. Hence $S$ is entirely in that coset. Otherwise a translate of this more-than-half portion by an element of $S$ in the kernel would have to be disjoint from itself inside the same coset. Pulling back, then letting $\epsilon$ go to zero sufficiently slowly, gives a hyperplane $H$ and outside coset $O$ such that
$$
       \mathbb E 1_H b=o(1),\qquad \mathbb E 1_O b=m+o(1).
$$
The hyperplane can vary with the board. No sampling with dimension approaching the ambient dimension was used at fixed tolerance.

### 4.2 Competition on the outside pairs

Put $R=\mathbb E 1_O r$ and $t=1/4-m^2$. The character test in §2 gives $\mathbb E1_O r b=o(1)$. On every line with an outside point there are exactly two outside points. Among lines designated outside, the mean in full line units of the product of the signs at those **two** points is negligible. Indeed insert $P(x,y)b(x+y)$ and test whether the ends are one inside point and one outside point, multiplying by $b$ at the latter. This is the sum of two cut tests up to a fixed normalization.

The probability of selecting an outside point on a uniform line is $3R$. Half of those selections, up to $o(1)$ in full units, therefore come from a pair of opposite signs in $O$. The two outside sign classes have masses $1/4\pm m/2+o(1)$. Each opposite-sign pair gives exactly one line and that line has exactly one such pair. The available line fraction is thus $6(1/4+m/2)(1/4-m/2)+o(1)$. We obtain
$$
                            R\le t+o(1).                            \tag{6}
$$
For $m<1/2$, Cauchy on the two outside sign classes, each carrying designation mass $R/2+o(1)$, and on $H$, gives
$$
              \mathbb E r^2\ge R^2/(2t)+2(1/3-R)^2-o(1).
$$
The unconstrained minimum in $R$ occurs at $4t/[3(1+4t)]$, which is at least $t$ precisely for $0<t\le1/12$. Combining (6) with this calculation proves the second branch of (5). For $m=1/2$ use (6) and Cauchy on $H$ alone. The first branch was proved by (1).

### 4.3 Attainment at every mean

Retain the hyperplane in §3 and put
$$
 a=2m,\quad q=(1+a)/2,\quad
 k=\min\{1/[3(1-a^2/2)],1/2\}.
$$
Choose independent signs of mean zero in $H$ and $a$ outside. On an all-inside line designate uniformly. On a line with outside points $y,z$, designate $y$ with probability
$$
         c(b(z))(1-a b(y)),\qquad
         c(s)=\begin{cases} k & a\le1/3,\\
                      k\,1_{s=1}/q & a>1/3 .
                  \end{cases}
$$
Use the exchanged probability for $z$ and the remaining probability for the inside point. In the first range the sum is at most $2k(1+a)\le1$. In the second it is bounded by the maximum of $2k(1-a)/q$ and $2k$, at most one. Both cases have $\mathbb E c(b(z))=k$. The conditional sign centering and concentration proof of §3 applies verbatim using independent seeds. Thus $\Delta_2=o(1)$ in probability. The limiting outside fractions are $k(1-a b)$ and the inside fraction is $2/3-k(1-a^2)$. In the first branch of (5) the latter is $k$, attaining the projection bound. In the second branch $R=t$ and all three Cauchy comparisons are equalities asymptotically. At $a=1$ the outside negative sign never occurs. This proves sharpness throughout.

The [finite checks](check_designation_variance.py) verify the conditional sign laws, role probabilities, second moments, and the normalized character identities. The hyperplane extraction is a separate hand proof.

# Extremal prices at the sail minimum with one randomly permuted role

[Provisional hand proof conditional on [kernel charts](kernel-charts.md), the local counts and concentration in [fibre nonsails](fibre-nonsails.md), and the notation of [sign schedule](sign-schedule.md).]

## 1. Two sharp values with different role quantifiers

Let $n=2^d-1$, $N=3n$. On each binary projective line designate a point $z$ and prescribe a Latin table of order three. Randomize that part by an independent **uniform permutation**. Let $B$ count unordered monochromatic seven-point nonsails. Consider complete four-colourings attaining the limiting sail minimum, i.e. with $(1895/746496+o(1))N^3$ monochromatic sails. All lower bounds concern this class in probability, with no restriction on the intrafibre colours. The upper examples also belong to this class with high probability.

The designated point on the line $\{x,y,x+y\}$ is $x+y$ precisely on the support of a symmetric mask $P(x,y)$. Use uniform ordered distinct nonzero pairs. Then the mean pair-sign kernel is $\mu_{xy}=P(x,y)\sigma_x\sigma_y$ in the reference numbering for the prescribed tables. We impose only the **ordinary cut condition** $\Delta_2(\mu)=o(1)$. There is no test at the sum in this assumption.

* For **every** designation and all such tables, $B/N^2\ge143/4536-o(1)$. A designation and tables attain this.
* For **each fixed** designation, one can prescribe tables with $\Delta_2=o(1)$ and attain $B/N^2=7/216+o(1)$. For every designation satisfying the directed cut condition below, no smaller value is possible under $\Delta_2=o(1)$.
* Thus if one first fixes the designation, then minimizes over prescribed tables obeying the cut condition and over the specified colourings, the two ends of the possible range are **both sharp**. In the upper direction the prescription always precedes the random permutations. For comparison, imposing the full three-test condition on $\mu$ gives $19/504$, strictly larger than both values.

Here the directed cut condition asks that the indicator $J(z,x)$ of designation of $z$ on the line containing distinct $z,x$ satisfy
$$
          \sup_{|u|,|v|\le1}\left|\mathbb E_{z,x}
             (J(z,x)-1/3)u(z)v(x)\right|=o(1).                     \tag{1}
$$
This property holds with high probability for independent uniform designations. Each fixed pair of sign tests gives a sum of independent bounded line contributions, and one can take a union bound over $4^n$ tests. Freezing any such realization suffices. The measures on pairs with the designated point first, and on the two nondesignated points, are both asymptotically uniform against products of bounded functions, since $P(x,y)=1-J(x,y)-J(y,x)$. Only the designated position is involved in (1). Its quantifier differs from the one on the signs.

## 2. Reduction to a single signed term

It suffices for the lower assertions to consider $B=O(N^2)$. Use kernel charts to repair the transversal colouring up to $o(N^2)$ block edits, leaving the true intrafibre colours in place. The number of lost local configurations is $o(N^2)$. For upper constructions with exact rules there are no other nonsails. The simultaneous local comparison uses $\exp(O(n))$ specifications of point data as in fibre nonsails §3. Hence the lower bound in units of $N^2$ is the expected local price divided by 54 up to $o(1)$, with equality for the exact rules.

Normalize the common owner to zero. Write $A(z)$ for the indicator of intrafibre colour zero and $p$ for its density. Of the three other colours two use a transposition at just the points in $D$, of density $\delta\le1/16+o(1)$. Call the indicators of their union and of the remaining colour $T$ and $U$, respectively. Let $u_1,u_2,u_3$ be the nonowner densities, with $u_1$ the mean of $U$. Common charts have $D=\varnothing$.

Sample a uniform line with its designated point $z$ and the other points $x,y$ in random order. In the owner's chart let $S$ be the surviving sign on $x,y$. Put $M=1_{1_D(x)\ne1_D(y)}$. The ordinary cut hypothesis still applies after the two unary chart signs, so
$$
           \mathbb E S\,r(x)t(y)=o(1)
$$
uniformly for bounded tests, since conditioning on the surviving pair changes the denominator by exactly three. In particular $\mathbb E S=o(1)$ and $\mathbb E MS=o(1)$.

Write $L$ for the mean local price. In [sign schedule (2)](sign-schedule.md), the terms involving intrafibre colours at either of the two ends, or both, have vanishing signed mean by the cut hypothesis. The remaining term is $S$ times $1/2$ at owner, $-1/6$ at $U$, and $(-1)^M(-1/6)$ at $T$. Dropping a constant multiple of $S$ gives
$$
 \begin{split}
 L &= L_0+\tfrac23\mathbb E S F+o(1),\qquad
           F=A(z)+\tfrac12 M T(z),\\
 L_0&=\tfrac32+\tfrac32p^2+\tfrac52\sum_{j=1}^3u_j^2.              \tag{2}
 \end{split}
$$
In $L_0$ all three pairs are charged, each once, regardless of the choice of designation. All occurrences of $M$ use the same physical set $D$.

## 3. All designations, including the equality condition

Let $R=1_{S=-1}$. Then $\mathbb E R=1/2+o(1)$ and $S F=|R-F|-R$ since $0\le F\le1$. Completing squares in (2) gives
$$
 L=\frac{143}{84}
      +\frac32(p-5/14)^2+\frac52\sum_{j=1}^3(u_j-3/14)^2
      +\frac23\mathbb E|R-F|+o(1).                                \tag{3}
$$
In particular equality requires $p\to5/14$, all $u_j\to3/14$, and $\Pr(R\ne A(z))=o(1)$ since any such error costs at least $1/2$ inside the absolute value. For actual near-equality colourings the number of nonlocal nonsails must also be $o(N^2)$.

For a prescribed sequence of designations, the existence of tables and colourings attaining the lower endpoint under the ordinary cut condition is therefore equivalent to the following purely binary condition. There are signs $b$ on points with
$$
        \mathbb E b=2/7+o(1),\qquad
        \Delta_2\big(P(x,y)b(x+y)\big)=o(1).                       \tag{4}
$$
Necessity follows by taking $b=1-2A$ and removing the two unary chart signs in the cut norm. For sufficiency choose $A=(1-b)/2$, split its complement equally to within rounding and use common physical charts in the field rule of kernel charts §1. Prescribe the surviving sign to be $b(z)$ on every line. This is feasible independently on each line by choosing the two coefficients in its order-three table. Equation (3) and the sail transfer prove sufficiency.

To realize (4), fix a hyperplane $H$ and designate a point in $H$ on each line. Every line permits this. Take independent fair signs on $H$ and independent signs of mean $4/7$ off $H$. The full mean concentrates at $2/7+o(1)$. To see the cut assertion, in a four-corner average the four sums are distinct except with probability $O(1/n)$. Every surviving factor has its sum in $H$, so the expected product at distinct sums vanishes. Cauchy twice and nonnegativity of the average give the desired cut bound in probability. Fix suitable signs. This proves sharpness of the first endpoint.

The same construction with fair signs **everywhere** works for every fixed designation, giving $p=1/2+o(1)$ and $u_j=1/6+o(1)$. Then $L=7/4+o(1)$ and $L/54=7/216+o(1)$.

## 4. Directed cut condition and robustness to changing charts

Assume (1). Keep the nontrivial chart option in the lower bound. On $M=0$, $SF\ge-A(z)$. On $M=1$, $F=(1+A(z)-U(z))/2$. Consequently
$$
   SF\ge -A(z)+\tfrac12 M(A(z)-U(z))+\tfrac12 M S.                \tag{5}
$$
In the second case this follows by replacing $S(A-U)$ by $-|A-U|=-(A+U)$. Use (1) to average the two single-indicator terms in
$M=1_D(x)+1_D(y)-2\,1_D(x)1_D(y)$ against $A(z)-U(z)$. For the last product just use $A-U\le1$ and the nondesignated pair law. This gives
$$
         \mathbb E SF\ge -p+\delta(p-u_1-\delta)-o(1).
$$
In particular the error bound does not require the joint law of all three point colours to be independent.

Put $v_0=p-1/2$, $v_j=u_j-1/6$ for $1\le j\le3$. Substituting into (2) gives
$$
  L\ge \frac74+\frac32v_0^2+\frac52\sum_{j=1}^3v_j^2
             +\frac{2\delta}3(1/3+v_0-v_1-\delta)-o(1)
    \ge\frac74+\frac29\delta-\frac{106}{135}\delta^2-o(1).
$$
The second step loses only $(2\delta/3)^2(1/6+1/10)$ on completing two squares. Since $\delta\le1/16+o(1)$, this proves the second sharp value. Equality forces $\delta=o(1)$ and all $v_j=o(1)$. Then (2) implies $\Pr(R\ne A(z))=o(1)$ too. Thus concentration of the nontrivial charts in the kernel does not allow an improvement under (1).

The [local checker](check_designated_prices.py) compares (2) against direct counts in all 1,024 colour, chart and surviving sign assignments, and checks (5) and the two square identities. [Designation variance](designation-variance.md) treats the separate feasibility question in (4), including the exact minimum variance of the fractions of lines designating each point.

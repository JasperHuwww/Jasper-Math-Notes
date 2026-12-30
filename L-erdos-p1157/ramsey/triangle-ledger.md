# Factoring the signed triangles and improving the prism deficit

[JOINT PROOF, provisional hand proof] Use [switching moment §§1–4](../switching-moment.md), [linear prism](../linear-prism.md), [cycle charges](../cycle-charges.md) and their cited mixed-angle and transposition arguments. In the half regime with $N=o(n^3)$ the bound obtained here is
$$
          \limsup_n P\le 1/128-2^{-80},\qquad
                   P=n^{-4}\sum_\omega m(\omega)^2.               \tag{1}
$$
This bound concerns the second moment of the number $m$ of loose triangles at a fixed outer triple $\omega$. It does not lower the occupancy bound. All estimates below allow additive $o(1)$ in normalized masses, with no bound on the order threshold. Assume toward a contradiction that $P\ge1/128-\zeta$ along a subsequence, $\zeta=2^{-80}$.

## 1. Scalar spread

For the three sorted fractions $a\le b\le c$ put
$$
 \gamma(t)=(1-t)(t-1/2)|t-1/2|,\qquad
 D=3/4-(a+b)(1-c)-c(1-b)-\gamma(a)-\gamma(b)-\gamma(c).
$$
We shall use
$$
                           D\ge (c-a)/10 .                       \tag{2}
$$
If $b\ge1/2$, put $x=b-1/2$, $y=c-b$. As in [prism constant §1](../prism-constant.md),
$$
             D\ge 3x^2/2+5y/12+(b-a)(1-c).
$$
This uses $\gamma'(t)\le1/12$ for $t\ge1/2$. For $c\le9/10$ the claim follows directly. Otherwise $x+y\ge2/5$, so the first two terms are at least $1/6-25/864>1/10$ by completing the square.

Suppose $b<1/2$ and put $x=1/2-b$, $y=c-1/2$. Exactly
$$
 D=(b-a)(1-c)+\gamma(b)-\gamma(a)+
       x/2+x^2+2x^3+(1/2-3x)y-\gamma(c).
$$
The difference $\gamma(b)-\gamma(a)$ is at least $x(b-a)$ by the derivative on $[a,b]$. Use the following piecewise affine upper bound for $\gamma(c)$ over $-x\le y\le1/2$,
$$
 0\quad(y\le0),\qquad
 y/16\quad(0\le y\le2/5),\qquad
 (1/2-y)/4\quad(2/5\le y\le1/2).
$$
Both positive-side bounds follow from $\gamma(c)=y^2(1/2-y)$. The desired lower bound is affine in $y$, so it suffices to check the four endpoints.

* At $-x$ and $0$, the first term pays for $(b-a)/10$ and the remaining polynomial pays for $(c-b)/10$.
* At $2/5$ the first term again pays for $(b-a)/10$. The remaining lower bound is $7/40-7x/10+x^2+2x^3\ge901/10000>9/100\ge(c-b)/10$. For the inequality use the tangent at $1/5$ plus $(x-1/5)^2$, valid since the second derivative is at least two.
* At $1/2$ the polynomial lower bound is $1/4-x+x^2+2x^3$. For $x\le1/10$ it exceeds $1/10$. For $x\ge1/10$ the difference of the two $\gamma$ terms pays for $(b-a)/10$ and it suffices to subtract $(x+1/2)/10$ from the polynomial. The resulting cubic $1/5-11x/10+x^2+2x^3$ is at least $136/10000$ by the tangent at $3/10$ plus $(x-3/10)^2$.

## 2. Positive parts on a single edge

Write $\mathcal T,m_0,e_U,\alpha_U$ as in switching moment §1. For an actual edge $e$ define
$$
        w_U(e)=c_U(e)-\tfrac12\sum_{V\ne U}c_V(e),\qquad
               \Delta(e)=\max c_U(e)-\min c_U(e).
$$
The three $w_U$ sum to zero. Their positive parts sum to at most $\Delta$, since either just one is positive or the sum equals the absolute value of the single negative term, and each has absolute value at most $\Delta$. The internal opposite fractions sum to one at each of the three internal vertices. Hence
$$
      \sum_U(c_U(e_U)-1/2)=\sum_U w_U(e_U).
$$
Use switching moment (4) and take the positive part **before** replacing the three edge contributions by spread estimates. Then
$$
 \begin{split}
 E_+ &= n^{-3}\sum_{\tau\in\mathcal T}(m_0/n-1/8)_+\\
 &\le (12n^3)^{-1}\sum_{e,U}\alpha_U(e)(w_U(e))_+
    \ \le\ \mathbb E_e\Delta/96
    \ \le\ 10\zeta .                                               \tag{3}
 \end{split}
$$
Here $\alpha_U/n\le1/4$ in positive-excess mean by switching moment (3), $|E|/n^2\to1/2$, and $\mathbb E_eD\le96\zeta$ by switching moment §2. The expectations use uniform actual edges.

With $T=|\mathcal T|/n^3\le1/16$, the inequalities $P\le T/8+E_+$ and $T/8-P\le\zeta$ give
$$
 T\ge1/16-88\zeta,\qquad
             n^{-3}\sum_\mathcal T |m_0/n-1/8|\le21\zeta .
$$
Each internal product equals the desired sign, negative on $\mathcal T$ and positive off it, except on mass at most $88\zeta$ in the full denominator. Indeed the negative set at each pivot type has mass at most $1/16$ by counting unordered opposite angles using the flip, and contains the retained family. Thus **each comparison of two products** has error at most $176\zeta$.

## 3. Factoring directly on shadow triangles

Let $A(x,i),B(x,z),C(i,z)$ be signs on the three shadows, extended by zero elsewhere. Suppose $ABC=1$ on shadow triangles apart from mass at most $e$ in the $n^3$ denominator. Then $A$ factors as $u(x)v(i)$ on its support with at most $4e+o(1)$ errors in the $n^2$ denominator.

To prove this fix $\delta>0$ and approximate each of $B,C$ by block means within $\delta$ in probability cut norm. For completeness, start with the trivial partition on each axis. If the residual has correlation exceeding $\delta$ with a rectangle, refine along its two sides. The increase of squared norm of the conditional mean exceeds $\delta^2$ by orthogonality and Cauchy. The number of parts stays bounded for fixed $\delta$, since the squared norm is at most one. Clip both approximations to $[-1/2,1/2]$. This costs $o_\delta(1)$ in mean absolute error **relative to the step means**, since the excess on each block times its mass is bounded by the cut discrepancy of the underlying unsigned shadow from $1/2$. Denote the results by $B',C'$.

The shadow triangle mass is $1/8+o(1)$. Replacing $B,C$ one at a time in the signed average costs at most $8\delta+o_\delta(1)$ in total, by fixing the opposite vertex and using the cut against two bounded factors. Thus
$$
       \mathbb E_{x,i,z} A(x,i)\,(2B'(x,z))\,(2C'(i,z))
                    \ge 1/2-8e-32\delta-o_\delta(1).
$$
Choose one $z$ with at least this conditional average and round the factors independently to signs with the indicated means. Some choices achieve this correlation. Since the support of $A$ has mass $1/2+o(1)$ and each error loses two, the claim follows on letting $\delta$ decrease. No entrywise approximation of the original signs was used.

Apply this to the two products specified in switching moment §3, factoring $a(x,i)$ and $a'(x,z)$. In units of $\zeta$ put
$$
 B_0=4\cdot176=704,\qquad C_0=2B_0=1408 .
$$
The actual vertex rule fails on mass at most $C_0\zeta$. The vertex halves have sizes between $0.499n$ and $0.501n$ for large orders. In detail the older squared-deviation inequality of prism constant §1 gives mean maximum fraction deviation at most $80\sqrt\zeta$. The absolute means of the first two vertex signs are each at most $2(80\sqrt\zeta+2B_0\zeta)$ by row switching imbalance, factorization and the cuts. The absolute mean of the third sign is at most the product of those bounds plus $4C_0\zeta$ by the actual rule and the remaining cut. These estimates have slack even with vanishing errors.

## 4. Completion

Each error at an actual cell in any specified role extends to at most $n/4+o(n)$ shadow triangles in mean positive excess. Fix the two internal coordinates and count common neighbours in the other two shadows. The cuts give $1/4+o_{L^1}(1)$ in normalized units by the first two moments, also against any indicator of error on the pair. This works also for an error of one of the factored signs. Thus the loss in deleting retained triangles with any wrong actual cell or wrong internal vertex product is at most $L\zeta$ where
$$
                  L=(3C_0+2B_0)/4+88=1496 .
$$
The last two terms account for the difference between the two factored signs' product and the true internal product, and between that product and the prescribed sign. The same charges apply for shadow triangles outside the retained family.

Use [cycle charges (2)](../cycle-charges.md) at threshold $t=1/15$. With $u=m_0/n$, $v=m_1/n$ before and after the deletions, for $v<t$ one has
$$
                 v(1/8-t)\le u(1/8-u)_++t(u-v).
$$
Indeed $v/8\le u(1/8-u)_++tu$, by concavity on $[t,1/8]$ and $v\le\min(t,u)$ elsewhere. Thus the total loss from $1/16$, after removing short roots and atypical candidate pairs, is at most $T_3\zeta$, with
$$
             T_3=88+\frac{L/8+21}{1/8-t}=\frac{25576}{7}.
$$
The three candidate counts are at most $0.13n$ outside negligible mass since $0.501/4<0.13$. As $2t>0.13$, the resulting roots are a partial Latin table by switching moment §4. To count its cells, the positive excess from (3) costs at most $10\zeta/t$ after dividing by the surviving multiplicity fraction, before multiplying by eight. Take
$$
      \epsilon=32000\zeta,\qquad
      \max\{8(T_3+10/t)+C_0,\ 2(L+T_3)\}\le32000 .
$$
These are respectively the uncovered and mixed entry errors of prism constant §2. For the latter, order the two cells of the angle, use the actual occupied cross and charge the three actual cell failures and the internal product by $L\zeta$ as above. If those tests pass and the classes are opposite, the triangle is retained except for the charged exceptions to the prescribed sign or the subsequent root deletions. The latter cost at most $T_3\zeta$. A shadow triangle has at most two orders for this angle at a specified internal part. Thus the same mixed-transfer and mixed-skew bounds $16\epsilon,32\epsilon$ apply.

## 5. Activation inside the convexity bound

Use the proof of [cycle charges §§2–3](../cycle-charges.md), with the same label deletion threshold $\tau=2^{-13}$. Put $\rho=|Z_*|/n\ge0.499$. For a retained label $s$ the probability over $z$ uniform in $Z_*$ of the activation
$$
                     H(s,z)=1,\qquad T_zs\in D
$$
is at least $1/2-\tau/\rho-o(1)$ after discarding the negligible exceptional label set for the cut. In the conditional Jensen estimate for the alternating six-cycle **include both parts of this activation in the position weights**. The resulting lower bound in full $z$ units is
$$
            \rho(1/2-\tau/\rho)^6 C_6-o(1).
$$
This avoids a subsequent six-fold absolute loss. For each of the 36 ordered error charges it is safe to keep only $H$ at the free leaf slots, dropping the additional row condition there. The six diagonal, twelve adjacent and eighteen disjoint ordered pairs have respectively four, three and two free vertices. Omitting one activation on each path between fixed endpoints makes each successive leaf replaceable by the $H$ cut, since its label varies injectively and the remaining conditions on that vertex are independent of $z$. The error slot retains its row condition and visits at most one $z$ per argument. Thus radius $1/850$ gives total cost at most
$$
    \frac{6/16+12/8+18/4}{850}C_6+o(1)
      =\frac{51}{8\cdot850}C_6+o(1),\qquad
    \frac{51}{8\cdot850}<0.499(1/2-\tau/0.499)^6.
$$
This forces $C_6=o(1)$ on the close positions, as in cycle charges. The weighted profile bound there becomes $q\le850A+8192\epsilon+o(1)$ since $C_0\zeta\le\epsilon$.

In the first pass of [linear prism §4](../linear-prism.md) each of eight lists costs $A\le800\epsilon$. Including uncovered positions gives same-class skew error at most
$$
        \beta=5\,600\,000\epsilon,\qquad
             8(850\cdot800+8192)+2<5\,600\,000 .
$$
In the second pass each of four lists costs $A\le8\cdot129\beta$ since $2(68\epsilon+64\beta)<129\beta$. The full eligible centre error is therefore at most
$$
 4(850\cdot8\cdot129\beta+8192\epsilon)+4\beta+7\epsilon+64\beta
                         <3\,550\,000\beta .
$$
Apply [strict prism §2](../strict-prism.md) to conclude
$$
           P^2\le96\cdot3\,550\,000\beta+o(1)<(1/128-\zeta)^2
$$
for large orders. This proves (1) with the earlier transposition arguments as inputs.

The arithmetic and a grid check of the scalar inequality are in [check_triangle_ledger.py](check_triangle_ledger.py). These checks do not certify the asymptotic arguments.

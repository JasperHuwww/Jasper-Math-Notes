# Matched scores from a random prefix and repeated flips

[PROOF, provisional hand proof for independent audit] This combines the separate histories of [private probes](ramsey/private-probes.md) with the time allocation in [repeated flips §6](repeated-flips.md). The larger bound on individual history energies and the smaller bound on their **average** play different roles.

## 1. Statement

Use the half regime and $v=n/(1+N/n^2)$ of [symmetric prediction](symmetric-prediction.md). The matching at $b\in Y$ is $P_b:A_b\to B_b$ from rows to symbols. Put $g=2G-1$ on $X\times Z$ and
$$
          Q(a,b,c)=\frac2n\sum_{p\in A_b}g(a,P_b p)g(p,c).
$$
Take an arbitrary law on $(A,B,C)\in X\times Y\times Z$ with $(A,B)$ and $(B,C)$ atoms $O(1/n^2)$. Suppose
$$
     \limsup\frac{\max\{I(A;B,C),I(C;A,B)\}}{\log v}\le\gamma,
                    \qquad 0\le 3\gamma\le 1/10.
$$
Write $L=C_*=2a-a^2$, $a=2/\sqrt{\mathrm e}-1$, $L_0=.44853$, $d=3\gamma$. Then
$$
 \boxed{\quad\limsup|\mathbb E Q|\le T(\gamma)
   :=\sqrt{L(L+d)}+\sqrt{d(1-L-(1-L_0)(L+d))}.\quad}               \tag{1}
$$
Neither signed centre hypothesis is required. One can use $L=.380728$ as a rounded upper bound. Even $L_0=1/2$ works at a small cost, using only the positive activation for individual prefixes.

For any sublist of the original triangles
$(a,s,t),(r,b,t),(r,s,c)$ with all three outer pairs missing, weights in $[0,1]$ allowed, let $m$ denote its **own** total weight at $(a,b,c)$. For every fixed $\eta>0$ the weight of occurrences with
$$
               |Q|>T(\gamma)+\eta,\qquad m\le v^{\gamma+o(1)}
                                                                    \tag{2}
$$
is $o(n^3)$. Indeed keep one sign on a putative positive fraction in units of $n^3$ and normalize. At fixed $(a,b)$ or $(b,c)$ each internal label $s$ gives at most one triangle by Latin injectivity. This proves both marginal atom bounds. Each triple atom is at most $O(v^{\gamma+o(1)}/n^3)$, so divergence from the uniform product, which bounds both mutual informations, is at most $(\gamma+o(1))\log v$.

In particular the following are sufficient thresholds, with strict slack, for all but negligible original mass at the indicated scores to have $m>C v^\gamma$ for every fixed $C$. Here $L$ is rounded up.

| $L_0$ | $\gamma$ | upper bound on $T(\gamma)$ | threshold for $|Q|$ |
|---|---|---|---|
| $1/2$ | $1/111$ | $.499967$ | $1/2$ |
| $.44853$ | $1/107$ | $.499582$ | $.49997$ |
| $.44853$ | $1/3500$ | $.399877$ | $.4$ |
| $.44853$ | $1/80000$ | $.384665$ | $.385$ |

The first two rows improve the exponent $1/249$ of private probes at $1/2$. This gives no lower bound on the mass at any of the displayed scores.

## 2. A prefix with an observed time

Let $A$ be the input, $W=(B,C)$ the terminal observation, $x_A=g(A,\cdot)$ with the full uniform coordinate norm. Fix $0<\tau<2/3$, $0<\epsilon<1/2$. As in [noisy anchors §4](noisy-anchors.md), at each live prefix $H$ put
$$
    u_H=\mathbb E[x_A\mid H],\quad a_H=\|u_H\|^2,\quad
    j_H=\mathbb E[\|\mathbb E[x_A\mid H,W]-u_H\|^2\mid H].
$$
Draw a fresh uniform coordinate $z$ and append it together with a sign $j$ of conditional probability $(1+\epsilon j x_A(z))/2$. Charge the predictable amount $c(1-a_H)$ with $c=\epsilon^2/(2(1-\epsilon^2))$. Stop at accumulated charge $\tau\log v$ or at $M=\lceil 4\tau\log v/c\rceil$ steps, whichever is earlier. Pad with dummies.

At **all** prefixes the log likelihood ratio of the actual input posterior to prior is at most the charge so far plus $o_{\Pr}(\log v)$. Here are details of the uniform estimate. Expose $A$ for the log likelihood martingale. At a live prefix the conditional expectation of the log increment is at most $c\|x_A-u_H\|^2$ by the second derivative bound on the binary divergence as a function of its first sign mean. The centered increments are bounded, so the maximum absolute centered partial sum is $O_{\Pr}(\sqrt M)$ by the martingale maximal inequality. For the drift excess use
$$
     \|x_A-u_H\|^2-(1-a_H)=-2\langle x_A-u_H,u_H\rangle .
$$
If $\Sigma_H$ is the conditional covariance kernel of $x_A$ in the full coordinate measure, the conditional mean of the absolute inner product is at most $\|\Sigma_H\|_{\rm HS}^{1/2}$ by Cauchy. The posterior mean increment is $\epsilon j\Sigma_H(\cdot,z)/(1+\epsilon j u_H(z))$. Its conditional squared norm in expectation is at least $\epsilon^2\|\Sigma_H\|_{\rm HS}^2$. The total expected squared increments sum to at most one. Thus the sum of absolute drift corrections has expectation $O_\epsilon(M^{3/4})$ by Hölder. This proves the estimate.

Since the prior atoms are $O(1/n)$, at every deterministic prefix the posterior atom at the true input is at most $v^{\tau+\kappa}/n$ off joint probability $o(1)$ for every fixed $\kappa>0$, uniformly in the step index. Here and below a fixed overshoot $c$ is absorbed by using a smaller $\kappa$ first. It follows that
$$
                     \mathbb E(a_H-L_0)_+=o(1)                   \tag{3}
$$
uniformly. For $L_0=1/2$ take $I$ to be the whole part in [repeated flips §2](repeated-flips.md). The activation square is at least $1/4-o(1)$ by Jensen and the degrees, while the two misses cost $(1-\mathbb E a_H)/2$. The argument holds conditional on any positive mass of data values, giving (3). For $.44853$ one can use [private probes §2.1](ramsey/private-probes.md) directly. Explicitly, with $\kappa<1-\tau$ the $k=1$ case of repeated flips (1) gives positive and negative hinge bounds $(1-t)^2/2$ and $(1-t)^2$ up to vanishing errors. For the posterior sign $w$ at a uniform coordinate, $\mathbb Ew=o(1)$ even after a fixed positive mass restriction by degrees. Bound $(w-a_0)(w+b_0)$ from above by
$$
 (1+w)P_{a_0,b_0}(w)+(1-w)P_{b_0,a_0}(-w),\quad
    P_{a,b}(w)=(w-a)_+(w+b)/(1+w)
$$
with value zero at $-1$, $a_0=.064$, $b_0=.663$. On $[a,1]$ use 32 equal chords of this convex function. For $t_j=a+(1-a)j/32$, $s_j=1-(1+a)(1-b)/((1+t_j)(1+t_{j+1}))$, $s_{-1}=0$, put $D(a,b)=\sum_{j=0}^{31}(s_j-s_{j-1})(1-t_j)^2$. The resulting bound is $a_0b_0+D(a_0,b_0)/2+D(b_0,a_0)<.448518$ up to vanishing errors.

Failure to reach the target charge requires a sum of positive excesses in (3) at least $M/4$ on that path. Its probability is $o(1)$. Choose $\theta$ independently uniformly on $[0,\tau]$ and return as $U$ the time and the prefix immediately **before** the report whose charge covers $\theta\log v$, using the terminal prefix on uncovered levels. Given a prefix and the time, the event of its selection depends only on that prefix. Thus the conditional laws of $A,W$ there are the original prefix laws. In particular for every fixed $\kappa>0$
$$
                \Pr(\Pr(A\mid U)>v^{\theta+\kappa}/n)=o(1)         \tag{4}
$$
where the inner probability is evaluated at the true input. This follows from the simultaneous likelihood estimate and the accumulated charge before the crossing. Applying [repeated flips §6](repeated-flips.md) and separately (3) gives
$$
        \mathbb E a_U\le L+o(1),\qquad \mathbb E(a_U-L_0)_+=o(1).
                                                                    \tag{5}
$$
Only the first inequality uses the timing. For the second, prefix selection weights are bounded by $c/(\tau\log v)$ per step, with negligible uncovered probability.

At each live step the information gained about $W$ is at least $\epsilon^2 j_H/2$ by binary Pinsker, averaging over $W,z$ conditional on $H$. The chain rule and data processing give $\sum\mathbb E 1_{\rm live}j_H\le2I(A;W)/\epsilon^2$ over step indices. The conditional selection weight is at most $c(1-a_H)/(\tau\log v)$. Therefore, putting $a'_U=\min(a_U,L_0)$,
$$
      \mathbb E\frac{j_U}{1-a'_U}
             \le\frac{I(A;W)}{(1-\epsilon^2)\tau\log v}+o(1).      \tag{6}
$$
All constants here are for fixed $\epsilon,\tau$. The exceptional uncovered level is harmless since $1-a'_U\ge1/2$.

## 3. Restriction to the matching

Generate the transposed history $V$ privately from $C$ with terminal $(A,B)$ and full vector $y_C=g(\cdot,C)$. Conditional on $A,B,C$ the two histories are independent. If the mean score is negative, negate $y_C$ and all its predictions after generating the histories. Write
$$
   u=\mathbb E[x_A\mid U],\quad w=\mathbb E[y_C\mid V],\quad
   x^*=\mathbb E[x_A\mid U,B,C],\quad y^*=\mathbb E[y_C\mid V,A,B].
$$
Use $[Z]=\mathbb E (2/n)\sum_{p\in A_B}Z(p,P_Bp)$ with the row vectors evaluated at $z=P_Bp$ and the column vectors at $p$. Set $\delta=2\gamma/((1-\epsilon^2)\tau)$, with the parameters close enough to their limits that $\delta\le .11$.

For any bounded test of $(A,U,z)$ the active sum may be replaced by averaging over uniform $z$, with error $o(1)$. Indeed first average $U$ at fixed $A$, which is allowed since the history uses only $A$. At each $A=i$ apply the cut bound on $2H(b,z)-1$ with weights $n^2\Pr(A=i,B=b)$ and the averaged test. Similarly the transposed test uses $F$. Thus $[1]=1+o(1)$ and
$$
  [u^2]=\mathbb E a_U+o(1),\qquad
  \left[\frac{u(x^*-u)}{1-a'_U}\right]=o(1),\qquad
  \left[\frac{(x^*-u)^2}{1-a'_U}\right]\le\delta+o(1).            \tag{7}
$$
In the middle expression replace $x^*$ by $x_A$ by the tower property before applying the cut. In the last expression we retain the factor two from the matching restriction and use (6) on the full space. The transposed versions hold as well. In particular
$$
        [(y^*)^2]=[w^2]+[(y^*-w)^2]+o(1)\le L+\delta+o(1).
$$
Here the cross term vanishes by the middle argument without the denominator. This bound does not use a pointwise cap at $L$.

We have $[x_A y_C]=[x^*y_C]$ and $[u y_C]=[u y^*]$, the latter since $U$ given $A,B,V$ contributes no further information on $C$. Take a subsequence giving scalar limits
$$
      q=\lim [x_A y_C],\qquad r=\lim [u y_C],\qquad
      a=\lim\mathbb E a_U\in[0,L].
$$
Here $a$ is an energy. Thus $r^2\le a(L+\delta)$. For any real $\lambda$, subtract $\lambda u/(1-a'_U)$ from $y_C$ in the pairing with $x^*-u$. By (5), (7) and weighted Cauchy,
$$
 q-r\le \sqrt{\delta}\sqrt{1-a-2\lambda r+\lambda^2 a/(1-L_0)}.
$$
Indeed $[(1-a'_U)y_C^2]=1-a+o(1)$ and $[u^2/(1-a'_U)]\le a/(1-L_0)+o(1)$. Minimizing at $\lambda=(1-L_0)r/a$ for $a>0$ gives, with $s=r^2/a$,
$$
      q\le\sqrt{as}+\sqrt{\delta(1-a-(1-L_0)s)},\qquad
                      0\le a\le L,\quad 0\le s\le L+\delta .       \tag{8}
$$
At $a=0$ take $s=0$.

The right side is concave in $(a,s)$. At the top corner put $D=L+\delta$, $J=1-L-(1-L_0)D$. Both derivatives are nonnegative since $DJ\ge\delta L$ and $LJ\ge\delta(1-L_0)^2D$. For instance $.38<L\le.380728$, $.38<D<.491$, $J>.34$ suffice. Use the tangent plane at that corner, then send $\tau\uparrow2/3$ and $\epsilon\downarrow0$, to obtain (1). Enlarging $L$ to the rounded value is permitted by the same rectangle argument.

The proof does not identify a sign or force the existence of large scores. The information hypothesis is on the terminal pair before either private experiment.

## 4. A logarithmic power at the one-third score, without a centre condition

There is a second range, using [returned masks §6](returned-masks.md). Use the same law as in §1 and suppose
$$
     \limsup\frac{\max\{I(A;B,C),I(C;A,B)\}}{\log\log v}
                      \le \gamma,\qquad d=356\gamma\le 1/10.
$$
Now write $L=.2698$. Then
$$
       \boxed{\quad\limsup|\mathbb E Q|\le
           \sqrt{L(L+d)}+\sqrt{d(1-L-d)}.\quad}                   \tag{9}
$$
In particular for arbitrary surviving occurrence weights with their own remaining $m$, each of the following simultaneous events has weight $o(n^3)$, for each fixed $C>0$.
$$
 \begin{array}{c|c}
 |Q|\ge 1/3 & m\le C(\log v)^{1/70000}\\
 |Q|\ge .30 & m\le C(\log v)^{1/300000}\\
 |Q|\ge .28 & m\le C(\log v)^{1/3000000}
 \end{array}                                                       \tag{10}
$$
The three values on the right of (9) are below $.333058,.299806,.279168$, respectively. At $m\le(\log v)^{o(1)}$ each of the three absolute scores is at most $.2698$ up to vanishing errors in surviving mass. This last assertion uses (9) one orientation at a time and the same normalization as (2). All three events use a cap on the *remaining* multiplicity. There is no claim of a positive fraction at any of the scores without further input.

Here the history can be much simpler than the one in §2. Use
$$
       M=\left\lfloor\frac{\log\log v}{128\log 2}\right\rfloor
$$
independent uniform probes. Report the exact bit $x_A(z)$ at each, then choose the prefix length uniformly from $0,\ldots,M-1$, independently of all draws. Given any fixed length and sequence of coordinates the reports are a datum with at most $2^M\le(\log v)^{1/128}$ values, and the original prior of $A$ is unchanged. The mean energy is bounded by $L+o(1)$ by returned masks (7), uniformly in those coordinates. Including the coordinates and length in the history and averaging therefore gives $\mathbb E a_U\le L+o(1)$. The public coordinates are not counted as additional bits about the input. The chain rule and the same binary Pinsker argument with exact reports give
$$
               \mathbb E j_U\le 2I(A;B,C)/M.
$$
Use a second private history for $C$. On the active matching (7) holds in the unweighted form with squared error at most $d+o(1)$ since $512\log 2<356$. Thus with $a,r,q$ as in §3, $0\le a\le L$, $r^2\le a(L+d)$, and
$$
               q-r\le \sqrt d\sqrt{1-2\lambda r+\lambda^2 a}.
$$
Minimizing at $\lambda=r/a$ if $a>0$ gives $q\le\sqrt{Ls}+\sqrt{d(1-s)}$ for $s=r^2/a\le L+d$. For $a=0$ take $s=0$. The right side increases up to $L/(L+d)\ge L+d$, proving (9). The list application uses the same marginal and divergence estimates as in §1.

For example, let $\mathcal T$ be the original list, with $|\mathcal T|=(1/8+o(1))n^3$, and let $q$ now denote its mean score. For any one of the three rows of (10) with threshold $t$ and exponent $\gamma$, put $T=C(\log v)^\gamma$. Then in original occurrence units,
$$
  \frac1{|\mathcal T|}\sum_{\omega:\,Q(\omega)\ge t}
                 (m_{\rm orig}(\omega)-T)_+
       \ge \frac{q-t}{1-t}-o(1).                                 \tag{11}
$$
Indeed cap each high-score tip at $T$ in a new list and apply (10). The high-score mass before capping is at least the displayed right side since $Q\le 1+o(1)$ in mean positive excess by the matching degrees. In particular at $K_+^Y=o(1)$, [centre split (1)](centre-split.md) gives $q\ge1/3-o(1)$, so the $.30$ row retains at least $1/21-o(1)$ in this excess. The high threshold is the point here. The occupied-centre results at smaller scores in [matching quarter](ramsey/matching-quarter.md) give much larger powers and deletion fractions.

## 5. Checks

[DATA] [Rational tests](code/check_codex_symmetric_prediction.py) bound $\mathrm e$ by a truncated series with a tail estimate, check the 32 chords, and compare the four radicals in §1 by squaring twice with sign checks. [Noisy history tests](code/check_codex_repeated_flips.py) on 342 prefixes include two experiments with uncovered levels. They check the original joint marginal after selection, covariance updates and the charge inequalities with exact fractions, and the information inequalities to floating-point tolerance. [Returned mask tests](code/check_codex_returned_masks.py) verify the three rational margins in (10). No finite test certifies the cut replacements or the limiting atom bounds.

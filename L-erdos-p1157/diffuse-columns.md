# How accurately can a dispersed list predict a column?

[PROOF, provisional hand proof] We sharpen the common missing set argument of [fresh flip §2](fresh-flip.md) to weighted inequalities on every level set. They imply bounds with fixed positive losses for column prediction, including a lower bound for the squared error of a real approximation. Only the lower-tail inequality uses the half-density regime. We count sets on at most seven points, including Pasches.

## 1. Finite inequality

Write $F,G,H$ for the occupied $XY,XZ,YZ$ pairs of a partial Latin table $E$, with parts of size $n$. Let $N$ count unordered sets of four distinct entries on at most seven points and put $R=1+N/n^2$. The $z$-matching is $M_z:X\to Y$, a partial bijection. For distinct $i,j\in Y$ let $e(i,j)$ count common $z$ at which both opposite cells are occupied. Define $\tilde e(x,x')$ on distinct rows in the same way. Each ordered starting pair identifies its four-set, so either ordered sum is at most $12N$.

Take any subprobability $\pi$ on columns of total mass $b$, and put
$$
 p(x)=\sum_i\pi_i F(x,i),\qquad
 D(\pi)=\sum_i\pi_i^2 + n^{-1}\sum_{i\ne j}\pi_i\pi_j e(i,j).
$$
Use uniform integrals on each part. For every $U\subset X$,
$$
       \boxed{\quad \left(\int_U p\right)^2
                  \le 2\int_U p(b-p)+D(\pi).\quad}              \tag{1}
$$
In fact let $m_z$ be the weight of the matching restricted to $U$. Then $\int m_z=\int_U p$. In the ordered square sum of $m_z$, a missing cross to the row $x$ of the first edge costs at most $b-p(x)$ times the weight of that edge. Each such edge at row $x$ is used at just one $z$ for its column. Sum in both orders, charging repetitions and both positive crosses to $D(\pi)$, then apply Jensen. One may replace $1_U$ by any $[0,1]$ weight by level sets and Jensen. One may also replace the square on the left by $\int m_z^2$.

## 2. Transfer to the lower tail

Take a sequence with $|E|/n^2\to1/2$ and $N=o(n^3)$. Let $\pi=\pi_\omega$ now be a probability on columns depending arbitrarily on a random parameter. Draw $i$ from this law. Assume
$$
              \Pr(i=j)\le C/n,\qquad
              \max_{\omega,j}\pi_\omega(j)\le1/l,\qquad R/l=o(1).
                                                                    \tag{2}
$$
Then the following hold simultaneously in the sense that the expectation over $\omega$ of the supremum of each positive violation tends to zero:
$$
 \begin{split}
           \left(\int_U p\right)^2 &\le 2\int_U p(1-p)+o(1),\\
           \left(\int_U (1-p)\right)^2 &\le 4\int_U p(1-p)+o(1).
 \end{split}                                                       \tag{3}
$$
Also $\int p=1/2+o_{L^1}(1)$. The first inequality uses $\mathbb E D(\pi)\le (1+12CN/n^2)/l$. For the other statements use [half cap §7](half-cap.md). All three shadows have vanishing cut discrepancy from half, hence vanishing mean absolute degree error, and
$$
     F(x,i)+F(M_z^{-1}i,M_z x)=1
$$
except on $o(n^3)$ triples with both matching values defined. The marginal bound handles the degree estimate for $\int p$.

For a fresh uniform $z$, transport the column list to rows by $M_z^{-1}$, dropping inactive columns. Thus the weight $\rho_z(u)$ equals $\pi(M_z u)$ where defined and zero elsewhere. Write
$$
  b_z=\sum_i \pi_i H(i,z),\quad
  r_z(y)=\sum_u\rho_z(u) F(u,y),\quad
  J_z=M_z(U\cap\operatorname{dom}M_z),\quad a_z=\int_{J_z}r_z.
$$
Apply (1) with the two parts exchanged. Divide by $b_z$, setting all quotients with zero denominator to zero. This gives
$$
   \int_z a_z^2/b_z
     \le 2\int_z\int_{J_z} b_z\,\phi(r_z/b_z)
            +\int_z\widetilde D(\rho_z)/b_z,\qquad
                  \phi(u)=u(1-u).                                \tag{4}
$$
The mean last term is $o(1)$. Indeed $\widetilde D\le b_z^2$ and $\mathbb E_{\omega,z}\widetilde D\le (1+12N/n^2)/l$ since each row atom is at most $1/l$ and averages at most $1/n$ over $z$ for each $\omega$. Use $\widetilde D/b_z\le\sqrt{\widetilde D}$. No lower bound on $b_z$ is needed.

For $x\in X$ put
$$
   d_x=\int_z G(x,z)b_z,\qquad
   c_x=\int_z G(x,z)r_z(M_z x).
$$
Then
$$
       d_x=1/4+o_{L^1(\omega,x)}(1),\qquad
       c_x=(1-p(x))/4+o_{L^1(\omega,x)}(1).                        \tag{5}
$$
Indeed $\int_z G(x,z)H(i,z)$ differs from $1/4$ by $o(1)$ in mean absolute value over uniform $x,i$. Replace $G$ at cost at most twice its cut discrepancy in mean over $x$ for each $i$, then use the degrees of $H$. This error also vanishes under the marginal in (2). For $c_x$ use the flip first, paying the same domination factor $C$ on triples. These estimates hold before any choice of $U$. In addition $\int_z b_z=1/2+o_{L^1(\omega)}(1)$.

By Cauchy the left side in (4) is at least $(\int_U c_x)^2/\int_z b_z$. Its first right-hand term is at most $2\int_U d_x\phi(c_x/d_x)$ by concavity, changing variables along $M_z$ and averaging in $z$ at fixed $x$. Substitution of (5) gives the second line of (3). All errors are uniform in the tested set. In particular no uniformity of the transported conditional profiles in the individual matching is needed.

## 3. Binary predictions

For $d=|U|/n$, Jensen in (3) gives
$$
        \frac{d^2}{4+d}-o(1)\le\int_U p
                   \le \frac{2d}{2+d}+o(1).                      \tag{6}
$$
For example with $m=\int_U p$, the upper test gives $m^2\le2m-2m^2/d+o(1)$. A positive deviation above the claimed root has square bounded by the positive error. The lower test applies to $1-p$ with constant four.

For any predictor of the random column based just on $\omega$, take $U$ its set of ones. Its conditional normalized Hamming loss is $\int p+d-2\int_U p$. By (6) this is at least
$$
 \max\left\{\tfrac12+d-\frac{4d}{2+d},
             d-\tfrac12+\frac{2(1-d)^2}{5-d}\right\}-o(1).
$$
The second function increases, and the first decreases at least up to $d=2\sqrt2-2$. Their only intersection in $[0,1]$ is the root $d_0$ of $2d^3-3d^2+11d-6=0$, with $0.60501<d_0<0.60502$. Thus the minimum is
$$
          D_*=\tfrac12+d_0-\frac{4d_0}{2+d_0}>0.176.            \tag{7}
$$
This bounds the optimal conditional loss from below up to a vanishing mean positive shortfall. In particular predicting a constant number of selected coordinates per column is a different task from predicting an entire column on average.

## 4. Squared loss and the endpoint distributions

For $0\le c\le1$ take $U=\{p>c\}$ in the first test of (3). Then
$$
      \int p(p-c)_+ \le (1-c)m-m^2/2+o(1)\le(1-c)^2/2+o(1).
$$
Similarly the second test at $\{p<c\}$ gives
$$
                         \int(1-p)(c-p)_+\le c^2+o(1).           \tag{8}
$$
In the second line the intermediate quadratic is $c m'-(m')^2/4$ for $m'=\int_{\{p<c\}}(1-p)$. Consequently, for any fixed nonnegative increasing convex function $u$ on $[0,1]$ with $u(0)=0$ and bounded slopes,
$$
 \int p\,u(p)\le \int_0^1 u(t)\,dt+o(1),\qquad
 \int (1-p)\,u(1-p)\le 2\int_0^1 u(t)\,dt+o(1).                 \tag{9}
$$
Indeed approximate by convex piecewise linear interpolation and write this as a nonnegative sum of hinges of bounded total coefficient. These are inequalities under the size-biased laws with their masses retained.

Choose $0<a<b<1$ so that the measure
$$
       d\lambda(t)=1_{[0,a]}(t)\frac{2\,dt}{1-t}
                         +1_{[b,1]}(t)\frac{dt}{t}              \tag{10}
$$
has mass one and mean half. Equivalently $b=e^{-1}/(1-a)^2$ and $2(-\log(1-a)-a)+1-b=1/2$. There is a root $0.16845<a<0.16846$ with $0.5320<b<0.5321$, by opposite endpoint signs. Apply (9) first with $u(t)=(t-a)(t-b)/t$ above $b$ and zero below, then with $u(t)=(t-(1-b))(t-(1-a))/t$ above $1-a$ and zero below. Each is increasing and convex, since the nonzero branch has positive derivative at its starting point and nonnegative second derivative thereafter. With $P(t)=(t-a)(t-b)$ the result is
$$
                 \int P(p)\le\int P(p)_+
                      \le\int P(t)\,d\lambda(t)+o(1).
$$
Since the mass and first moments agree up to $o(1)$,
$$
 \begin{split}
  \int(p-1/2)^2
    &\le 2(-\log(1-a)-a-a^2/2)+(1-b^2)/2-1/4+o(1)\\
    &= b-b^2/2-a^2-1/4+o(1) <0.1122+o(1).                       \tag{11}
 \end{split}
$$
In particular predicting $F(x,i)$ by **any real value** based on $(\omega,x)$ costs at least $0.1378-o(1)$ in mean squared error, since the optimal prediction is $p$. For the sign $2F-1$ the lower bound is $0.5512-o(1)$. As in §2 the positive part of the conditional shortfall tends to zero in mean.

The bound before rounding in (11) optimizes exactly the two scalar set inequalities in (3) and the mean constraint. For the law (10), the measure with density $t$ relative to $\lambda$ has Lebesgue density at most one, since $2a/(1-a)<1$. The measure with density $1-t$ relative to $\lambda$ has Lebesgue density at most two, since $(1-b)/b<2$. Thus a restriction of the first measure of mass $m$ costs at least $m^2/2$ against $1-t$, and a restriction of the second of mass $m'$ costs at least $(m')^2/4$ against $t$. Fill from the appropriate endpoint with maximal density to see these minima. This proves both inequalities, also for randomized restrictions. There is no assertion that (10) can be realized by actual Latin columns.

## 5. What can be stored in a short list

Let $v=n/R$. Use any fixed $\Delta<D_*$ for binary predictors or $\Delta<0.1378$ in squared loss for $F$. For any family of $K=o(v)$ prediction vectors, only $o(n)$ actual columns have distance at most $\Delta$ to even one vector, measuring distance by the corresponding mean loss. Otherwise take a uniform covered column and group by one nearest prediction. The probability of a group of size less than $\sqrt{Rn/K}$ is $o(1)$. Discard these groups and take the group as $\omega$ in (2). The positive fraction covered contradicts §3 or §4. The same argument applies after any permutation of the parts. In particular at $N=O(n^2)$ even a list of $o(n)$ vectors misses almost all columns at these accuracies.

For a possibly randomized message $W$ about a uniform column $i$, let $\hat f_W$ be any decoded vector. In bits we have the following rate bound. With $D=D_*$ or $0.1378$ respectively, if the mean distortion is $\Delta$, then
$$
             I(i;W)\ \ge\ (1-\Delta/D-o(1))\log_2 v.             \tag{12}
$$
To prove it set $l=R\exp\sqrt{\log v}$. Given the message, label a column heavy when its conditional atom exceeds $1/l$. The heavy list has size at most $l$. Write $\alpha$ for the unconditional mass of heavy columns. By the entropy chain rule
$$
              I(i;W)\ge\alpha\log_2(n/l)-1 .
$$
On any subsequence where $1-\alpha$ is bounded below, discard atom-light events on messages where their conditional mass is less than $\sqrt{R/l}$. This loses $o(1)$ overall. Restrict to the remaining light events and use their conditional posterior in (2), with atom denominator $\sqrt{lR}$. The marginal domination holds because we retained constant probability. Thus $\Delta\ge (1-\alpha)D-o(1)$, which is also true if $1-\alpha\to0$. This proves (12).

For instance, on a positive fraction of columns, a real matrix of rank $r=o(\log v)$ cannot approximate $F$ to squared error bounded strictly below $0.1378$ per column. Such approximating columns have normalized norm at most two. A fixed sufficiently fine net in their linear span uses at most $\exp(O(r))=o(v)$ vectors, by packing disjoint balls. A bound on the **average** error with the same strict slack on a positive fraction also suffices, by keeping a further positive fraction. At rank $r$ over $\mathbb F_2$ use $2^r$ predictions directly for Hamming loss. These are obstructions at fixed noise. The exact support estimates of [shadow rigidity](shadow-rigidity.md) can be stronger when errors tend to zero.

[DATA] [Local checker](code/check_codex_diffuse_columns.py) enumerated all 11,813 labelled partial Latin squares of orders one through three, testing 318,273 weighted laws and 94,352 transfers before the asymptotic replacements. It also checked the adjacent identities, score couplings and correction losses on 19,734 two-colour laws, including all full boards and colourings up to order three, and tested the scalar brackets by rational bounds. These are finite bookkeeping checks.

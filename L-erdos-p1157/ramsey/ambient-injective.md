# Separating the variables at a two-edge cut

[Local proof modulo ambient networks and its inputs, provisional, priority independent review. The strict loss below concerns a diagram count only.]

## 1. Guaranteed injective mass for every simple diagram

Use the notation of [ambient networks](ambient-networks.md). Let $G$ be simple and let $N_G^\circ$ require different edge variables within each axis. Write $b$ for the number of unordered pairs of different edges in a common binary flow class. If $b=0$ the sharp raw constant $2^{-A}$ also holds for this count. If $b>0$, there are full tables with the same near-half and sparse-pivot properties and
$$
          N_G^\circ(T)/n^{1+l/2}\ \ge\ 2^{-A}\frac{3}{16b}-o(1).          \tag{1}
$$
This lower bound is for each fixed $G$.

Start with the tagged construction, counting only assignments with different base values for different classes as in [ambient networks §8](ambient-networks.md). Add an extra fibre of order $q$, a power of two. At each ordered base cell choose an independent uniform vector in this binary fibre, and require the sum of the three extra coordinates to equal that vector. This is a full Latin lift. Pull back the mark, preserving its density and normalized wholly marked counts including repetitions, since the pivot and both free inputs can always be lifted independently.

Each side of each two-edge cut contains a vertex with a singleton class triple. Indeed the side opened at its two external slots is a nonempty network. If it has only $\Theta$ cores, an innermost one has two bare internal parallel edges, impossible in the simple graph. Its simple-core vertices keep their singleton property after rejoining the rest, by §8 there. A duplicate pair lies wholly on one side.

For a fixed generic assignment, the total of the extra shifts is zero with probability $1/q$. Given this condition, for each cut the sum on one side is uniform, since the two sides each contain an independent singleton and no duplicate is split. Whenever the total vanishes, there are $q^{1+l/2}$ extra lifts by spanning tree elimination. A pair of equivalent edges receives different extra values exactly when the corresponding cut sum is nonzero. Other edges on an axis already differ in base value. The union bound therefore retains normalized mass at least $q^{-1}(1-b/q)$ times the generic count in expectation. Choose a power of two in $[2b,4b)$ and take one realization attaining the mean or better. This proves (1).

## 2. Two copies of a cut intercalate

Let $G_*$ be two properly coloured copies of $K_4$ joined across a cut of colour $Z$ as in [ambient networks §1](ambient-networks.md). We study the case where the sole prescribed sparse pivot is $Z$. There are sequences attaining the lower bound and every admissible sequence satisfies the upper bound in the following comparison of limiting constants:
$$
              \frac{49}{512}
         \ \le\ \sup\limsup N_{G_*}^\circ(T)/n^5
         \ \le\ \frac18-10^{-5}.                                      \tag{2}
$$
Section 7 strengthens the upper bound in (2) to $1/8-1/50000$. The raw sharp constant is $1/8$. Thus the injective convention can genuinely change the answer even in a simple diagram. The result uses one fixed pivot, with no sparsity requirement on the other two. The upper proof is inspired by the moving-label test of [intercalate cube §4](../intercalate-cube.md), using mixing on the unmarked shadow to compare a one-step and a two-step sample.

For the lower bound add **one** bit to the tagged table, with a deterministic extra shift. Project binary base values on the $X,Y$ axes to their first three bits $x,y$. The shift at their cell is
$$
            f(x,y)=\sum_{i\le j} x_i y_j+
                      \sum_{\{i,j,k\}=\{1,2,3\},\ j<k}x_i y_j y_k .
$$
For each difference $d$ the sum of $f$ on $\{x,x+d\}\times\{y,y+d\}$ with multiplicities is
$$
              \sum_i d_i+\sum_{i<j} d_i d_j+d_1d_2d_3=1_{d\ne0}.
$$
The mixed terms in the second sum defining $f$ cancel in pairs. In a base flow both copies close as binary intercalates. Conditional on the common cut value, their differences are independent uniform after projection. This follows by choosing in each copy a free row and the other label independently, the difference being the sum of the cut label and that other label. Thus with probability $49/64$ both side sums are one. Removing nongeneric base flows changes this by $O(1/M)$, and each generic flow has the same normalized old fibre count $1/8$. The total new shift vanishes and the two cut bits must differ. All other same-axis pairs already have distinct base values. This proves the claimed lower value.

## 3. What an almost maximal off-diagonal count would imply

Use $D=T\setminus E$. By the marked-role argument on the original diagram, $N^\circ_{G_*}(T)$ differs from $N^\circ_{G_*}(D)$ by $o(n^5)$. Write $H_s:X\to Y$ for the partial matching in $D$ of label $s$, and $d_s=|\operatorname{dom}H_s|/n$. On the opened $K_4$ put
$$
     M_{su}= n^{-2}\#\{(x,t): H_t H_s^{-1}H_t(x)=H_u(x)\},             \tag{3}
$$
requiring all evaluations defined. The two diagonal cells have labels $s,u$, and the other two have label $t$. Swapping the two diagonal cells gives $M_{su}=M_{us}$. Consequently the injective normalized count on $D$ is at most
$$
                 V=\mathbb E_s\sum_{u\ne s} M_{su}^2 .
$$
Write $w_s=\sum_u M_{su}$ and choose $r(s)\ne s$ maximizing $M_{su}$ off the diagonal, with maximum $m_s$. Uniformly $w_s\le d_s/2+o(1)$. Indeed choose the cell of label $s$ first, then a cell of label $t$ in its row. The total row-degree excess above $n/2$ is $o(n^2)$ by the tested shadow estimate. Hence
$$
          V\le\mathbb E_s m_s w_s
           \le\min\{\mathbb E_s d_s^2/4,\ \mathbb E_s m_s/2\}+o(1).
$$

Suppose along a subsequence $V\ge1/8-\gamma-o(1)$ for $\gamma=10^{-5}$. Below each numerical upper or lower estimate permits a vanishing additive error. Since $\mathbb E d_s\le1/2+o(1)$, we have
$$
       \mathbb E d_s^2\ge1/2-4\gamma,\quad
       \mathbb E d_s(1-d_s)\le4\gamma,\quad \mathbb E m_s\ge1/4-2\gamma.
$$
Let $L=\{s:d_s\ge1/2\}$, $a=|L|/n$ and $\mu=\mathbb E_s 1_L(s)(1-d_s)$. By rounding,
$$
       \mathbb E|d_s-1_L(s)|\le8\gamma,\quad
          |a-1/2|\le12\gamma,\qquad \mu\le8\gamma.                       \tag{4}
$$
In particular $.49\le a\le.51$. In counting the successes in $\mathbb E m_s$ keep only $s,t\in L$. This loses at most $4\gamma$ for $s$ by the row bound and $8\gamma$ for $t$ because the first $H_t(x)$ must exist. The remaining success mass is at least $1/4-14\gamma$ with the original denominator $n^3$.

Extend each $H_s$ to a permutation between the two parts, using the same notation. Set $Q_s=H_s^{-1}H_{r(s)}$ on $X$. Write $d$ for normalized Hamming distance and $\mathrm{fix}$ for the fraction of fixed points. With $s,t$ now independent uniform in $L$, put
$$
       \lambda=1-\Pr_{s,t,x}(\text{original success in (3) at }u=r(s))
                   \le120\gamma.
$$
Indeed $a^2\lambda\le a^2-1/4+14\gamma$ by the preceding estimate. We obtain
$$
        \mathbb E d((H_s^{-1}H_t)^2,Q_s)\le\lambda,\qquad
        \mathbb E\mathrm{fix}(Q_s)\le\lambda+\mu/a .                    \tag{5}
$$
For the latter bound a successful output at $x$ belongs to the original matching $H_{r(s)}$. If the original $H_s$ is defined there, the two distinct labels cannot agree.

## 4. Permutation comparisons

Let $o,s,t,j,k$ denote independent uniform labels from $L$. Put $P_s=H_o^{-1}H_s$ and $Q=Q_o$. The following comparisons use bi-invariance of $d$ and independent labels before any fitting. First
$$
 \begin{split}
 \mathbb E d(Q_s,Q_t^{-1})&\le2\lambda,&
 \mathbb E d(Q_s,Q_t)&\le4\lambda,&
 \mathbb E d(Q^2,I)&\le6\lambda,\\
 \mathbb E d(P_s^2,Q)&\le\lambda,&
 \mathbb E d(P_s Q,Q P_s)&\le2\lambda .
 \end{split}
$$
For the first comparison interchange $s,t$ in (5), then use a third independent label to obtain the second. The last comparison uses $P_s^2$ in place of $Q$.

In the next two bounds the order of the factors matters:
$$
 \mathbb E d(P_sP_t,Q P_tP_s)\le7\lambda,\qquad
 \mathbb E d(P_jP_sP_t,P_sP_tP_j)\le22\lambda.                           \tag{6}
$$
Indeed $P_s^{-1}P_t$ is within mean error $\lambda$ of $Q_sP_t^{-1}P_s$ by (5). Replace $Q_s$ by $Q$, then $Q$ by $P_t^2$, costing $4\lambda+\lambda$. Multiply on the left by $P_s^2$ and replace that square on the right side by $Q$, another $\lambda$. For the second comparison apply the first twice to reach $QP_s QP_tP_j$, commute $P_s$ and $Q$, and remove $Q^2$. The total is $(14+2+6)\lambda$.

## 5. Sampling on the actual shadow

For each $o$ let $K$ be the transition kernel of $x\mapsto P_j x$ for uniform $j\in L$, written as a density on uniform $X^2$. It is doubly stochastic in probability units. Write $K_0$ for the same kernel restricted to original entries of $H_j$, using the completed $H_o^{-1}$ for reindexing throughout. Then $0\le K_0\le1/a$ by Latin uniqueness and $\mathbb E(K-K_0)=\mu/a$.

Uniformly in $o$,
$$
               \|K-1\|_\square\le60\gamma,\qquad
               \|K^2-1\|_1\le300\gamma,                                \tag{7}
$$
in probability units, with $K^2$ denoting composition. For the first bound $aK_0$ is the reindexed actual shadow of the active labels. It is dominated by the complementary board of $E$, which has cut discrepancy $o(1)$ from half by [ambient peeling §3](ambient-peeling.md). Their mass difference is $1/2-a+\mu+o(1)$. For a rectangle of mass $p$ the signed difference for $a(K-1)$ lies between
$$
      (1/2-a)p-(1/2-a+\mu)-o(1)
      \quad\text{and}\quad (1/2-a)p+\mu+o(1).
$$
Hence $(|a-1/2|+\mu)/a+o(1)$ suffices. For the second bound write $K^2-1=(K-1)K_0+(K-1)(K-K_0)$. For fixed last argument of $K_0$, take the sign of the first term in the first variable and use $0\le K_0\le1/a$. Integration of levels costs $2\|K-1\|_\square/a$. The other term has $L^1$ norm at most $2\mu/a$ by column sums. This gives (7).

Take independent uniform $x\in X$ and independent $o,s,t$. Fit a label $r\in L$ by
$$
                     P_r x=P_sP_t x .                                 \tag{8}
$$
Require the three evaluations of $H_t,H_s,H_r$ in this equation to be on original entries. Call this event $F$. The solution is unique if it exists. For a fixed $o$, the two-step endpoint lies in the actual set $\{P_r x:r\in L,\ H_r(x)\text{ original}\}$ with probability at least $a-\mu-300\gamma$, by (7). Lose at most $2\mu/a$ for the first two evaluations, so
$$
                            \Pr(F)\ge a-400\gamma.                      \tag{9}
$$
Crucially the sublaw on $(o,x,r)$ retained by $F$ is dominated by the independent uniform law on $L\times X\times L$. At fixed $o,x,t,r$ the last actual evaluation of $H_s$ in (8) determines at most one $s$ by Latin uniqueness, giving probability at most $1/|L|$ for each proposed $r$. The same domination holds on appending independent $j,k$.

## 6. Transporting the fitted equation

Write $W=P_sP_t$. On $F$ we have $P_r x=Wx$. The following comparisons charge failure in the original probability, with no division by $\Pr(F)$.

* At $b=P_j x$ we have $P_r b=QW b$ except for mass at most $29\lambda$. Indeed $P_rP_j x=Q P_jP_r x$ costs $7\lambda$ using the domination in §5. Substitute (8) and commute $P_j$ past $W$ at cost $22\lambda$ by (6), dropping $F$ to bound that error.
* At $b=P_jP_k x$ we have $P_r b=W b$ except for mass at most $66\lambda$. Here $\mathbb E d(P_rP_jP_k,P_jP_kP_r)\le22\lambda$ by (6) in the dominating law. Use (8) and move both $P_j,P_k$ past $W$ at cost $44\lambda$ in the full law. The permutation $P_k$ preserves uniformity of the evaluation point for the comparison at $P_j$.

By (7), the last failure estimate transfers to independent uniform $b$ with error at most $300\gamma$. Indeed at fixed $o,x,s,t$ the test is bounded by one, and integrating the absolute kernel error over $x,b$ suffices. Transfer back to the one-step sample using $K_0\le 1/a$ and $\mathbb E(K-K_0)=\mu/a$. Thus
$$
      \Pr(F,\ P_r P_j x\ne WP_j x)
                  \le (66\lambda+300\gamma+\mu)/a .
$$
Together the one-step comparisons force $WP_j x$ to be fixed by $Q$, up to the two error bounds. Drop $F$ in counting this last event. Given $o,s,t,j$ the point $WP_j x$ is uniform, so (5) applies. This yields
$$
       \Pr(F)\le 30\lambda+(66\lambda+300\gamma+2\mu)/a
           \le\big(3600+8236/.49\big)\gamma<.205 .
$$
This contradicts (9), which gives at least $.486$ asymptotically. The argument allows vanishing errors throughout and completes (2).

The proof uses only a tested shadow majorant for the bounds on $D$ after the marked-role deletion. In particular for the upper estimate one can replace the injective test by requiring only that the two joining labels be distinct.


## 7. A stronger argument without a mixing hypothesis

The following replaces §§5–6 and improves (2) to $1/8-1/50000$. It also works separately for any family of disjoint partial matchings. Take any nonempty family with $an$ labels $L$, one partial matching per label on two parts of size $n$. Keep the setup of (5), with each target $r(s)$ a different label of the partial Latin table, possibly outside $L$. Let $\mu=n^{-2}\sum_{s\in L}(n-|\operatorname{dom}H_s|)$ and $\lambda$ be the exact original failure probability on $L\times L\times X$, before completing the matchings. Then
$$
                  \left(\frac{(a-\mu)^4}{a^3}\right)^2
                            \le 96\lambda+\mu/a .                      \tag{10}
$$
In particular for full disjoint matchings $\lambda\ge a^2/96$. All quantities here are finite.

Take the same fit (8), using the actual restrictions of §5, and put $p(o,x)=\Pr(F\mid o,x)$. The one-step and two-step samples starting at $x$ have respective unrestricted densities $K(x,b)$ and $K^2(x,b)$. The actual versions are $K_0(x,b)$ and $K_0^2(x,b)$, as in §5, and both are bounded by $1/a$ since $K_0$ is substochastic. Therefore
$$
          L_{o,x}(b)=aK_0(x,b)K_0^2(x,b)
$$
is a common subdensity of the two laws, of mass exactly $p(o,x)$. Indeed $aK_0$ is the indicator that the target label can be fitted on an original entry. No approximation in cut norm is used.

Moreover $\mathbb E p\ge(a-\mu)^4/a^3$. To see this, count ordered four-cycles with repetition in the union of the actual matchings, of density $a-\mu$. By two applications of Cauchy their normalized number is at least $(a-\mu)^4$. With starting row $x$, take the first column by $H_t$, the other row by $H_o^{-1}$, the last column by $H_s$ and check the last edge at row $x$. This gives a fit since restricting $H_o$ to original entries is allowed for the lower bound. Latin uniqueness and the actual edges recover all vertices of the cycle from $o,x,t,s$. Divide by $a^3 n^4$.

Given $o,x,s,t$ on $F$, test the two predictions of §6 against the common subdensity. The total joint mass is $\mathbb E p^2$ since the subdensity depends only on $o,x$. Each prediction error on this subdensity is bounded by the corresponding unrestricted calculation, respectively $29\lambda,66\lambda$. For the fixed-point term drop $F$ and dominate by the full one-step law to use (5). Jensen now gives
$$
        (\mathbb E p)^2\le\mathbb E p^2\le
                     29\lambda+66\lambda+\lambda+\mu/a .
$$
This proves (10).

Use §3 with $\gamma=1/50000$. The same rounding estimates hold, with $a\ge.49$, $\mu\le8\gamma$, $\lambda\le120\gamma$, up to vanishing errors. The left side of (10) is at least $(a-4\mu)^2\ge(.49-32\gamma)^2>.239$, whereas the right side is at most $(96\cdot120+8/.49)\gamma<.231$ in the limit. This proves the improvement. The only use of shadow control in this version is the original row bound of §3.

## 8. Finite checks

[Finite checker](check_ambient_injective.py) verifies the 512 projected bit identities. For the lifted order-16 Latin factor, in each row the counts in (3) before division by $16^2$ are 32 on the diagonal, 224 at the opposite bit, zero elsewhere, giving off-diagonal second moment $49/64$. Across the factor and 30 small test boards it checked 103,660 rectangle tuples. On the latter boards it verified 11,918 fitted records, the domination on the fitted slots, 528,352 two-step tests, 4,423 overlap comparisons and the two numerical choices of $\gamma$ in exact arithmetic. These checks cover finite instances and do not certify the asymptotic inputs.


## 9. Comparison with the parallel argument

The newer [label transport §§1–5](../label-transport.md) of the BES session reports the stronger upper bound $1/8-1/1200+o(1)$ in (2), by weighting labels by domain size and comparing the fitted and predicted label laws. Its [predicted labels](../predicted-labels.md) also treats other choices of pivots qualitatively. The tagged construction in §2 supplies the lower example for both treatments. The finite family statement (10) is independent of the tested-shadow estimate, and remains a separate consequence. For the common signed-table application see the combined proof in [signed returns §7](signed-returns.md).


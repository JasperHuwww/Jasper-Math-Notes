# Arbitrary quarter deletion from the opposite matching

[JOINT PROOF, provisional hand proof with a rational certificate for the scalar implication] Work in the half regime of [centre split §1](../centre-split.md) with $N=o(n^3)$ and $K_+^Y=o(1)$. We use no hypothesis about $K_-^Y$, the arm deviation, the monochrome probability, a spectral rate or $N/n^2$. The new step compares the deletion rate conditioned on a matching with the deletion rate at the initial vertex **in the other orientation**. The first signed baseline also admits a row-dependent shift.

## 1. Statement

Use all $M_0=(1/8+o(1))n^3$ original occurrences
$$
   \xi=((a,s,t),(r,b,t),(r,s,c)),\qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $m(\omega)$ for the full multiplicity of the outer tip $\omega=(a,b,c)$, $Q_Y(\omega)$ for its original score in [cycle bias §1](cycle-bias.md) and $v_*=n/(1+N/n^2)\to\infty$. If $0\le e<1$, $\kappa,\gamma\ge0$ and
$$
       (1-e)\max(\kappa,2.738\sqrt{\gamma})+.501(e-.25)<.001,     \tag{1}
$$
then for each fixed $C_*>0$
$$
    \boxed{\quad\liminf_n M_0^{-1}
           \sum_{\omega:\,Q_Y(\omega)>\kappa}
           (m(\omega)-C_*v_*^\gamma)_+>e.\quad}                   \tag{2}
$$
Consequently after **any fractional deletion** of at most $e+o(1)$ of the original occurrence mass, a positive fraction of the original mass remains on tips with that score threshold and **remaining** multiplicities greater than $C_*v_*^\gamma$. A unit of deletion decreases the excess by at most one. For each fixed multiplier the guarantee is uniform over masks. For $\gamma>0$ one may round the threshold up by increasing the fixed multiplier.

| $e$ | $\kappa$ | $\gamma$ |
|---:|---:|---:|
| .15 | .06 | $1/2100$ |
| .20 | .0325 | $1/7200$ |
| .225 | .017 | $1/25000$ |
| .24 | .0078 | $1/125000$ |
| **.25** | **$1/760$** | **$1/4300000$** |
| .251 | $1/1510$ | $1/17000000$ |
| .25195 | $1/36000$ | $1/10^{10}$ |
| .25199 | $1/250000$ | $1/(5\cdot10^{11})$ |

With the coefficient $2.867$ from [joint profiles (2)](joint-profiles.md) in place of the sharper [balanced columns (7)](balanced-columns.md), the argument proves (1) with that replacement. At a quarter one can then take $\kappa=1/760$ and $\gamma=1/4700000$.

## 2. Matching deletion rates and the opposite initial vertex

Use the original law $\mathbb E_\xi$, and any common mask $D\in[0,1]$ for omission, $R=1-D$. Let $e=\mathbb E_\xi D$ up to vanishing errors. For axis $X$ the actual occurrence is an arc $r\to a$ in the matching at $t$. For axis $Z$ it is an arc $t\to c$ in the matching at $r$. In each orientation $J$ write $q_J$ for the conditional agreement given the matching and its arc, $\pi_J$ for the analogous probability of three equal signs, $\epsilon_J=2\mathbb E_\xi\pi_J/3$ and $u_J=\mathbb E_\xi D(1-q_J)$. Use
$$
                  d_i^X=\mathbb E_\xi[D\mid r=i],\qquad
                  d_i^Z=\mathbb E_\xi[D\mid t=i] ,
$$
zero on empty fibres. These deletion rates with superscripts are separate from the signed biases $d_i(j)$. Define
$$
 B(d)=d-1/3+\tfrac13\max\{(1-2d)_+^2,1-3d\}
      =\begin{cases}
        0&0\le d\le1/4,\\
        (4d^2-d)/3&1/4\le d\le1/2,\\
        d-1/3&1/2\le d\le1.
       \end{cases}
$$
Then in **uniform** vertex averages
$$
       \epsilon_X+u_X\ge\mathbb E_t B(d_t^Z)-o(1),\qquad
       \epsilon_Z+u_Z\ge\mathbb E_r B(d_r^X)-o(1).                 \tag{3}
$$

Here is the first comparison. At $t$ consider the cycle law of [cycle bias §2](cycle-bias.md). Use one agreement indicator on each of the three arcs in its own rotation. The sum of the three indicators is $1+2\,1_{\rm mono}$. Weight each indicator by the retention of its arc. Their sum is at least the product of the three retentions, since some indicator is one and all weights lie in $[0,1]$. Thus the conditional retained agreement in this matching is at least a third of its directed triangle density with the three arc weights, normalized by the original cycle count.

For all but $o(n)$ matchings the order is $n/2+o(n)$ and the original arc matrix is cut-close to the constant $1/2$. Apply [cycle surplus §§1–2](cycle-surplus.md) within each matching with all cells marked. The proof there applies directly to fractional entries. The weighted matrix is bounded above by the original adjacency. Approximate it by a bounded block matrix at fixed cut accuracy, truncate its block averages at $1/2$ at vanishing integrated cost for fixed accuracy, then apply cycle surplus (1) to twice the truncated kernel. The three factors are on distinct pairs in the triangle so telescoping against the cut norm works. This gives
$$
   \mathbb E_\xi[Rq_X\mid t]\ \ge\
       \tfrac13\max\{(1-2d_t^Z)_+^2,1-3d_t^Z\}-o(1)
$$
in mean deficit. Indeed an original arc has $n/8+o(n)$ cyclic completions in integrated absolute error, and the total matching counts are $n^2/8+o(n^2)$ arcs and $n^3/64+o(n^3)$ ordered cycles in the same sense at their scales. The conditional arc law from cycles therefore agrees with the original occurrence law in mean total variation. Flip and hole exceptions cost $o(n^3)$ arcs and $o(n^4)$ cycles in total. The matching marginal agrees with uniform in total variation up to $o(1)$. These replacements are valid with the original bounded masks even when the retained conditional mass tends to zero.

After averaging, $\mathbb E_\xi Rq_X=1/3-e+\epsilon_X+u_X+o(1)$ by rotation. This gives the first comparison in (3). The second follows by interchanging $X,Z$. In particular the matching index $t$ in the first comparison is the initial vertex in the second orientation, **with precisely the same $D$**. No symmetry of the two distributions is needed.

Write $\epsilon,u$ for equal averages over the orientations. For any fixed $\beta>0$ and arbitrary prices $0\le p_i\le\beta$ in each orientation, (3) implies
$$
 \begin{split}
 \beta(\epsilon+u)&\ge
          \mathbb E_{i,j}[p_i(1-m)o-\mathcal C(p_i)]-o(1),\\
 \mathcal C(p)&=\max_{0\le d\le1}\{pd-\beta B(d)\}
  =\begin{cases}
      p/4&0\le p\le\beta/3,\\
      (\beta+3p)^2/(48\beta)&\beta/3\le p\le\beta .
    \end{cases}                                                   \tag{4}
 \end{split}
$$
The pair average is the equal mixture of the two uniform ordered pair laws in [arm dual §2](arm-dual.md), $m=d_i(j)$ their signed bias, and $o=\mathbb E_\xi[D\mid i,j]$ on the indicated axis. In each orientation the pair density is $1-m$ in mean absolute error. The initial vertex marginal is asymptotically uniform. Consequently the average of $p_i d_i^J$ for uniform $i$ agrees with that of $p_i(1-m)o$ on uniform pairs up to $o(1)$, by the original arc law. Maximizing on the three scalar intervals gives the displayed conjugate, with an optimizer $d=\max(1/4,(1+3p/\beta)/8)$. The reuse of a vertex price on the other matching in (4) only occurs after adding the two inequalities of (3).


## 3. A shifted price on the first product

For every bounded choice of real numbers $b_i^*$ at the base vertices write $U=S_i$, $g=H_i(j)-U$, $w=|m|$ as in arm dual. In [completed arms (9)](completed-arms.md) we may replace $J_i$ by
$$
                 J_i^*=\mathbb E_j |g-m-b_i^*|.                  \tag{5}
$$
In fact, in the first product at $i=a$ use the sign $\sigma=-1$ in completed arms §4. Its bound is twice the original average with factors $(1-F(a,b))H(b,z)$ against $U+g-m$ at $j=T_bz$. Split off the constant $U+b_i^*$. By the two cuts its contribution is $(U+b_i^*)/2$ in integrated absolute error. On the remainder take the positive part before dropping $1-F(a,b)$ and changing $b$ to $j=T_bz$. The cut of $G$ at fixed $a$ bounds this part by
$$
          \mathbb E_j(g-m-b_i^*)_+
                    =(J_i^*-b_i^*)/2+o_{L^1(i)}(1),
$$
since the signed means of $g,m$ vanish in the required sense. Addition gives $(U+J_i^*)/2$. This bounds the negative of the first doubled product. The required posterior branch uses precisely this sign by [joint profiles §1](joint-profiles.md). The bound is still a scalar at $i$ and retains the common finite row nets of [arm baselines §2](arm-baselines.md).

Suppose (2) fails on a subsequence. Use a fractional omission $D$ deleting the excess on the good tips, filled arbitrarily to mass $e+o(1)$ as in arm dual §2. Use that one mask throughout. With $s=\mathbb E U$, $b=\mathbb E(1-m)oU$, $T=\mathbb E_\xi RQ_Y$, take the same perspective tangent as arm dual (3), now at $z_0=.487$. In subsequential limits the result of (5) is
$$
 \begin{split}
 T&\le c_1s+\mathbb E|.15(g-m)-r_i|-a_0 b+\eta ,\\
 a_0&=-1/2+16/(4+z_0)^2,\quad c_1=.15+a_0+4z_0^2/(4+z_0)^2,\\
 r_i&=.15 b_i^*,\qquad \eta=(1-e)\max(\kappa,2.738\sqrt\gamma).
                                                                    \tag{6}
 \end{split}
$$
For clarity, the posterior is used on $R1_{\{Q_Y>\kappa\}}$ only. At its mass $p'$ the high-score cost is at most $2.738p'\sqrt\gamma$ since its own multiplicity is capped. The remaining cost is at most $(1-e-p')\kappa$. The second product is increased to use $R$ by monotonicity of the perspective. The lower bounds and the matching rates always use $R,D$ without this extra restriction. Thus (6) does not treat arbitrary deletions as independent of the score.

## 4. Combining the two payments

Use the single-variable function $H$ and pair expression $P_H$ of [arc transfer §2](arc-transfer.md), now with
$$
 \begin{gathered}
  H(m)=\min(1-m,(8.8|m|-.094-1.323m)_+),\\
  \lambda=.616,\quad\beta=.121,\quad \tau=.117,\quad \rho=-.032,
            \qquad K=(1-\lambda-\beta)/3 .
 \end{gathered}
$$
In detail, for $f=U+2w-1-g$ we use
$$
 P_H=H(m)[f+o(1-U+g)] + H(-m)(U+g-w)
       +(1-m-H(m))[(1-o) f_+ + 2o w].
$$
Then $3\epsilon+u\ge\mathbb E P_H$ in the limit. The transposition of the opposite vertex in this estimate was made before any restriction by the matching price.

By [arm dual (5)](arm-dual.md), $T\ge s-b-\mathbb E(1-m)(1-o)g$ and $T=1/3-e+\epsilon+u$ in the limit. Take the former with coefficient $\lambda$ and the latter with coefficient $1-\lambda$. Spend $\beta(\epsilon+u)$ on (4), and use $K\mathbb E P_H$ on the remainder, which is valid since $u\ge0$. This gives
$$
 \begin{split}
 T\ge{}&\lambda[s-b-\mathbb E(1-m)(1-o)g]+(1-\lambda)(1/3-e)\\
       &+ K\mathbb E P_H+\mathbb E[p_i(1-m)o-\mathcal C(p_i)] .
                                                                    \tag{7}
 \end{split}
$$
In particular (3) and arc transfer are not both charged against the full budget. Subtract (7) from (6), insert the global zeros $\tau(e-\mathbb E(1-m)o)$ and $\rho\mathbb E m w$ using skew, and obtain
$$
 \begin{aligned}
 0&\le\eta+\tau e-(1-\lambda)(1/3-e)+\mathbb E\Phi,\\
 \Phi&=(c_1-\lambda)U+|.15(g-m)-r_i|+\rho m w+\mathcal C(p_i)\\
     &\quad +(1-m)\{\lambda g+
               o[(\lambda-a_0)U-\lambda g-\tau-p_i]\}-K P_H.      \tag{8}
 \end{aligned}
$$

## 5. Continuous certificate and the order of selection

Let $A$ be the completed conditional absolute product in [completed arms §§1–2,5](completed-arms.md). With $e_0=.25$, the [price table](matching_quarter_prices.txt) gives on each of its closed intervals for $U$ a tuple $(p_A,p_g,p_m,p_J,r,p)$ with $0\le p\le\beta$. The certificate is
$$
 \boxed{\quad\Phi(U,g,m,o;r,p)+\tau e_0-(1-\lambda)(1/3-e_0)+.001
       \le p_A(A-U^2)+p_g g+p_m m+p_J(mA+g^2).\quad}              \tag{9}
$$
This holds for $0\le U\le1$, $0\le o\le1$, $z=|g|\le1-U$ and $\max(w,m+2z)\le A\le U-z$, using the tuple of any containing interval. The last two prices in the table are the **scaled** shift $r$ in (6) and the nonnegative matching price $p$ in (4).

For a fixed limiting row, the four terms on the right have zero uniform mean by arm dual (7). Maximize the left side over $o=0,1$ first. Integrate in $j$, then take the minimum over the finite list of all pairs $(r,p)$ in the table. The result is nonpositive as the tuple of the containing interval works. At finite order use the positive part of this minimum of row means as an additional error coordinate in [rotated arms §3](rotated-arms.md) and completed arms §4. For fixed partition size this involves only the bounded continuous functions of $U,g,m$ obtained at the two endpoints and the finitely many prices. Convergence of all the means followed by taking the finite minimum suffices. There is no need to evaluate discontinuous interval choices in a weak limit. The endpoint cutoff in completed arms §4 excludes $\mu\{m=1\}>0$ in almost every limiting row. It does not exclude an atom at one of the column law. Use the same slow diagonal on both axes with this additional error.

At finite order choose the minimizing price pair separately at each vertex. Both (4) and (6) allow exactly those choices. The maximizing omission in the row estimate bounds the actual omission because (8) is affine in $o$. This last maximization is only an upper estimate of (8), after all shared-mask identities were used. Substituting (9) now gives
$$
                   0\le\eta+.501(e-.25)-.001,
$$
contradicting (1). This proves the claimed implication conditional on the cited hand proofs.


## 6. Verification and audit targets

[Primary checker](check_matching_quarter.py), run with python3 -B check_matching_quarter.py in this directory. The price table contains the next right endpoint and the six parameters of §5 in millionths. The verification checks all intervals continuously and uses no optimizing solver.

For each price tuple evaluate $\mathcal C(p)$ exactly, including its denominator when clearing fractions. Split at the two signs of $m$ and $g$, the two lower endpoint choices for $A$, $f=0$, and the four transition points of $H(\pm w)$ as in [arc transfer §4](arc-transfer.md) with the new constants. The absolute value in (8) needs the two tests $\pm(.15(g-m)-r_i)$. Check both endpoints of $A$ and $o$ because the residual is affine in each separately. Each piece is quadratic on a bounded polytope in $(U,z,w)$. The primary test uses the principal subsets of order at most four in [arc transfer §5](arc-transfer.md) and [the support checker](check_arc_supports.py). Its proof uses minimal support at a positive maximum, so a singular principal matrix is never the last case to check.

[DATA] All 116 intervals and 35,496 polynomial pieces passed the primary test. The numbers of principal matrices tested at sizes two through four were 20,070, 52,171 and 72,450. The checker also compares 2,000 evaluations of the unexpanded difference to the corresponding polynomial, 12,221 conjugate evaluations and 1,000 half selections with shifted prices. The initial test of the conjugate used a floating zero at the last endpoint because of integer division by three in Python. The corrected test uses an exact rational zero throughout. The certificate evaluator always used the rational formula for the conjugate.

[Matching tests](check_opposite_matching.py) separately reconstructed 10,186 actual occurrences in both orientations on 180 partial Latin boards. The masks use all four coordinates and nonuniform artificial vertex profiles, with high entries including one. These tests check keys and the identity of the two ways of aggregating a deletion weight. A second test uses one common four-index mask on parallel copies of **complete** directed matrices, with each matching using its own three cyclically rotated signs. On 84 masks it checked 1,176 directed matchings and 605,640 cycles, the retained triangle lower bound, and the sum of the two opposite matching charges. Neither test asserts that its finite models have the limiting host properties.

For an independent review the new points are the factor $1/3$ and the axes in (3), the cancellation of the signed shift in (5), the budget split in (7), and the row minimum after the maximization over omissions in §5. The prior inputs include the limit coupling of [arm symmetry §§1–4](../arm-symmetry.md), the completion in [completed arms](completed-arms.md), both tests in [rotated arms](rotated-arms.md), the posterior transfer of [arm baselines §§1–3](arm-baselines.md) and the symmetric change of variables in [arc transfer §2](arc-transfer.md). The quadratic-count endpoint exclusion of occupied diagonal §8 is not used. Neither the finite models nor the exact quadratic checks certify these hand proofs.

## 7. Quantified reserve and applications

For the quarter line of the table, (1) also holds at $e=.250019$. With $2.867$ and $\gamma=1/4700000$ it holds at $e=.250015$ with the same score. For example in the first case the budget divided by $1-e$ is $990481/749981000$, which exceeds $1/760$ and has square greater than $2.738^2/4300000$. Thus after a quarter deletion the liminf of the remaining normalized excess in the first case is **strictly above $.000019$** for each fixed multiplier, with the original denominator.

By [arm quarter §7](arm-quarter.md), deletion of a fraction $d_0$ of the actual edges loses at most $3d_0-2d_0^2+o(1)$ of the original occurrences. In particular $d_0=.0893$ is allowed with the final line of the table. The usual second moment consequence of (2) on surviving sets gives the growing count of [entropy centres (14)](entropy-centres.md) for six and from nine edges onward through the indicated power. This application does not supply seven or eight by that gluing. The occupied-centre assumption remains essential to this argument. No strict half-density gap or unconditional BES conclusion is obtained.


## 8. A bound for the actual score of the deletion

[JOINT CONSEQUENCE] One positive term was left unused in (7). It yields a quantitative guarantee with a larger permissible deletion fraction when the deleted scores are lower. Put
$$
      a=\max(\kappa,2.738\sqrt\gamma)<.501,\qquad
      c_0=.501-a,\qquad c_2=2K=.526/3.
$$
For any sequence of arbitrary fractional deletions $D$, now without a fixed mass requirement, let $e=\mathbb E_\xi D$, $S_D=\mathbb E_\xi DQ_Y$, and let $m_R$ be the remaining tip mass under $R=1-D$. Define
$$
   \sigma(D)=M_0^{-1}\sum_{Q_Y(\omega)>\kappa}
                        (m_R(\omega)-C_*v_*^\gamma)_+ .
$$
For every fixed $C_*>0$ we have
$$
     \boxed{\quad c_0\,\sigma(D)\ \ge\
            .12625-a-c_0 e+c_2(e-S_D)-o(1).\quad}                \tag{10}
$$
In this formula $a$ denotes just the numerical cost. All scores and the normalization are those of the original host.

Indeed enlarge $D$ to $\widehat D$ by deleting precisely the remaining excess in the definition of $\sigma(D)$. This is feasible because fractional deletions are allowed. Its mass is $\widehat e=e+\sigma(D)$. The capped-list argument applies directly with that mask, including the case that it retains no good mass. In (7) the payment $K\mathbb E P_H$ came from $K(3\epsilon+\widehat u)$, whereas the available budget was $3K(\epsilon+\widehat u)$. Keep the additional $2K\widehat u$ on the lower side. For the two orientations together,
$$
  \widehat u=\mathbb E_\xi\widehat D(1-q)\ge\mathbb E_\xi D(1-q)
                     =e-S_D+o(1)
$$
by $q\le1$ and cycle bias (5). No assumption on the new conditional law is necessary. Plugging into (8)–(9) gives
$$
       0\le (1-\widehat e)a+.501(\widehat e-.25)-.001
                        -2K(e-S_D)+o(1).
$$
This is (10). The proof can be applied on every subsequence, so no convergence of the deletion masses needs to be assumed.

For $\kappa=1/760$ and $\gamma=1/4300000$, use $a\le .001321$. For each of the following pairs one may delete at most the indicated fraction $e_0$ with $S_D\le c e+o(1)$ and retain a positive excess at every fixed multiplier.

| $e_0$ | $c$ | Lower bound for the limiting right side of (10) |
|---:|---:|---:|
| .26 | .89 | $4049/150000000$ |
| .28 | .69 | $4459/18750000$ |
| .30 | .50 | $13253/10000000$ |
| $1/3$ | .25 | $413/187500$ |
| $3/8$ | .05 | $19/1600000$ |

In these examples the right side is decreasing in $e$ after substituting its score bound and decreasing in the numerical cost $a$. These are restrictions on what was actually deleted. In particular the $30$ percent conclusion does not apply to a deletion of arbitrarily high scores.

[DATA] The additional reserve inequalities of §7 and the table above use rational comparisons. As a second check of (9), the option --subdivide of the checker passed the same 35,496 pieces with 724,630 terminal hulls and maximum depth 13. The original subdivision routine reached its depth limit on $[47/64,377/512]$. A first retry without a size bound on the hull was stopped for runtime. In the successful version we discard vertices whose diagonal and all incident polarized terms are nonpositive. Dropping such coefficients preserves any positive witness. In the affine chart $t=1$ any point of the remaining convex hull is a convex combination of at most four vertices by elimination of affine dependencies. It suffices to check these small hulls by the midpoint argument of [arm dual §5](arm-dual.md). This second test shares the generation of regions and polynomials with the first.


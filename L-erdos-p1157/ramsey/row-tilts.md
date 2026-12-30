# Conditional row bounds from tilting the hidden output

[JOINT CONSEQUENCE, provisional hand proof] Use [entropy centres §§1,3–5](entropy-centres.md) and [posterior probes §2](../posterior-probes.md). A lower bound for the score of each eligible row survives the loss of messages in a posterior decomposition. The other input is a convex comparison for the signed posterior bias. The result strengthens the exponent in entropy centres and locates the necessary multiplicity on the rows and symbols separately.

## 1. Statement

Use the half regime, triangle law, signs, multiplicity $m$ and statistics of [entropy centres §1](entropy-centres.md). In particular $N=o(n^3)$, $v_*=n/(1+N/n^2)\to\infty$ and $K_\sigma=o(1)$ for either one fixed sign. For any exceptional set of occurrences $\mathcal E$ of probability $o(1)$, set
$$
 Q_a=\mathbb E_\tau[Q_\tau\mid a],\qquad
 \theta_a=\mathbb E_\tau[1_{\{\tau\notin\mathcal E\}}\log m\mid a]/\log v_* .
$$
Use zeros on empty rows. With the clipped bias means $D_a,D'_z$ of [hidden centres §2](hidden-centres.md),
$$
    \boxed{\quad\mathbb E_a
       [Q_a-.3D_a-.154-2.82\sqrt{\theta_a}]_+=o(1).\quad}          \tag{1}
$$
This holds with uniform rows or the row marginal of occurrences. Interchanging $X,Z$ gives the same assertion on the outer symbol $c$, with $D'_c$. In particular, with $\theta_n=\mathbb E_\tau\theta_a$,
$$
    \boxed{\quad\bar Q_n\le .304+2.82\sqrt{\theta_n}+o(1).\quad}  \tag{2}
$$
Here we use the mean cap $1/2+o(1)$ on $D_a$ from the simultaneous diamond cut and Jensen. For $K_+=o(1)$ the occupied-cycle inequality gives $\bar Q_n\ge1/3-o(1)$. Consequently, for any fixed $C>0$ and $0\le\beta<\beta_{\rm row}$,
$$
 \liminf\Pr_\tau(m>Cv_*^\beta)>0,\qquad
 \beta_{\rm row}=\left(\frac{1/3-.304}{2.82}\right)^2
                  =\frac{484}{4473225}>\frac1{9300}.              \tag{3}
$$
Indeed, on a contrary subsequence use the upper tail itself as $\mathcal E$. As before, (3) at a slightly larger exponent gives $M/v_*^\beta\to\infty$, so that $M=O(v_*^{1/9300})$ suffices for $\liminf K_+>0$. All conclusions of [entropy centres §7](entropy-centres.md) hold for the larger range $0<\beta<\beta_{\rm row}$.

A localized implication at either sign is as follows. Suppose a moving row set of density bounded below has
$$
              Q_a\ge .3D_a+.154+2.82\sqrt\beta+\epsilon
$$
throughout, for fixed $\epsilon>0$ and $\beta\ge0$. There is positive lower occurrence mass with row in that set and $m>Cv_*^\beta$. Otherwise omit just those large occurrences on a contrary subsequence. On every indicated row the remaining logarithmic contribution, still using the full denominator, is at most $\beta+o(1)$, contradicting (1). The assertions for rows and symbols do not force their two high-multiplicity lists to intersect.

## 2. Binning before the information estimate

If (1) fails, boundedness of $Q_a$ gives a fixed positive mass of rows on which the excess exceeds some fixed $\epsilon>0$. On those rows $\theta_a\le1$ since $Q_a\le2$. The full row law is asymptotically uniform by hidden centres §2. Remove $\mathcal E$ and rows with fewer than $n^2/16$ surviving occurrences, losing $o(1)$ full mass. The retained mean of $Q_\tau$ conditional on the row agrees with $Q_a$ in absolute mean up to $o(1)$ by boundedness.

Use only rows with the stated excess. Partition them using fixed intervals of width at most $\delta$ for each of $D_a,\theta_a$, choosing $\delta$ so that $.3\delta+2.82\sqrt\delta<\epsilon/4$. Pass to a bin of positive limiting mass, with upper endpoints $D^+,\Theta$. In the uniform law of retained occurrences on this bin put $A=a$, $C=(b,c)$ and use a fresh independent uniform symbol $z$ with
$$
       L=g(a,z),\qquad \chi=H(b,z),\qquad Y=2\chi g(T_b z,c).
$$
Use zero on inactive probes. For each original row in the bin,
$$
              Q_a>.3D^++ .154+2.82\sqrt\Theta+3\epsilon/4.        \tag{4}
$$
The row cap in this bin is $O(1/n)$. If $l$ is its retained size and $m_0$ its retained multiplicity, comparison with uniform product gives
$$
  I(A;C)\le\mathbb E \log m_0+\log(n^3/l)
            \le (1+o(1))\Theta\log v_*+O(1).                     \tag{5}
$$
Indeed the normalized retained law has density $n^3 m_0/l$ on triples. Its relative entropy against uniform product is mutual information plus two nonnegative marginal divergences. The numerator of the logarithmic mean only decreases on replacing $m$ by $m_0$ after removing $\mathcal E$. The denominator changes by a factor $1+o(1)$ because this is a positive-mass bin.

Take $0<\alpha<1$ and $\gamma>\Theta/\alpha$. Apply [posterior probes (3)–(5)](../posterior-probes.md) to this conditional channel with $K=v_*^\alpha$, penalty $\gamma$, fixed heavy tolerance $\eta\in(0,1/2)$ and fixed bonus larger than $\gamma\log(2)/\eta$. The rewarded probability is at most $\Theta/(\alpha\gamma)+o(1)$ by (5). At each unrewarded message $u$ let $\pi$ be the row posterior, with heavy mass $r<\eta$ and light law $\pi_0$. For any tilt $\pi'\ll\pi$ the terminal channel $\mathcal W$ satisfies
$$
       {\rm KL}(\pi'\mathcal W\Vert\pi\mathcal W)
                         \le\gamma\,{\rm KL}(\pi'\Vert\pi).       \tag{6}
$$
Condition once on an unrewarded message and light row. Use this joint law below, including its distribution on $u$. Its mass before conditioning stays positive. The conditional row atoms are $O(v_*^\alpha/n)=o(1/R)$ and their averaged atoms are $O(1/n)$. At a fixed row the retained conditional occurrence law has not changed because the message and the light test read only the row and independent randomness.

Thus even after this conditioning (4) gives
$$
      \mathbb E[(L-\xi)Y]\ge
        .3D^++ .154+2.82\sqrt\Theta+3\epsilon/4-o(1),
                      \qquad \xi=7/25 .                         \tag{7}
$$
Indeed $\mathbb E_z LY=Q_\tau$ and $\mathbb E|\mathbb E_z Y|=o(1)$ in the full occurrence law by the cut of $g$ and the $(b,c)$ load, as in entropy centres (4). Both this error and the retained row error stay negligible by bounded domination. Only a fixed positive surviving mass is required, with no factor in front of the score. Uniform control of the unconditioned average alone would not have justified (7).


## 3. Ternary output under a complementary tilt

Write $\nu=\mathbb E[L\mid u,z]$, $s=+1$ for $\nu\ge\xi$ and $s=-1$ otherwise, $p=\Pr(L=-s\mid u,z)$, $q=\min(p,1-p)$. Use the cutoff $q\ge\lambda$ for fixed $0<\lambda<1/4$. Put $y_j=\mathbb E[Y\mid u,z,L=j]$. As in [entropy centres (5)–(6)](entropy-centres.md),
$$
 \mathbb E[(L-\xi)Y\mid u,z]=
  (\nu-\xi)y_{-s}+s(1-s\xi)(1-p)(y_s-y_{-s}).                     \tag{8}
$$
On cutoff probes the integral of the first term is at most $.3D^++ .154+o(1)$. Indeed $(-s)y_{-s}\ge-(D^++D'_z)/2$ up to vanishing integrated positive-part error, using (5) there and paying at most $1/\lambda$ for the branch. Apply the shifted mean bound $.6$ and the weighted bound $.308$ of that note's §5. Their hypotheses are just the two row atom bounds, the independent symbol and the original diamond comparisons. The deletion and restriction errors are integrated under bounded domination. Off the cutoff the cost of the whole left side is at most $2(1+\xi)(7\lambda+o(1))$ by [hidden centres (7)](hidden-centres.md).

For the second term take $0<\kappa<1/8$ and let $t=1-p$ if $|1-2p|\ge\kappa$, and $t=p+\kappa$ otherwise. Replace the probability $p$ of the $-s$ branch in $\pi_0$ by $t$, retaining the law within each branch. Leave the heavy part unchanged in the full posterior $\pi$. The input cost in (6) is $(1-r){\rm kl}(t\Vert p)$ with binary divergence. The change in the full output mean of $Y$ is exactly
$$
                \Delta=(1-r)(t-p)(y_{-s}-y_s).
$$
Activation has probability $1/2+o_{L^1}(1)$ before and after the tilt, in the integrated cutoff law of $(u,z)$. Indeed at every retained row the conditional $b$ atoms are at most $16/n$. The cut of $H$ gives
$\sup_a\mathbb E_z|\Pr(\chi=1\mid a,z)-1/2|=o(1)$.
Before the tilt, $z$ is independent of the full row posterior. For the tilted law use its bounded density $\le1/\lambda$ relative to that posterior even at probes chosen by sign.

Map $C$ to the ternary output $Y$ at the fixed probe. If $d,d'$ are the two activation probabilities and $x,x'$ the active means of $Y/2$, the chain rule and Pinsker bound the output divergence below by $d'(x'-x)^2/2$. This is $\Delta^2/4$ up to $o(1)$ in absolute mean by the activation estimate, since $\Delta=2d'x'-2dx$. Define active means as zero at null events. By (6), and $|t-p|\ge\kappa$, the integral of the absolute second term of (8) on the cutoff is at most
$$
   2\sqrt{\gamma/(1-\eta)}\
      \mathbb E 1_{\{q\ge\lambda\}}(1-s\xi)\psi(p)
          +O_{\lambda,\gamma}(\kappa)+o(1),\qquad
   \psi(p)=(1-p)\sqrt{\frac{\log((1-p)/p)}{1-2p}} .              \tag{9}
$$
Here $\psi(1/2)=1/\sqrt2$. For the exact complement, $(1-p)\sqrt{{\rm kl}(t\Vert p)}/|t-p|=\psi(p)$ on either side of $1/2$. Near a tie use the uniform Taylor expansion $\mathrm{kl}(p+\kappa\Vert p)/\kappa^2=1/(2p(1-p))+O(\kappa)$ there. The square root of the integrated error costs $o(1)$ at fixed $\kappa$. This argument allows the target sign to be the more frequent branch.

## 4. A convex bound on the signed bias distribution

Put $f_j(x)=x(j-x)/(j+x)$. By [entropy centres §5](entropy-centres.md), uniformly over all events $U$ of $(u,z)$ with mass $d$,
$$
  \mathbb E1_U\nu\le H_0(d)+o(1),\qquad
  H_0(d)=\min(f_2(d),f_4(1-d)).
$$
The second term uses the complementary event and $\mathbb E\nu=o(1)$. This concave function vanishes at both ends. Let $Z$ have the law of $H_0'(x)$ at uniform $x\in[0,1]$. It has mean zero. For each fixed convex function $P$ with bounded slopes on $[-1,1]$,
$$
                 \mathbb E P(\nu)\le\mathbb E P(Z)+o(1).          \tag{10}
$$
Indeed apply the event bound to $\nu>b$ to obtain $\mathbb E(\nu-b)_+\le \sup_d(H_0(d)-bd)+o(1)=\mathbb E(Z-b)_++o(1)$ by concavity. Integrate with the finite second derivative measure of $P$ and use the mean for its affine part.

For $c=\sqrt{\log 2}$ define
$$
  B(p)=\begin{cases}\sqrt{\log(1/p)}&0<p\le1/2,\\
                  c-(p-1/2)/c &1/2<p\le1,
        \end{cases}\qquad
  \Phi(v)=\max_{s=\pm1}(1-s\xi) B((1-sv)/2).
$$
The first piece is convex by $2\log(1/p)>1$ and the second is its tangent, so $\Phi$ is convex. We have $\psi(p)\le B(p)$ for $0<p\le.64$, the entire range in (9). For $p<1/2$ use
$$
   \psi(p)^2=\log((1-p)/p)+\frac{p^2}{1-2p}\log((1-p)/p)
              \le\log((1-p)/p)+p\le\log(1/p).
$$
At $1/2$ use continuity. For $p>1/2$, $\log(p/(1-p))\le(2p-1)/(1-p)$ gives $\psi(p)\le\sqrt{1-p}\le(1.5-p)/\sqrt2$. On $[.5,.64]$ the last line lies below $B(p)$ by testing both endpoints with $c>.83$. The upper endpoint $.64$ follows from $s=-1$ only for $\nu<\xi$.

Apply (10) with $B$ continued by its tangent below $\lambda$ in both branches of $\Phi$. This makes a bounded-slope nonnegative convex function smaller than or equal to $\Phi$ and equal to it on cutoff probes. We conclude that
$$
   \mathbb E 1_{\{q\ge\lambda\}}(1-s\xi)\psi(p)
             \le\mathbb E\Phi(Z)+o(1)<1.41+o(1).                 \tag{11}
$$
The strict numerical inequality is certified in §5. Combining (7)–(11) gives a contradiction by taking limits first in $n$, then $\kappa,\lambda,\eta$ down to zero, $\gamma$ down to $\Theta/\alpha$ and $\alpha$ up to one. All applications of bounded domination take place at fixed parameters. This proves (1).


## 5. Numerical certificate and limits

The branches of $H_0$ meet at $x_0\in(.605,.606)$. The endpoint tests are rational and the difference is strictly increasing since $f'_j(x)=2j^2/(j+x)^2-1$ and $f'_2(1)+f'_4(1)>0$. Thus $\mathbb E\Phi(Z)$ is bounded above by the sum of integrals of
$$
                  \Phi(f'_2(x)),\qquad \Phi(-f'_4(x))
$$
from zero to $.606$ and $.395$ respectively. The small overlap costs nothing for an upper bound because both functions are positive.

Use mesh $1/1000$. On either first cell the smaller sign probability $1-(j/(j+x))^2$ is at least $x/3$ by concavity on $[0,1]$ and the endpoint values. Thus its integral contribution is at most
$$
   \frac{1+\xi}{1000}\sqrt{1+\log 3000}<
                   \frac{1+\xi}{1000}\cdot 3.01
$$
by monotonicity of $B$ and Jensen. On each other cell use the larger of the two endpoint bounds for the integrand, by monotonicity of the argument and convexity of $\Phi$. To upper-bound $B(p)$ on its first piece use a positive rational $y$ with $\sum_{i=0}^{40}y^{2i}/i!>1/p$. On the linear piece use $c<.833$. The inequalities $.83<c<.833$ follow from $\log 2\ge 2(1/3+1/81)$ and the same exponential series.

[DATA] [Rational certificate and tests](check_row_tilts.py) sum these two tails and 999 remaining cells, with an upper bound rounded upwards to $1402809/10^6<1.41$. Floating point proposes rational candidates only, and the certificate checks every proposal by positive rational terms. The separate floating-point checks used 9,999 bias values, 3,465 ternary channels including 35 ties, and 351 conditional product-density identities with seeds 1157411 and 1157412. These checks do not prove the asymptotic claims. The occupancy gap, positivity of the missing centre and conversion of this multiplicity range to seven- and eight-edge counts remain unresolved by this argument.


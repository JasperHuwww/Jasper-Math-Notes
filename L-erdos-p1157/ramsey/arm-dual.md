# Scored deletion with the completed arm law

[JOINT PROOF, provisional hand proof with a rational scalar certificate] The assumptions are those of [cycle bias §1](cycle-bias.md) in the subcubic half regime. In particular $N=o(n^3)$ and $K_+^Y=o(1)$. There is no upper bound on the profile deviation other than the joint arm identities. We do not assume a quadratic count, a vanishing monochrome probability, a small missing-centre count or absence of the positive atom in a limiting column.

## 1. Statement

Use all $M_0=(1/8+o(1))n^3$ original occurrences
$$
   \xi=((a,s,t),(r,b,t),(r,s,c)),\qquad F(a,b)=G(a,c)=H(b,c)=0 .
$$
Let $m(\omega)$ denote the full multiplicity of the outer tip $\omega=(a,b,c)$, $Q=Q_Y(\omega)$ its original score in cycle bias §1 and $v_*=n/(1+N/n^2)\to\infty$. For $0\le e<1$, $\kappa,\gamma\ge0$, suppose
$$
       (1-e)\max(\kappa,2.738\sqrt{\gamma})+.562(e-.21)<.001.      \tag{1}
$$
Then for every fixed $C_*>0$,
$$
  \boxed{\quad\liminf_n M_0^{-1}
       \sum_{\omega:\,Q>\kappa}(m(\omega)-C_*v_*^\gamma)_+>e.\quad} \tag{2}
$$
After arbitrary fractional omission of up to $e+o(1)$ of the original occurrence mass, a positive fraction of that original mass thus remains on tips with $Q>\kappa$ and **remaining** multiplicities above $C_*v_*^\gamma$. Indeed the excess is one-Lipschitz in the mass lost. This applies separately to every fixed multiplier. An integer threshold can be rounded up when $\gamma>0$ by increasing the fixed multiplier.

Examples of $(e,\kappa,\gamma)$ satisfying (1) are

| $e$ | $\kappa$ | $\gamma$ |
|---:|---:|---:|
| .15 | .04 | $1/4700$ |
| .18 | .021 | $1/17000$ |
| .20 | $1/125$ | $1/120000$ |
| .21 | $1/800$ | $1/4800000$ |
| .2117 | $1/20000$ | $1/3000000000$ |
| .21174 | $1/36000$ | $10^{-10}$ |

## 2. Upper charge on a capped list

Suppose (2) fails along a subsequence. Delete the indicated excess on good tips fractionally, filling the omission up to $e$ arbitrarily if necessary. Write $D$ for this omission and $R=1-D$. Its mass $\mathbb E_\xi D$ is $e+o(1)$. Use the original denominator everywhere, taking further subsequences as needed for bounded scalar limits. In the rest of the proof we suppress vanishing integrated errors.

Use both orientations $X,Z$ of [rotated arms](rotated-arms.md), with the same occurrence mask. In the first the arc $i\to j$ has $i=r,j=a$ at matching $t$, and in the second $i=t,j=c$ at matching $r$. Write $\mathbb E$ for the equal mixture of the two uniform ordered pair laws, and $\mathbb E_\xi$ for the original occurrence law, also mixing orientations for oriented statistics. Put
$$
 \begin{gathered}
  U=S_i,\quad V=S_j,\quad g=H_i(j)-U,\quad \tilde g=H_j(i)-V,\quad
                       m=d_i(j),\quad w=|m|,\\
  s=\mathbb E U,\qquad b=\mathbb E_\xi D U,\qquad T=\mathbb E_\xi RQ.
 \end{gathered}
$$
Here $m$ without argument is the signed arm mean, $g$ a signed deviation, and $s,b$ in the scalar inequalities are averages. In particular these are distinct from the multiplicity, shadow and occurrence coordinates. The arc density on the pair is $1-m$ in mean absolute error by [cycle bias §2.1](cycle-bias.md). The normalizations of $d_i$ and the bias there agree up to vanishing mean error by degree concentration. The signed row mean vanishes in mean absolute error and the transpose sends $m$ to $-m$ in the same sense.

Let $R'=R1_{\{Q>\kappa\}}$ have mass $p'$. Its own tip multiplicity is at most $C_*v_*^\gamma$. Thus $\theta'=\mathbb E_\xi R'\log^+m_{R'}(\omega)/\log v_*\le p'(\gamma+o(1))$. Apply [arm baselines §§1–3](arm-baselines.md) to $R'$ with the signed first charge of [completed arms (9)](completed-arms.md). The branch in [joint profiles §1](joint-profiles.md) uses $-B_{R'}$, so its first contribution is at most $.30\,\mathbb E_i(S_i+J_i)/2$ on the first axis. For the other product the cap is $s_Z=\mathbb E_t S'_t$ and its total mass is at most $\mathbb E_\xi R'S'_t\le\mathbb E_\xi RS'_t$ in orientation $X$. Use the transpose for orientation $Z$. The perspective $F_s(x)=sf_4(x/s)$ with $f_4(u)=u(4-u)/(4+u)$ is increasing in $x$ on $[0,s]$ and jointly concave there, with $F_0(0)=0$. Average the two inequalities. The high-score entropy cost is at most $2.738p'\sqrt\gamma$ by [balanced columns (7)](balanced-columns.md), and the rest costs at most $(1-e-p')\kappa$. This disjoint payment is also used in [arm price §2](../arm-price.md). Hence with $\eta=(1-e)\max(\kappa,2.738\sqrt\gamma)$,
$$
 \begin{aligned}
 T &\le .15(s+\mathbb E|g-m|)+\tfrac12 F_s(s-b)+\eta\\
   &\le c_1 s+.15\mathbb E|g-m|-a_0 b+\eta,\\
 z_0&=.48,\qquad a_0=-\tfrac12+16/(4+z_0)^2,\qquad
             c_1=.15+a_0+4z_0^2/(4+z_0)^2.                       \tag{3}
 \end{aligned}
$$
The second line is the tangent at $z_0$. The variable $b$ here uses $D$, including the filling step, with no omission of the retained low scores.


## 3. Two lower bounds on the same list

Let $q,\pi$ be the conditional agreement and the probability of three equal signs given the **actual arc including its matching**, and put $\epsilon=2\mathbb E_\xi\pi/3$. Thus $T=\mathbb E_\xi Rq$ and $\mathbb E_\xi q=1/3+\epsilon$ by cycle bias (5). By [rotated arms (1),(2),(9)](rotated-arms.md) and skew,
$$
        U-g\le q\le 1+2\pi-(V+\tilde g)-w\le1+2\pi-2w,\qquad
                  U\pm g,\ V\pm\tilde g\ \ge w.                  \tag{4}
$$
In the upper bound we used the other two agreements conditioned on this arc. The first pair of bounds allows mean error under the original arc law. The last bounds hold in mean deficit even under the uniform pair law.

Put $\alpha=.61$ and
$$
 L=\alpha(1-m)(U+2w-1-g)_+
       +(1-\alpha)(1+m)(U+2w-1+g)_+ .
$$
Then $\mathbb E L\le 3\epsilon$. Indeed the first summand without its mixing coefficient has expectation at most $2\mathbb E_\xi\pi$ by (4). For the second, interchange the pair in (4) and use $V-\tilde g\ge w$ on the new lower bound and $U+g$ in the new upper bound. Its arc law has density $1+m$ in the original coordinates. This step uses separate arc averages, with no assertion about reversing the same matching.

Take $o=o_{ij}$ to be the conditional mean of $D$ given the pair and axis, zero on empty pairs. Thus $e=\mathbb E(1-m)o$ and $b=\mathbb E(1-m)oU$. The following lower comparisons keep the same $o$:
$$
 \begin{aligned}
 T &\ge s-b-\mathbb E(1-m)(1-o)g,\\
 T &=1/3-e+\epsilon+u,\quad u=\mathbb E_\xi D(1-q)\ge0,\quad
          u\ge 2\mathbb E(1-m)o w-3\epsilon .                     \tag{5}
 \end{aligned}
$$
The first uses $\mathbb E mU=0$. The last spends at most the full $\mathbb E_\xi\pi$ on the deleted mass, retaining the factor two from (4). In particular $o$ is used only on functions of the pair. There is no independence between $D$ and the matching.

Use $\lambda=.636$ times the first lower bound and $1-\lambda$ times the equality in (5), substituting the last bound only on $\mu=.045$ of the coefficient of $u$ (that is, write $(1-\lambda)u=\mu u+(1-\lambda-\mu)u$). The remaining coefficient $1-\lambda-3\mu$ of $\epsilon$ is positive. Write
$$
    K=(1-\lambda-3\mu)/3,\qquad \tau=.198,\qquad \rho=.124 .
$$
Use $K\mathbb E L$ in that lower bound. Subtract from (3), add $\tau(e-\mathbb E(1-m)o)=0$ and use $\rho\mathbb E m w=0$ by skew. We obtain
$$
 \begin{aligned}
 0&\le\eta+\tau e-(1-\lambda)(1/3-e)+\mathbb E\Phi(U,g,m,o),\\
 \Phi&=(c_1-\lambda)U+.15|g-m|+\rho m w\\
     &\quad +(1-m)\{\lambda g+
             o[(\lambda-a_0)U-\lambda g-\tau-2\mu w]\}-K L .       \tag{6}
 \end{aligned}
$$
The odd term is cancelled globally before doing any estimates within individual rows.

## 4. Row inequality and transfer

In an aligned limit of a typical base row let $A$ be the conditional absolute product in [completed arms (1)–(4),(8)](completed-arms.md). With $U$ fixed and $j$ uniform we have
$$
 \begin{aligned}
   &0\le U\le1,\qquad z=|g|\le1-U,\quad
     \max(w,m+2z)\le A\le U-z,\\
   &\mathbb E_j(A-U^2)=\mathbb E_j g=\mathbb E_j m
                       =\mathbb E_j(mA+g^2)=0.                    \tag{7}
 \end{aligned}
$$
The final identity uses two different laws on the same completed conditional variable. The unweighted mean of $A$ is $U^2$, and the mean under $1-m$ is $U^2+\mathbb E_j g^2$. No row symmetry of $m$ is used.

Set $e_0=.21$. For each of 36 closed intervals covering $[0,1]$ in $U$, four rational numbers $(p_A,p_g,p_m,p_J)$ in [the certificate](arm_dual_prices.txt) satisfy
$$
 \boxed{\quad\Phi+\tau e_0-(1-\lambda)(1/3-e_0)+.001
       \le p_A(A-U^2)+p_g g+p_m m+p_J(mA+g^2).\quad}              \tag{8}
$$
This holds on the first line of (7) for **all** $o\in[0,1]$. At a shared endpoint either row of prices works. The verification is in §5. Integrate with (7). In particular the row mean of the left side with $\Phi$ replaced by $\max_{o=0,1}\Phi$ is nonpositive.

To make this a finite-table estimate, include the positive part of that last row mean for each fixed partition size in the empirical vector of rotated arms §3 and completed arms §4. It only uses the continuous bounded function of $U,g,m$ obtained by maximizing over the two endpoints. In almost every limiting row the endpoint cutoffs of completed arms §4 justify (7). The means converge in the iterated limit by rotated arms (7), so the additional excess tends to zero by bounded convergence and the same slow diagonal. This avoids transferring either a discontinuous price function, a finite version of $A$ or a conditioned deletion rule. Now bound the actual $\Phi$ by its maximum and substitute in (6). The result is
$$
             0\le\eta+(1-\lambda+\tau)(e-e_0)-.001,
$$
contradicting (1) since $1-\lambda+\tau=.562$. This proves (2) subject to the cited hand proofs and the following rational verification.


## 5. Exact verification of (8)

[Checker](check_arm_dual.py), run with python3 -B check_arm_dual.py. The data rows specify the next right endpoint and four signed integers in millionths. The search for prices used approximate optimization. Only the rational numbers in the file and the exact verification below enter the proof. In the code A denotes $a_0$, C denotes $c_1$ and H denotes $A$ of (7).

1. The residual, left minus right in (8), is affine separately in $o$ and $A$. Test both endpoints of each interval. For the absolute value $|g-m|$ test both linear pieces as upper-bound requirements. Split $g=\pm z$.
2. In addition to the interval on $U$, $z,w\ge0$ and $U+z\le1$, use the following three closed regions. For $m=w$ use $w+3z\le U$ and lower endpoint $A=w+2z$. For $m=-w$ with $w\ge z$ use $w+z\le U$ and lower endpoint $w$. For $m=-w$ with $w\le z$ use $3z-w\le U$ and lower endpoint $2z-w$. The upper endpoint is $U-z$ throughout. These are precisely the support restrictions in (7).
3. Split $U+2w-1$ below $-z$, between $-z,z$, and above $z$ to resolve both positive parts in $L$. The resulting residual is quadratic. Homogenize in $(t,tU,tz,tw)$ with $t>0$. Enumerate all vertices by intersecting triples of bounding planes, keeping the feasible points. The support polytope is bounded in the chart $t=1$. Even if lower dimensional, each vertex has a spanning set of active normals there. A nonempty piece has a vertex.
4. Clear positive denominators and evaluate the resulting quadratic $P$ at all vertex vectors $v$ and its cross terms $P(v+w)-P(v)-P(w)$ at all vertex pairs. If all are nonpositive then $P\le0$ on their nonnegative span. Otherwise a positive vertex fails the check. For a positive cross term subdivide the hull by replacing either one of the corresponding vertices by their affine midpoint. The two hulls cover the original by comparing the two barycentric weights in the chart $t=1$. Recurse on both and fail if the depth limit is reached with an unresolved test. All evaluations, plane intersections and midpoints use integer or rational arithmetic.

[DATA] All 36 intervals passed, with 4,496 nonempty polynomial tests and 29,908 certified terminal hulls, maximum depth 19. The checker also compares 928 direct evaluations of the unexpanded difference to the corresponding polynomial and verifies (1) on the six examples by rational squaring. These checks do not certify any of the probabilistic or limit arguments.

## 6. Consequences and limits

The host conversion of [arm quarter §7](arm-quarter.md) works with $3d_0-2d_0^2\le e$ for a deleted fraction $d_0$ of the actual table. For example $d_0=.074$ costs at most $.211048+o(1)$ of the occurrences. Use the line $e=.2117$. On a surviving set the second moment over good tips divided by $n^3v_*^\gamma$ tends to infinity by letting the fixed multiplier grow. Thus the same gluing in [entropy centres (14)](entropy-centres.md) applies to six edges and to nine or more through the indicated scale. This does not supply the sizes seven and eight by that argument.

The bound is conditional on the occupied-centre regime. It leaves the general subcubic quarter problem open. For quadratic count or with an additional small absolute-profile deviation see [arm price](../arm-price.md). No assertion about a positive centre count or the strict half-density gap follows from this certificate alone.


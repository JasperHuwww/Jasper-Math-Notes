# A one-axis bound from two private histories and the same hinge

[JOINT PROOF, provisional hand proof] The positive angular hinge in [private probes §2.1](private-probes.md) controls a product on the actual matching once the two endpoint estimates are added. On the other part of the score the vanishing-bit comparison gives a cost linear in a disagreement profile. We use [private tilts](private-tilts.md) for positive exponents. At exponent zero the usual private probes with a fixed cutoff followed by a limit suffice.

## 1. Statement

Use the half regime, $N=o(n^3)$, $v_*=n/(1+N/n^2)$ and assume **either** $K_\sigma^Y=o(1)$ as in [centre split §1](../centre-split.md). Use weights $0\le R_\tau\le1$ on the occurrences
$$
          (a,s,t_0),\quad (i,b,t_0),\quad(i,s,c),
               \qquad F(a,b)=G(a,c)=H(b,c)=0 .
$$
Let $m_R$ be the sum of remaining weights at a tip $(a,b,c)$. Write
$$
 Q=\frac2n\sum_{p\in A_b}g(a,P_bp)g(p,c),\qquad
 d_{bs}=\frac2n\sum_{p\in A_b} f(p,s)h(s,P_bp),\qquad r=(1-d_{bs})/2 ,
$$
clipping $d_{bs}$ to $[-1,1]$ as in [axis saturation §1](axis-saturation.md). The letter $r$ in this note belongs to a **representation**, while $Q$ is common to the tip. For $0\le t,a_0\le1$ put
$$
 \begin{split}
 J(a_0)&=8(1-\sqrt{1-a_0/2})^2,\qquad
 B(t)=1-t-(1+t)\log(2/(1+t)),\\
 F_*(r)&=\min_{t,a_0}\{tr+(1-t)^2/2-a_0 B(t)+(1+t)J(a_0)\},\\
 L_*&=8\sqrt{1+\log(5/2)}<11.08 .
 \end{split}
$$
For each fixed $C_0>0$ and $\gamma\ge0$, on $m_R\le C_0v_*^{\gamma+o(1)}$ we have
$$
 \boxed{\quad Q\le F_*(r)+L_*\sqrt\gamma+o(1),
       \qquad F_*(r)\le r-r^2/2-r^4/64 .\quad}                    \tag{1}
$$
As usual each fixed positive excess has surviving weight $o(n^3)$. For the mean bound on a dense list one can instead use $\gamma$ bounding the upper limit of $\mathbb E_R\log^+m_R/\log v_*$ and put $\mathbb E_R r$ in place of $r$, with normalized weighted expectation. The mean-information version alone does not give a pointwise test at the same exponent.

For instance the following upper bounds hold up to negligible surviving weight, using a fixed multiplicative constant in the multiplicity threshold.
$$
\begin{array}{c|c|c}
 d_{bs}\text{ at least}&\gamma& Q\text{ strictly below}\\ \hline
 0&0&.37346\\
 0&10^{-8}&.37457\\
 .153&10^{-10}&1/3\\
 .2&10^{-6}&1/3
\end{array}
$$
The old median bound at $r=1/2$ and exponent zero is $f_4(1/2)=7/18$. At every $0<r\le1$ even $r-r^2/2$ improves $f_4(r)$ by $r^3/(2(4+r))$. Take the minimum with [private probes (1)](private-probes.md) for large $r$ or large information. The restriction here uses only the one score. Under simultaneous saturation of three scores [axis boundary](axis-boundary.md) and [ordered conflicts](ordered-conflicts.md) give much stronger exclusions.

## 2. Matching and profile estimates

Normalize an arbitrary selected list of weight $\Omega(n^3)$. Write $(A,B,C)$ for its tip. Its two pair marginals involving $B$ have atoms $O(1/n^2)$ by the Latin keys. Relative entropy against uniform product bounds each endpoint's information about the other two by $\mathbb E_R\log^+m_R+O(1)$. Write $x=g(A,z)$, $y=g(p,C)$ and use the active bracket
$$
                   [T]=\mathbb E_R\frac2n\sum_{p\in A_B}T(p,P_Bp).
$$
It includes the private randomness when present. Its mass is $1+o(1)$ and $[x],[y]=o(1)$ by the matching cuts and degrees. The two orientations use exactly this measure.

Use the profile $C_X(A,z)=\mathbb E_R[2H(B,z)1_{\{f(p,s)\ne h(s,z)\}}\mid A,z]$ on a fresh uniform symbol, with $p=T_B z$ on activation. Use its transpose $C_Z(C,p)$ at the other end. As in [axis saturation (3)](axis-saturation.md),
$$
 x\,\mathbb E_R[2H(B,z)y\mid A,z]\ge-C_X(A,z)-\mathrm{err},\qquad
                     \mathbb E C_X=\mathbb E_R r+o(1) ,
$$
with error of vanishing integrated absolute value, and likewise in the transpose. The profiles may be clipped to $[0,1]$. At each end choose a finite input bin supplying a profile $c_X$ or $c_Z$ in $[0,1]$ to mean absolute precision $\zeta>0$. These exist by the bounded factorization in axis saturation §2. Here and below $c_X$ depends on the bin and $z$, with the analogous dependence for $c_Z$.

Run [private tilts (1)–(2)](private-tilts.md) separately at the two inputs with those initial bins, independently given the tip. Write $U,V$ for the two messages and $u,v$ for their respective sign predictions based on the independent full probes, evaluated on the matched pair inside brackets. For either endpoint, the active expectation of any uniformly bounded function of its own input, message and probe equals its full-probe expectation up to $o(1)$ by the cut argument of private probes (4). In particular $[c_X u]=o(1)$, also if $c_X$ is replaced by any bounded function of that bin and $z$. In the full law replace $u$ by $x$ and use the cut of $g$ on the finitely many bins and the bounded input marginal density. Also $[c_X]=\mathbb E_R r+O(\zeta)+o(1)$. The same facts hold at $Z$. These replacements do not apply to a product of the two predictions on the matching.

## 3. The hinge comparison

Fix $t,a_0$, let $s_0=1-a_0$ and write $h_t(u)=(u-t)_+$, $\ell_t(u)=(t-u)_+$. At the first end abbreviate $c_X$ by $c$ and put
$$
        I=1_{\{c\le s_0\}},\qquad
        \theta=\frac{I\ell_t(u)}{1+u+2\lambda},\qquad
        d=u+\theta(1+u),\qquad q=(1+u)/2.
$$
Here $d$ is a scalar auxiliary coefficient separate from $d_{bs}$. We have $-1\le d\le1$, $2(\lambda+q)(1+\theta)\le2+2\lambda$, and
$$
                 xy=(1+\theta)(x-u)y+d(y-v)+dv-\theta(1+x)y.    \tag{2}
$$
By private tilts (2) the integrated cost of the first two terms is at most
$8(1+\lambda)\sqrt{(H_0+\kappa)\gamma}+o(1)$. For the first term the opposite true sign is known to the terminal. For the second term use the opposite history's estimate with coefficient $2(\lambda+(1+v)/2)d$. Conditional on $A,B,V$ and the matched probe, the extra history $U$ is generated from $A$ alone. No two tilted laws are multiplied.

The last term costs at most $[\theta(1+u)c]+O(\zeta/\lambda)+o(1)$, at fixed parameters. Indeed $1+x$ selects only $x=1$, where the profile gives the required lower bound on the conditional mean of $y$. Apply it given the input before replacing the true profile by its bin approximation. Average $x$ to $u$ in the full law and then restore activation. The difference between $\theta(1+u)$ and $I\ell_t(u)$ is $o_\lambda(1)$ in limiting integrated absolute value, uniformly in the chosen histories. For example, on $q\ge\sqrt\lambda$ it is at most $2\sqrt\lambda$, and the other event has mass at most $5\sqrt\lambda+o(1)$ by private tilts §2. It may also be replaced in $dv$ with this error.

Subtract $t[v]=o(1)$. Apart from the preceding costs, the remaining upper bound is
$$
       [h_t(u)v + I c\ell_t(u) -(1-I)\ell_t(u)v]
       \le [h_t(u)v+\min(c,s_0)\ell_t(u)]+(1+t)[(-v-s_0)_+] .
$$
Since $[\min(c,s_0)u]=o(1)$ and $\ell_t(u)=t-u+h_t(u)$, this is at most
$$
       t\mathbb E_R r+[h_t(u)(v+s_0)]+(1+t)[(-v-s_0)_+]
                               +O(\zeta)+o(1).                   \tag{3}
$$
Average with the transposed argument. The key inequality is
$$
       h_t(u)v+h_t(v)u\le h_t(u)u+h_t(v)v
$$
pointwise by monotonicity. In particular the term on the right of (3) involving two predictions can now be handled entirely by the two individual probe laws. Send $\zeta$ down to zero before $\lambda$, then let $\kappa$ decrease to zero, always taking order limits first.

## 4. Scalar elimination

In the limit either individual prediction $u$ satisfies
$$
     \mathbb E(-u-s_0)_+\le \sup_{0\le d\le1}(f_4(d)-s_0d)\le J(a_0).
$$
Use [hidden centres (6)](hidden-centres.md) on $u<-s_0$ and allow all $d\ge0$ in maximizing $d(4-d)/(4+d)-s_0d$. For the other term set
$$
             P(w)=(w-t)_+(1-a_0/(1+w))
$$
with zero at $-1$. This is increasing convex, with nonnegative right slope at $t$ and second derivative $2a_0(1+t)/(1+w)^3$ above $t$. The first angular hinge $\mathbb E(1+u)(u-h)_+\le(1-h)^2/2$ for $0\le h\le1$ gives
$$
  \mathbb E h_t(u)(u+s_0)=\mathbb E(1+u)P(u)
             \le\int_0^1 P(w)\,dw=(1-t)^2/2-a_0 B(t).
$$
Use fixed piecewise linear interpolation and then refine. This proves the claimed mean inequality. The minimum may be taken on the compact square. For (1) one can restrict a contrary list to a single violating parameter pair at fixed positive excess, using a finite mesh by uniform continuity. Any restriction decreases the own multiplicity. Applying the mean inequality to the normalized sublist contradicts the excess.

Finally take $t=1-r$ and $a_0=r^2/8$. The integral $B(t)=\int_t^1(w-t)/(1+w)\,dw$ is at least $r^2/4$. The weaker estimate $\mathbb E(-u-s_0)_+\le a_0^2/(2-a_0)$ follows directly from the negative angular hinge after dividing by $1+s_0$. Since $1+t=2-r\le2-a_0$, the net gain over $r-r^2/2$ is at least $r^4/32-r^4/64$. Equivalently $J(a_0)\le a_0^2/(2-a_0)$ follows by rationalization. This proves (1).

The argument still gives only an upper score test on a low-multiplicity list. The occupied-centre lower bound on the original list does not imply enough violations of this test after arbitrary quarter deletion.


## 5. Checks

[DATA] [Finite checks](check_paired_hinges.py) verify the four parameter rows by rational outward bounds on logs and radicals. For the rows in order use $(t,a_0)=(.5,.045),(.5,.045),(.577,.03),(.6,.03)$. The upper estimates are below $.373455,.374563,.333202,.330517$ respectively. The checks include 33,280 exact decompositions (2), 4,160 clipping comparisons, 1,183 matched inequalities and 101 quartic comparisons. They also test 8,176 coordinate choices in 28 finite observation trees for the private tilt, including the mean update and both entropy chain rules. The channel calculations are numerical. These checks do not certify the cut replacements, stopping limit or asymptotic statements.


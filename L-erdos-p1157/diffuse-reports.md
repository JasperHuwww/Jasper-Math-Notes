# Reweighting the tip channel to keep its posterior diffuse

[PROOF, provisional hand proof] This combines the public-matching
channel of [equal ends](equal-end-reports.md) with the common-input
comparison of [saturated outputs §1](ramsey/saturated-outputs.md).
We condition on a second, possibly very fine, message. The number
of message values need not be bounded. A per-input change of measure
keeps the input law unchanged, and the original channel is still
used for the information inequality.

## 1. Statement

Use the half setting, $N=o(n^3)$ and $K_\sigma^Y=o(1)$ for either
sign. Use the notation $b,s,\tau,\omega,W,Q,d_{bs},R_0,v_*$
from [equal ends §1](equal-end-reports.md). Assume
$$
          \limsup \log R_0/\log v_*\le r<\infty .
$$
Let $\mathcal L$ be any $\Omega(n^3)$ list of distinct occurrences
with $\mathbb E_\mathcal L(Q_\omega)_+=o(1)$ and
$\mathbb E_\mathcal L|d_{bs}-1/3|=o(1)$. Write $B$ for its number of
distinct tips. Then
$$
   \boxed{\quad \liminf \frac{\log(B/n^2)}{\log v_*}
     \ \ge\ \sup_{0<\gamma<2/3}
                \gamma\left(1-\frac{\gamma r}{1-\gamma}\right).
                       \quad}                                     \tag{1}
$$
In particular at $N=O(n^2)$, or even $R_0=n^{o(1)}$, the right
side is $2/3$. For example, at quadratic count, for every
$\epsilon>0$ and after arbitrary occurrence deletion, in the
original denominator the mass at
$$
       Q_\omega\le\eta,\qquad |d_{bs}-1/3|\le\eta,\qquad
                   m_{\rm remaining}\ge n^{1/3+\epsilon}          \tag{2}
$$
tends to zero as $n\to\infty$ then $\eta\downarrow0$. Otherwise
there is a dense list as above with at most $n^{8/3-\epsilon}$
distinct tips. The threshold may also use the original multiplicity.
At $K_-^Y+|Q_*|=o(1)$ and quadratic count the score filter may
be dropped by the baseline. This estimate concerns the **positive**
extreme of the signed $d_{bs}$. Reversing the label order changes
the triangle list.

## 2. Two posterior laws

Suppose along a subsequence $B\le n^2v_*^\beta$ and
$$
        \beta<\alpha\gamma,\qquad
        0<\alpha<1,\quad 0<\gamma<2/3,\qquad
                  (1-\gamma)(1-\alpha)>\gamma r.                  \tag{3}
$$
Use [equal ends §§2–3](equal-end-reports.md) through its equation
(6), with these $\alpha,\gamma$. In that proof the condition
$\gamma<\Gamma(d)$ is only used later for the scalar comparison.
Trim thin public matchings and nontypical degrees. Draw the input
$s$ at fixed $b$, and let $W_b$ be its channel to $\omega$. Use
the unrewarded messages of positive total probability in that
proof, with $u$ including $b$. Write $\mu_u$ for the posterior
of $s$ and $\lambda_u=\mu_u W_b$ for the output law. Thus
$$
             D(\mu' W_b\Vert\lambda_u)
                       \le\gamma D(\mu'\Vert\mu_u)               \tag{4}
$$
for all input tilts, using natural-log relative entropy. At each
$u$ a set of light labels of mass $1-o(1)$ has
$\mu_u(s)\le C v_*^\alpha/n$, with fixed $C$. The original joint
law at unrewarded messages, averaged over messages, gives each
occurrence mass $O(n^{-3})$.

Let $\pi_{u,\omega}$ be the posterior of $s$ **also given the
output**. Put $L=R_0\exp(\sqrt{\log v_*})$ and for each light $s$
of positive mass retain the event
$$
              \pi_{u,\omega}(s)\le1/L .
$$
Its probability $l_{u,s}$ under $W_b(s,\cdot)$ is bounded below
by a fixed positive number uniformly. Indeed the complementary
event at this $s$ has $\lambda_u$-probability at most $L\mu_u(s)$.
In (4) use the tilt onto $s$ and retain only this event in the
output. If $a=\log(1/\mu_u(s))$, binary divergence gives
$$
          (1-l_{u,s})(a-\log L)\le\gamma a+\log 2 .
$$
Now $a\ge\log R_0+(1-\alpha)\log v_*-O(1)$, so (3) gives
$\limsup\sup_{u,s}(\log L)/a<1-\gamma$. This proves the lower
bound, including arbitrarily small positive input atoms.

In an auxiliary experiment keep the law of $u$, restrict $\mu_u$
to its light set and normalize there. At each $u,s$ condition
$W_b(s,\cdot)$ on the retained event, **dividing by $l_{u,s}$**.
All weights relative to the unrewarded experiment are bounded.
In particular the averaged occurrence law is still bounded by
$O(n^{-3})$. At fixed $u,\omega$ the new unnormalized masses relative
to $\lambda_u$ are bounded by $C'/L$ per label. Where their sum
is less than $\sqrt{R_0/L}$, the total auxiliary probability is
at most $\sqrt{R_0/L}=o(1)$. Else the new conditional label atoms
are at most $C'/\sqrt{R_0 L}=o(1/R_0)$. These statements require
no uniform lower bound for the mass of an individual message.

## 3. Repeating the matching comparison

All calculations of this section are under the auxiliary experiment.
At $u,\omega$ write $V=\{p\in A_b:W_\omega(p)=+1\}$, and for
$p\in A_b$ set
$$
 I_s(p)=F(p,s),\qquad J_s(p)=H(s,P_b p),\qquad
 \eta(p)=\mathbb E[I_s(p)J_s(p)\mid u,\omega].
$$
Then
$$
                  \eta(p)=\tfrac23 1_V(p)+o_{L^2}(1)              \tag{5}
$$
in the joint law including a fresh active probe. Here are the
details that allow the fine conditioning. At the same $u,\omega$
sample two independent labels $s,s'$. Off the negligible exceptional
event in §2 the second has atoms $o(1/R_0)$ and the first has
averaged atoms $O(1/n)$. Thus each ordered pair has mass
$o(1/(nR_0))$ there. Equal labels cost $o(1)$, and the total over
distinct label pairs of the numbers of common inputs with two
occupied opposite crosses is $O(N)$ in either orientation, by
the ordered four-edge count. So such failures cost $o(1)$ after
division by $n$.

On $V$ keep the $11$ outputs in $T_s$ and also in the transposed
matching, using the corresponding outputs $P_b p$ there. In
the first case the input $P_s p$ lies outside $B_b$ and in the
second $T_sP_b p$ lies outside $A_b$, up to negligible angular
errors. This uses the flips at $p$ and $P_b p$, respectively.
Both regions have size $(1/2+o(1))n$. Put
$y=n^{-1}\sum_{p\in V}\eta(p)$. In each orientation the mean
number of common inputs divided by $n$ is at least $2y^2-o(1)$
by Cauchy. A common input loses a cross in the original matchings,
apart from the preceding failures. Charge the loss to the first
output missing in the other matching, or vice versa, dropping
the common-input condition. In the first orientation the resulting
upper bound is $2n^{-1}\sum_V\eta(1-\mathbb E[I_s\mid u,\omega])$
up to errors, and in the second use $J_s$. Averaging gives
$$
        2y^2\le n^{-1}\sum_V\eta(1-\eta+\rho)+o(1)
                  \le y-y^2/(|V|/n)+o(1),                       \tag{6}
$$
in mean positive excess. Here $\rho$ is the conditional probability
of $00$ and $n^{-1}\sum_V\rho=o_{L^1}(1)$ by the exact baseline
in mean. Indeed the score and reversal errors are negligible for
the original list, hence also for the dominated auxiliary law.

The same domination gives $|V|/n=1/4+o_{L^1}(1)$,
$y=1/6+o_{L^1}(1)$ by the type counts and $d_{bs}\to1/3$, and
negligible $11$ mass off $V$. Both sides of (6) tend to $1/18$.
The variance lost in its last step tends to zero, proving (5).

## 4. Transport back to the original posterior

Return to an unrewarded input posterior $\mu_u$ and use a fresh
uniform active $p$. As in equal ends put
$$
     T_s(p)=(f(p,s)+h(s,P_b p))/2,\qquad
     x=\Pr_{\mu_u}(T_s=1),\quad y=\Pr_{\mu_u}(T_s=-1),\quad
     v=x-y,\quad d=x+y.
$$
The mean of the output bit $Y=W_\omega(p)$ given $u,s,p$ is
$T_s(p)+o_{L^1}(1)$ for **both** experiments. For the original
experiment this is equal ends (5). For the auxiliary one apply
the same argument at each $b,s,u$ to the retained subset of $t$.
For any such subset, the sum of the absolute row sums of $g(p,t)$
is $o(n^2)$ uniformly, and $1/l_{u,s}$ is bounded. When summing
these bounds, the input weights at fixed $b,s$ include the
original number of $t$ times the probabilities of the messages
given $b,s$, which sum to at most one before the bounded conditioning
factors. This also pays the baseline errors. The choice of the
retained branch never reads $p$.

Average (5) at $u,p$ over auxiliary outputs. Since that experiment
changed the input law at each $u$ only by discarding $o(1)$ of
its mass, this gives in the **original** posterior
$$
                   x=(1+v)/3+o_{L^1}(1),\qquad
                   d=(2-v)/3+o_{L^1}(1).                          \tag{7}
$$
Without the per-input normalization in §2, (7) would refer to a
different posterior.

Finally, (4) for the original channel implies at every fixed $u,p$
$$
    \operatorname{Var}_{\mu_u}(\mathbb E[Y\mid s,u,p])
          \le\gamma\big(1-(\mathbb E[Y\mid u,p])^2\big).
$$
Indeed tilt $\mu_u$ by $1+\epsilon h$ with $h$ the centered
conditional output mean. The second-order input divergence is
$\epsilon^2\operatorname{Var}(h)/2$ and the binary output gives
$\epsilon^2\operatorname{Var}(h)^2/(2\operatorname{Var}Y)$ to
second order. Constant cases are immediate. The limit in
$\epsilon$ is at this fixed finite law.

Thus in any limiting probe law $d-v^2\le\gamma(1-v^2)$. We have
$|v|<1$ almost surely by the angular uncertainty argument of
equal ends §3. Also $\mathbb E v=0$ by the two linear cuts at
$b,s$ and the bounded pair marginal. But (7) now forces
$$
                     \gamma\ge\frac{2-3v}{3(1-v)} .
$$
For $\gamma<2/3$ this excludes every $v\le0$, a contradiction.
This proves (1) by varying the parameters in (3). No contraction
property for the reweighted channel was assumed.

## 5. A fixed interval below the extreme

There is a quantitative version retaining a fixed interval of
$d_{bs}$. Suppose
$$
   d_{bs}\ge 2a-1\text{ on the list},\qquad 1/2<a\le 2/3,
   \qquad 1/2\le\gamma<a .
$$
Retain the other hypotheses of §1 except convergence of $d_{bs}$
to $1/3$. For $0<\lambda<2/5$, if
$$
 a-\gamma>
 \sqrt{\frac{a(2-3a)}2\cdot\frac52
                 (1+\log((2/5)/\lambda))}
      +\frac{5\lambda}{6}(1+a-2\gamma),                            \tag{8}
$$
then the lower bound in (1) holds at this $\gamma$.

Indeed (6) still holds with $y$ no longer constant. Let
$\bar y=\mathbb E y\ge a/4-o(1)$ under the auxiliary law, since
the $11$ count is $(1+d_{bs})/8$ in mean to vanishing errors.
Use the first inequality of (6), and normalize $p$ on $A_b$.
It follows that
$$
   \mathbb E_{\rm aux}(\eta-a1_V)^2
    \le 2(1-2a)\bar y-4\bar y^2+a^2/2+o(1)
    \le a(2-3a)/4+o(1).
$$
Use the negligible $11$ errors off $V$. At fixed $u,p$ the
auxiliary mean of $\eta$ is $x+o_{L^1}(1)$ and the probability
of $V$ is $(1+v)/2+o_{L^1}(1)$ as in §4. Conditional Cauchy
on $V$ now gives in the limiting probe law
$$
       \mathbb E\frac{(d-a+(1-a)v)^2}{1+v}\le a(2-3a)/2.           \tag{9}
$$
One can first take the limiting joint law of the two conditional
means, the conditional squared error, and the original $x,y$ of
§4. The Cauchy inequality after multiplication by the conditional
probability of $V$ is closed, and $1+v>0$ almost surely.

Write $t=1+v$ and $P=(a-\gamma-(1-\gamma)v)_+$. The variance
inequality of §4 gives
$d-a+(1-a)v\le -(1+v)(a-\gamma-(1-\gamma)v)$.
Thus
$$
     \mathbb E tP^2\le a(2-3a)/2,\qquad
     \mathbb E P\ge a-\gamma,\qquad 0\le P\le1+a-2\gamma .
$$

For any event of probability $l$ in the limiting probe variables
we have $\mathbb E 1_{\rm event}t\ge l^2/5$. To check this, at
finite order use the light law and denote by $z_f,z_h$ the two
integrals on the event of the conditional probabilities of
$F(p,s),H(s,P_b p)$, with active probe normalization. The sum
is the integral of $t$ up to vanishing error. Use the negative
set calculation of [probe gains §2](ramsey/probe-gains.md), which
gives $(D-A)^2\le4A+o(1)$ for an arbitrary set with full probe
mass $D$ and integral $A$ of the **positive** probability on it.
The fresh flip and two-draw proof of that inequality does not
require that positive be the minority. For $f$ take this set in
$A_b$, for $h$ transport it to $B_b$ along $P_b$. Each gives
$(l-z_i)^2\le8z_i+o(1)$ by the half sizes. Thus
$z_i\ge l^2/10-o(1)$ for each. The same proof allows fractional
events by an independent coin. To pass to the limit it suffices to
use the continuous weights in $t$ between zero and one and then
approximate a threshold from below.

In particular $\mathbb E(c-t)_+\le \sup_l(cl-l^2/5)$ for every
real $c$, the put integral for the uniform law on $[0,2/5]$.
Comparison of decreasing convex functions follows by piecewise
linear approximation, using the same inequality at a threshold
above $2$ for the final slope. Integrating the following two
functions against that uniform law gives
$$
 \mathbb E\frac1{\max(t,\lambda)}\le
       \frac52(1+\log((2/5)/\lambda)),\qquad
 \mathbb E(1-\sqrt{t/\lambda})_+\le5\lambda/6.
$$
Split $P$ using $\min(1,\sqrt{t/\lambda})$ and its complement.
Cauchy on the first part and the cap on $P$ on the second give
the reverse of (8), as required.

In particular choose $a=133/200$, $\gamma=21/40$, $\lambda=1/50$.
Here $\log20<3$ and
$$
       \left(a-\gamma-(1+a-2\gamma)/60\right)^2
                  > 5a(2-3a) .
$$
At $R_0=n^{o(1)}$ every dense small-score list with
$d_{bs}\ge 33/100$ therefore has at least $n^{2+21/40-o(1)}$
distinct tips. In (2) we can replace the bias interval by this
one-sided threshold and $1/3+\epsilon$ in the multiplicity
exponent by $19/40+\epsilon$.

These statements are conditional obstructions. They neither
establish a supply of such positive-bias pairs nor transfer the
bias of a pair to all the representations of a common tip.

[DATA] [Exact checks](code/check_codex_diffuse_reports.py) used
300 stochastic channels, 3,900 output cap checks, 300 weighted
two-orientation charges and 3,215 ordered common-input comparisons.
The first scalar run detected an incorrect cancellation in the
variance ratio after (7). The corrected ratio is
$(2-3v)/(3(1-v))$, still at least $2/3$ for $v\le0$.
All 60 saturated and 748 variance comparisons then passed.
The squared strict margin in §5 is $3361/16000000$ even with
$\log 20$ rounded up to three. These tests are separate from
the asymptotic posterior and angular arguments.

## 6. An explicit bias curve and a spectral consequence

Take $R_0=n^{o(1)}$. For $0<\delta\le1/6$ set
$$
     C=1+\log(2/\delta),\qquad
     d_0=1/3-\delta^2/(2C).
$$
Every dense small-score list at either vanishing sign with
$d_{bs}\ge d_0$ has at least $n^{8/3-\delta-o(1)}$ tips.
In fact the exponent can be increased by a fixed positive
amount depending on $\delta$. In (8) take
$a=2/3-\delta^2/(4C)$, $\gamma=2/3-\delta$ and
$\lambda=\delta/5$. Then $a(2-3a)/2\le\delta^2/(4C)$ and
$1+a-2\gamma\le 2/3$. The right side in (8) is at most
$(\sqrt{5/8}+1/9)\delta<(23/24)\delta\le a-\gamma$.
Since the inequality is strict one may increase $\gamma$ a little.
The fixed threshold $.33$ of §5 separately gives a slightly
different numerical choice.

For an $n$ by $n$ sign $D$ write $B_D(k)$ for the squared singular
energy of $D/n$ through rank $\lceil k\rceil$. Assume additionally
that at a sequence of positive integer ranks $j$,
$$
        \liminf_n(B_f(j)+B_h(j))>0,\qquad
                       B_g(j n^{1/3+\delta})=o(1).                \tag{10}
$$
Under $K_\sigma^Y=o(1)$ we have
$$
 \lim_{\epsilon\downarrow0}\limsup_n n^{-3}
  \#\{\tau: d_{bs}\ge d_0,\ Q_\omega\le\epsilon\}=0.                \tag{11}
$$
Indeed, a contrary dense selection would have negligible mass
at $m\ge n^{1/3+\delta}$ by the strict version of the exponent
above. But all occurrences at smaller multiplicities have negligible
mass by [two heads (2)](ramsey/two-heads.md). Only the first
alternative of that result is used. Concretely, the small
multiplicity bound $U$ allows the test of $W$ against the sum
of the two adjacent heads at a separated rank $k\ge j$ with
$B_g(kU)=o(1)$. At fixed $a,b$ the $c$ columns repeat at most
$U$ times. The part through rank $kU$ of $g$ costs $o(1)$ after
squaring and **averaging** by the $b,s,c$ key. The remaining part
costs $\sqrt{kU}\lambda_{kU+1}(g)=o(1)$ by rank. Averaging $t$
on the selected list as in equal ends (5) forces vanishing mean
square of that sum of heads on a dense set of directed pairs,
contradicting [two heads (6)](ramsey/two-heads.md). Thus this
use of the result can start with just the low-score list.

In particular if $K_-^Y+|Q_*|=o(1)$ then (10) implies
$$
               \limsup_n e_Y \ \le\
               \left(\frac13-\frac{\delta^2}{2(1+\log(2/\delta))}
                      \right)^2 <\frac19 .                        \tag{12}
$$
Indeed the pair tilt is bounded below on $d_{bs}\ge d_0$
and a positive density there would violate (11). Use skew to
transfer this *pair* conclusion to the other order. This last
step uses the global score hypothesis. It does not identify any
occurrences of opposite orders. No spectral separation of the
form (10) is assumed in the preceding sections.

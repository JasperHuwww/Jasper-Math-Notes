# Reporting a label by the two equal-end events

[PROOF, provisional hand proof] We use the finite posterior optimization
in [posterior probes §2](posterior-probes.md), the elementary angular
uncertainty estimate [probe gains (2)](ramsey/probe-gains.md), and
[centre split §2](centre-split.md). Compared with
[signed erasures §1](ramsey/signed-erasures.md), keep only the
representing label as input and the actual outer tip as output.
Condition on each equal-end event separately. The output probability
in the denominator of its divergence can be computed by the shadow
cut on the remaining, unequal, event.

## 1. Statement

Use the half setting $|E|=(1/2+o(1))n^2$, $N=o(n^3)$, and
$K_\sigma^Y=o(1)$ for either one fixed sign. Put
$R_0=1+N/n^2$ and $v_*=n/R_0$. Use the triangles
$\tau=((a,s,t),(r,b,t),(r,s,c))$ with missing outer pairs at
$\omega=(a,b,c)$. The multiplicity $m$ may be the full value or
the number remaining at that tip after arbitrary occurrence
deletion. Write $z=P_b p$ on the matching at $b$, and put
$$
 W_\omega(p)=g(p,c)g(a,z),\qquad Q_\omega=2\mathbb E_p F(p,b)W_\omega(p),
 \qquad d_{bs}=2\mathbb E_p F(p,b)f(p,s)h(s,z).
$$
Use the clipped skew version of $d$ in $[-1,1]$. This changes
the displayed expression by $o(1)$ in pair absolute mean by the
angular flips and degrees, also in full occurrence mean by the
$(b,s,t)$ key. For $0<d<1$ define
$$
 \Gamma(d)=\min\left\{
       \frac{\log(2/(1+d))}{\log(1/d)},
       \frac{\log2}{\log(2/d)}
                      \right\},\qquad
       \Gamma(0)=0,\quad\Gamma(1)=1/2 .
$$
This is increasing and continuous. Here $d$ is the **agreement
fraction**, distinct from the signed $d_{bs}$.

For every fixed $0<d<1$, $0<\beta<\Gamma(d)$ and $c>0$,
$$
 \lim_{\eta\downarrow0}\limsup_n n^{-3}
 \#\left\{\tau\text{ surviving}:
 \ \frac{1+d_{bs}}2\ge d,\quad Q_\omega\le\eta,\quad
          m\ge c n/v_*^\beta\right\}=0.                           \tag{1}
$$
This is uniform in the prior deletion. A counting version holds
on every $\Omega(n^3)$ list $\mathcal L$ with
$\mathbb E_\mathcal L(Q_\omega)_+=o(1)$ and $(1+d_{bs})/2\ge d$.
If $B$ counts its distinct tips, then
$$
        \liminf\frac{\log(B/n^2)}{\log v_*}\ge\Gamma(d).           \tag{2}
$$
Only the list needs small positive score here. For example, on
$d_{bs}\ge0$ the exponent is $\log(4/3)/\log2>0.415$.

At $N=O(n^2)$ and $K_-^Y+|Q_*|=o(1)$ there is no need to test
either $Q_\omega$ or $d_{bs}$ in (1), with any
$$
                   \beta<\log(3/2)/\log3=0.3690702\ldots .                  \tag{3}
$$
Indeed $|d_{bs}|\le1/3$ in mean excess by
[mixed output charge (4)](ramsey/mixed-output-charge.md) and
$\mathbb E_\tau(Q_\omega)_+=o(1)$ by the baseline. Use $d$ just
below $1/3$. Thus **every** dense list has $B\ge n^{2.369}$
eventually in these hypotheses. This is a lower bound for the
number of different tips. It does not force any particular tip to
have many representations.

## 2. A public matching and a conditional mean

A counterexample to (1), by diagonal extraction, gives a dense
list $\mathcal L$ with vanishing mean positive score and agreement
parameter at least $d$. It uses at most $c^{-1}n^2 v_*^\beta$
distinct tips, since every selected tip has at least $cn/v_*^\beta$
surviving representations in the original surviving list, whether
or not they pass the other filters. It is enough to prove (2).

Suppose therefore $B\le n^2v_*^\beta$ along a subsequence for some
$\beta<\Gamma(d)$. Remove $b$ with fewer than $\xi n^2$ occurrences
for a sufficiently small fixed $\xi>0$. Positive density remains.
Draw a uniform occurrence on the remaining list. Give $b$ publicly,
use $s$ as input and $\omega$ as output. The prior $\pi_b$ on
$s$ has atoms at most $1/(\xi n)$. The channel conditional on
$b,s$ samples a uniform allowed $t$, each giving one occurrence.
Given $\omega$, its representing labels on this list are distinct
and equiprobable. Thus, writing $m'$ for the new multiplicity,
$$
 I(s;\omega\mid b)\le\log n-\mathbb E\log m'
       \le\log(n B/|\mathcal L_{\rm kept}|)
       \le\beta\log v_*+O(1).                                    \tag{4}
$$
The second step uses $\mathbb E(1/m')\le B/|\mathcal L_{\rm kept}|$.

For a fresh uniform $p$ on the active rows of $b$, put
$$
          T=\tfrac12(f(p,s)+h(s,z))\in\{-1,0,1\},\qquad
          Y=W_\omega(p).
$$
On this law
$$
            \mathbb E_{b,s,p}
              |\mathbb E[Y\mid b,s,p]-T|=o(1).                   \tag{5}
$$
In fact the two baseline tests give $Y=f(p,s)$ when
$g(p,t)=\sigma$ and $Y=h(s,z)$ otherwise, with vanishing absolute
error in this law. The selected positive set is contained in the
positive set of $Y$ off negligible error and has normalized size
$1/4+o(1)$ in occurrence mean, so $(Q_\omega)_+$ pays the remaining
error. See also [signed erasures (2)](ramsey/signed-erasures.md).
Average over the subset of $t$ at fixed $b,s$. The term beyond
$T$ is $\sigma(f(p,s)-h(s,z))g(p,t)/2$. The absolute row mean
of the sum of $g(p,t)$ over that subset, divided by $n$, is
$o(1)$ uniformly by the cut of $g$. The prior on $b,s$ includes
the size of this very subset. Active row normalization costs a
bounded factor since the kept $b$ have $\Omega(n^2)$ occurrences
and we may discard atypical degrees at the start. In particular
(5) holds on arbitrary dense lists, even when the surviving $t$
depend on the scores.

## 3. Two report costs on the same posterior

Choose $\gamma<\Gamma(d)$ and $\alpha<1$ with
$\beta<\alpha\gamma$. Apply [posterior probes (3)–(5)](posterior-probes.md)
at each $b$ with $K=v_*^\alpha$, heavy tolerance
$\epsilon=(\log v_*)^{-1/2}$ and bonus $2/\epsilon$. By (4) the
unrewarded messages have probability bounded below since the
bonus is $o(\log v_*)$. Include $b$ in the message $u$. Its
posterior $\mu_u$ satisfies
$$
 \mathrm{KL}(\mu' W_b\Vert\mu_u W_b)
       \le\gamma\,\mathrm{KL}(\mu'\Vert\mu_u)
                         \quad(\mu'\ll\mu_u),                     \tag{6}
$$
where $W_b$ here denotes the channel to the tip. For each such
message the posterior mass on atoms exceeding $K\pi_b(s)$ is
below $\epsilon$. Conditional on the light part, its maximal atom
is $O(v_*^\alpha/n)=o(1/R_0)$. Averaged over the messages the
label atoms are $O(1/n)$ also after either conditioning. The
channel given $b,s$ is unchanged. For the report inequalities
we use the **full** unrewarded posterior, including the heavy
part. For angular uncertainty alone remove that part and use that
its probability tends to zero.

Under the unrewarded law, at $u,p$ set
$$
 q_+=\Pr(T=1\mid u,p),\quad q_-=\Pr(T=-1\mid u,p),\qquad
 V=q_+-q_- .
$$
Pass to a subsequential limiting distribution of the two numbers
$q_+,q_-$. In this law
$$
    \mathbb E(q_++q_-)\ge d,\qquad
    q_\pm\le ((1\pm V)/2)^{1/\gamma},\qquad |V|<1\ {\rm a.s.}     \tag{7}
$$
For the first assertion the active fraction of $T\ne0$ at $b,s$
is $(1+d_{bs})/2+o(1)$ in pair absolute mean. The marginal of
$b,s$ still has bounded density.

For the second assertion, (5) persists in mean by conditioning on
an event of positive probability in a message drawn from $b,s$.
The conditional output probabilities of $\pm1$ are thus
$(1\pm V)/2+o_{L^1}(1)$. Where $q_\pm\ge\lambda>0$, condition
the input on $T=\pm1$ respectively at this fixed probe. The input
divergence is $\log(1/q_\pm)$. The corresponding output bit equals
the specified sign with probability $1-o(1)$ in integrated error
at most the error in (5) divided by $\lambda$. Data processing in
(6) gives
$$
            \log(2/(1\pm V))\le\gamma\log(1/q_\pm)
$$
in the limit where $q_\pm>0$. Formally take the joint limit also
of the output probabilities and integrated absolute conditional
errors as random variables on $u,p$, the latter tending to zero.
Use lower semicontinuity of binary divergence on the event of
positive limiting $q_\pm$. This proves both inequalities, including
the zero cases without evaluating a conditional distribution there.

Finally $|V|=1$ would make $f(p,s)$ deterministic under the posterior.
For a quantitative exclusion take the event $|V|\ge1-\lambda$
on active probes using the full posterior. The minority probability
of $f(p,s)$ there is at most $\lambda$, hence at most
$\lambda/(1-\epsilon)$ in the light law. Use the integrated
uncertainty [probe gains (2)](ramsey/probe-gains.md) with $u$ as
parameter and the labels as the random vertices, $p$ uniform on
**all** rows. The event includes its own activation. Its probability
$D$ satisfies
$$
       D\le \lambda D/(1-\epsilon)
                     +\sqrt{6\lambda D/(1-\epsilon)}+o(1).
$$
Changing the parameter weights between the original unrewarded and
the light law costs $o(1)$. Returning to active rows costs a bounded
factor. First let $n$ grow and then $\lambda$ decrease. No endpoint
atom survives.

## 4. Scalar conclusion

Let $r=1/\gamma>2$ and $a=|V|$. The larger of $q_+,q_-$ is at
least $a$. By (7),
$$
      a\le((1+a)/2)^r,\qquad
         q_++q_-\le 2((1+a)/2)^r-a .
$$
The strictly convex function $((1+a)/2)^r-a$ has exactly two roots
on $[0,1]$, namely $a_r\in(0,1)$ and $1$, with derivative positive
at $1$. Thus $a\le a_r$ almost surely. By convexity on this smaller
interval the last bound is at most
$$
                           \max(2^{1-r},a_r).
$$
Both terms are strictly below $d$ by the choice of $\gamma$.
This contradicts (7), proving (1) and (2). The zero at $a=1$
is why it matters to apply angular uncertainty before the scalar
comparison.

## 5. Skew pairs and average information

For any dense list with vanishing mean positive score, write $m$
for its own multiplicity. There is a pointwise version in occurrence
mean,
$$
  \mathbb E_\mathcal L\left(
       \Gamma((1+d_{bs})/2)-\frac{\log(n/m)}{\log v_*}
                       \right)_+=o(1).                            \tag{8}
$$
Indeed the expression is bounded by $1/2$. Bin the argument of
$\Gamma$ into intervals of sufficiently small fixed mesh, using
uniform continuity. A positive fixed deficit on one such interval
contradicts (1) at a slightly smaller exponent than the value at
its lower endpoint. Bins near zero require no estimate.

Take the full list and $K_-^Y+|Q_*|=o(1)$, still allowing
$N=o(n^3)$. Put $e_Y=\mathbb E_{bs}d_{bs}^2$. Then
$$
 \boxed{\quad
   \mathbb E_\tau\log(n/m)\ \ge\
   \big(\log(4/3)/\log2+e_Y/32-o(1)\big)\log v_* .\quad}          \tag{9}
$$
On this list $(b,s)$ has density $1+d_{bs}$ up to $o(1)$ in
$L^1$ against uniform pairs. Indeed the count equals the number
of $b$-edges with both ends active at $s$ up to $o(n^3)$ total
angular errors, and both linear terms in the expansion are negligible
by the shadow cuts. Put $D=(1+d_{bs})/2$ and $H(x)=x\Gamma(x)$.
Thus the mean of the first term of (8) equals
$\mathbb E_{bs}(H(D)+H(1-D))+o(1)$ by skew.

Here is a scalar verification covering $D$ all the way to zero.
Write $c=\log 2$, $a=\log(4/3)/c$ and $b=a+(a-1/3)/c$. We claim
$$
       H(x)\ge a/2+b(x-1/2)+(x-1/2)^2/16 \quad(0\le x\le1).
                                                                    \tag{10}
$$
For the first branch of $H$, use
$$
 H_1(x)=x\int_0^1\frac{x^t}{1+x^t}\,dt,\quad
 H_1''(x)=\int_0^1\frac{t x^{t-1}}{(1+x^t)^2}
                  \left(1+t\frac{1-x^t}{1+x^t}\right)dt\ge1/8.
$$
Its value and slope at $1/2$ are $a/2,b$. For
$H_2(x)=cx/\log(2/x)$ and $L=\log(2/x)$,
$$
             H_2''(x)=\frac{c}{xL^2}(1+2/L) \ge 1/2 ,
$$
since $xL^2=2L^2e^{-L}\le8e^{-2}$ and $ce^2>4$, with $e$ here
Euler's number. Its lower quadratic at $1/4$ is
$$
          1/12+(1/3+1/(9c))(x-1/4)+(x-1/4)^2/4.
$$
Subtract the right side of (10). In $x-1/4$ the constant exceeds
$0.005$, the linear coefficient has magnitude below $0.009$ and
the quadratic coefficient is $3/16$. This proves (10) also on
the second branch. Continuity handles endpoints. Adding (10) at
$D,1-D$ proves (9).

In particular, at quadratic count the full occurrence geometric
mean of $m$ is at most $n^{1-a-e_Y/32+o(1)}$. This is a geometric
mean, with $m$ sampled by occurrences, not by tips. A separate
count bound follows by retaining $d_{bs}\ge0$, of occurrence mass
at least $1/2-o(1)$ by skew and the tilt, giving $B/n^2\ge
v_*^{a-o(1)}$. More precisely one may retain $d_{bs}\ge u$
on a subsequence with $0\le u<\liminf\sqrt{e_Y}$ and obtain
exponent $\Gamma((1+u)/2)$ by (2). The same count conclusion
holds for any dense restriction on which the stated lower
threshold is met.

The small-score or sufficiently small positive-score filter is
essential to the use of (5). These results do not assert a positive
lower bound on either individual reversal bit or on $N/n^2$.

[DATA] [Checks](code/check_codex_equal_end_reports.py) used rational
log intervals, 388 passing report pairs on finite probability
grids, 788 kept public matchings and 22,438 probe tests including
13,034 deterministic slots. The 9,912 weighted means keep both
the signed cut remainder and the actual baseline errors. These
computations do not verify the asymptotic posterior selection.

# Negative probe tests after revealing a tip

[PROOF, provisional hand proof] The positive common-input count in
[diffuse reports](diffuse-reports.md) charges a second moment after
conditioning on a tip. On the complementary probes the same conditional
law is sufficiently diffuse for the negative activation inequality.
This gives a quadratic bias interval without the logarithm in
[diffuse reports §6](diffuse-reports.md).

## 1. Statement

Use the half setting $N=o(n^3)$, $R_0=1+N/n^2$, $v_*=n/R_0$
and $K_\sigma^Y=o(1)$ for either sign. Take any list of
$\Omega(n^3)$ distinct triangles with mean $(Q_\omega)_+=o(1)$
and write $B$ for the number of its different tips. For
$0<\delta\le1/6$ suppose that on the list
$$
     d_{bs}\ge \frac13-\frac45\delta^2,\qquad
                  \limsup\log R_0/\log v_*\le r<\infty .
$$
With $\gamma=2/3-\delta$ we have
$$
  \liminf \frac{\log(B/n^2)}{\log v_*}
     \ \ge\ \gamma\left(1-\frac{\gamma r}{1-\gamma}\right).       \tag{1}
$$
In fact the exponent can be increased by a fixed positive
amount at $r=0$. Thus at $R_0=n^{o(1)}$, for **every** fixed
$C>0$, even after arbitrary occurrence deletion, a negligible
original fraction of surviving occurrences satisfy simultaneously
$$
 d_{bs}\ge\frac{14}{45},\qquad Q_\omega\le o(1),\qquad
                    m_{\rm remaining}\ge C\sqrt n .               \tag{2}
$$
Here and below the small score condition means any tolerance
tending to zero. The same holds for the original multiplicity.
Indeed such a list has at most $O(n^{5/2})$ tips by the original
occurrence count. This uses the bias of the representing ordered
label pair, with no transfer of the multiplicity to its reverse.

## 2. A second use of diffuseness

On a contrary subsequence assume $B\le n^2v_*^\beta$ and choose
$0<\alpha<1$ with
$$
     \beta<\alpha\gamma,\qquad (1-\gamma)(1-\alpha)>\gamma r .
$$
Apply [diffuse reports §§2–4](diffuse-reports.md) through its
first inequality of (6) and its variance contraction, without the
saturation conclusions. We recall the relevant laws.

The message $u$ includes $b$, the original posterior input is $s$,
and its output is the tip $\omega$. Use a fresh uniform $p\in A_b$
and put $z=P_b p$, $I=F(p,s),J=H(s,z)$, $T=I+J-1$, $Y=W_\omega(p)$.
Under the original posterior set
$$
       v=\mathbb E[T\mid u,p],\quad d=\mathbb E[T^2\mid u,p],
                      \quad t=1+v .
$$
Here $t$ is a real number, unrelated to the internal symbol of a
triangle. Under the auxiliary law the input has lost only $o(1)$
total variation, uniformly in $u$. Its output channel has changed
by bounded reweighting at each retained input. In both laws
$\mathbb E[Y\mid u,s,p]=T+o_{L^1}(1)$ by the cut in the internal
symbol. Thus in either law
$$
 \Pr(Y=+\mid u,p)=t/2+o_{L^1}(1),\qquad
 \mathbb E[1_{Y=-}(I+J)\mid u,p]=(1-d)/2+o_{L^1}(1).              \tag{3}
$$
Indeed $I+J=1+T$. Pass to any joint limiting law of $t,d$.
By the cuts and the original contraction, with $c=1-\gamma$,
$$
  \mathbb E t=1,\quad a=\mathbb E d\ge 2/3-2\delta^2/5,\quad
      |t-1|\le d,\qquad 1-d\ge c t(2-t).                           \tag{4}
$$
The pair average of $d$ here uses the actual unrewarded law, which
can depend on the sequence.

For a fixed continuity set $S$ of the limiting $t$ law, write
$l=\Pr(t\in S)$, $C=\mathbb E 1_S t$. Test on $t\in S,Y=-$
in the auxiliary experiment. Write $D=l-C/2$ for the limiting
mass and let $z_I,z_J$ be the corresponding integrals of $I,J$,
passing to a subsequence. By (3) and (4),
$$
                 z_I+z_J=\mathbb E 1_S(1-d)/2\le C/2.
$$
Now use the conditional law of $s$ given **both** $u,\omega$.
After discarding a negligible mass of parameters the maximum
atom is $o(1/R_0)$ and the averaged atoms are $O(1/n)$, by the
per-input normalization of diffuse reports §2. The set being
tested can read $Y$ because the parameter includes $\omega$.
For $I$ use uniform probes on all rows, imposing membership in
$A_b$ in the set. For $J$ use all symbols and the transported set
in $B_b$. Both masses and both integrals are halved since the
public matching sizes are typical. The negative activation proof
of [probe gains §2](ramsey/probe-gains.md), which works for an
arbitrary test set when the positive integral is charged, gives
$$
             (D-z_I)^2\le 8 z_I,\qquad (D-z_J)^2\le 8 z_J .
$$
The same result follows by retaining just the negative-set push
in that proof, with no minority requirement. Each push uses a
new matching. By averaging the square roots,
$$
                   l\le\sqrt{2C}+\tfrac34 C .
$$
In particular for $0\le x<4/3$,
$$
       \boxed{\quad \mathbb E(x-t)_+
                 \le \frac{x^2}{2(1-3x/4)} .\quad}                \tag{5}
$$
Use $S=[0,x)$ and maximize $x\sqrt{2C}-(1-3x/4)C$. By continuity
of the hinge integral the result extends to every $x$ and also
gives $\Pr(t=0)=0$.

## 3. A cubic separating inequality

Put $w=(1-d)/t$ so $0\le w\le1$ and $w\ge c(2-t)$.
We first record the positive counterpart to (5),
$$
       \mathbb E t(w-m)^2
            \le (1-a-m)^2+\frac{a(2-3a)}2                         \tag{6}
$$
for every real $m$. In active units the common-input comparison
gives $\mathbb E\eta^2\le a/2-a^2/4+o(1)$ for the auxiliary
posterior probability $\eta=\Pr(IJ=1\mid u,\omega,p)$.
Indeed $\mathbb E\eta=a/2+o(1)$ by the two linear cuts and (4).
The first inequality of diffuse reports (6) gives this bound by
Jensen on the conditional mean of $\eta$. At $u,p$ its mean
tends to $(d+v)/2=t(1-w)/2$ in the limiting law. The mass off
$Y=+$ vanishes, and $Y=+$ has probability $t/2$ there. Conditional
Cauchy gives $\mathbb E t(1-w)^2\le a-a^2/2$, using a positive
cutoff on $t$ before taking the limit. Expand and use
$\mathbb E tw=1-a$ to obtain (6). In particular $a\le2/3$.

Choose
$$
 m=1/3-\delta/2,\quad k=2-m/c,\quad
 R=k-1=3\delta/(2c),\quad b_0=1+3R/4,\quad x=R/2 .
$$
Thus $0<R\le1/2$ and $x=2(k-b_0)$. For $h(t)=t(k-t)_+^2$
let $\ell$ be its affine tangent at $b_0$. On $0\le t\le k$,
$$
                 \ell(t)-h(t)=(b_0-t)^2(x-t).
$$
Beyond $k$ the tangent is nonpositive by its slope and value at
$k$. On $[0,x]$ the loss $L(t)=(b_0-t)^2(x-t)_+$ is convex, and
its zero extension to $[x,\infty)$ stays convex. It is an integral
of $(s-t)_+$ with nonnegative weights on $0\le s\le x$, including
the derivative jump at $x$. Applying (5) with denominator frozen
at $x$ gives
$$
      \mathbb E L(t)\le
      \frac{\int_0^x L(t)\,dt}{1-3x/4}
        =\frac{x^2(b_0^2-2b_0 x/3+x^2/6)}{2(1-3x/4)} .
$$
Here $\int_0^x(s-t)_+\,dt=s^2/2$. By $w\ge c(2-t)$,
$$
 \mathbb E t(w-m)^2\ge c^2\mathbb E h(t)
 \ge \frac{9\delta^2}{64}
 \left[7+9x-\frac{2(b_0^2-2b_0x/3+x^2/6)}{1-3x/4}\right].         \tag{7}
$$
On the other hand, $e=2/3-a\in[0,2\delta^2/5]$, so the right side
of (6) equals
$$
            \delta^2/4+(1+\delta)e-e^2/2
                \le\delta^2(1/4+2(1+\delta)/5).
$$
The lower bound (7) is strictly larger. After dividing by
$\delta^2$ and multiplying the difference by
$64(1-3x/4)(9-6R)$, substitute $\delta=2R/(9-6R)$ and $y=2R$.
The resulting cubic is
$$
        \frac{153}{5}+\frac{1267}{80}y-\frac{19497}{320}y^2
                                  +\frac{1035}{64}y^3 .
$$
It is concave on $[0,1]$ and positive at both ends. This proves
(1). For each fixed $\delta$ the inequality remains strict on
increasing $\gamma$ slightly while keeping the bias cutoff fixed.
For example keep $m$ fixed and recompute $k,R,b_0,x$ from $c$,
using the unscaled tangent lower bound $c^2(\ell(1)-\mathbb E L)$
with the same explicit loss estimate. All inequalities needed for
the tangent and (5) persist by continuity. This proves (2).

## 4. Selected exponents and a spectral consequence

[Public subset §§2–4](public-sample.md) shows that the derivation
of (3)–(7) remains valid at **all** $N=o(n^3)$ whenever
$\beta<\alpha\gamma$ and $0<\alpha<1$. In particular the second
condition in §2 involving $r$ can be omitted by using that experiment.
The following table gives strict lower bounds on
$\liminf\log(B/n^2)/\log v_*$ at the indicated lower bounds
$D$ on $d_{bs}$.

| $D$ | $\gamma$ | $1000m$ | $1000x$ |
|---:|---:|---:|---:|
| .310 | .5005 | 271 | 213 |
| $14/45$ | .505 | 273 | 211 |
| .315 | .520 | 277 | 203 |
| .320 | .543 | 284 | 188 |
| .325 | .570 | 293 | 166 |
| .330 | .606 | 306 | 125 |
| .332 | .629 | 316 | 88 |
| .333 | .648 | 324 | 50 |

Here use the displayed $m,x$, $c=1-\gamma$, $k=2-m/c$,
$b_0=k-x/2$, and $a_0=(1+D)/2$. The upper bound (6) is
decreasing in $a\ge a_0$ up to $2/3$, as $m<1-a_0$ and
the derivative is $2m-1-a$. For each row the rational test is
$$
 c^2\left((k-1)^2+(b_0-1)^2(x-1)
   -\frac{x^2(b_0^2-2b_0 x/3+x^2/6)}{2(1-3x/4)}\right)
                 >(1-a_0-m)^2+a_0(2-3a_0)/2 .                    \tag{8}
$$
This compares the same tangent lower bound with (6). In all
rows $1<b_0<k$, $0<x<1$ and the tangent slope is negative.
Strictness allows a small increase of $\gamma$ with $x,m$
fixed. In particular with $D=.31$ the original fraction at
small scores and $m_{\rm remaining}\ge Cn/v_*^{.5005}$ tends
to zero for every fixed $C>0$, by the same count as (2).

If $j$ has $\liminf(B_f(j)+B_h(j))>0$ and
$$
                      B_g(jn/v_*^\gamma)\to0,
$$
there is no dense small-score list at the corresponding bias
cutoff $D$. Indeed [two heads (2)](ramsey/two-heads.md)
removes the lower multiplicities. At global $K_-^Y+|Q_*|=o(1)$
it follows that $\limsup e_Y\le D^2$ by the pair tilt and skew,
as in [diffuse reports §6](diffuse-reports.md).
This applies also to the curve of public subset (1). When
$n/v_*^\gamma\ge\sqrt n$ the stated spectral hypothesis
already excludes dense small-score lists without a bias filter
by the two-head result. The improvement concerns smaller ranks.

[DATA] [Exact checks](code/check_codex_negative_reports.py) give
cubic endpoint values $153/5,269/160$ and positive margins in
all eight rows. An initial trial to increase the endpoint exponent
by $.001$ with the unchanged simpler tangency and the relaxed
upper bound in §3 failed. The table uses (8), keeping the full
upper bound and choosing the tangent separately. The checks include
1,848 tangent tests, 924 hinge expansions, 500 finite posterior
means and 5,028 negative hinge comparisons. They do not verify
the asymptotic cut and information arguments.

[Update] The two direct angular tests in
[two representations](two-representation-tests.md) supersede the
tip-count bounds in this note. They also remove the bias restriction.
The hinge estimate after revealing the tip uses different information
and is retained separately.

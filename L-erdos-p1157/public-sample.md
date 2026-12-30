# Announcing a random set containing the input

[PROOF, provisional hand proof] This removes the growth restriction on
$R_0$ in [diffuse reports](diffuse-reports.md) and
[negative reports](negative-reports.md). The alphabet on which to
optimize has size about $v_*=n/R_0$ even if $v_*$ tends to infinity
arbitrarily slowly. The useful estimate after revealing the tip is
on the **averaged law of two distinct inputs**. A uniform estimate of
order $o(1/R_0)$ on individual conditional atoms is unnecessary.

## 1. Statement

Use $N=o(n^3)$ in the half setting, $K_\sigma^Y=o(1)$ for either
sign, $R_0=1+N/n^2$ and $v_*=n/R_0$. Let $\mathcal L$ be any
$\Omega(n^3)$ list of distinct triangles from
[equal ends §1](equal-end-reports.md), of mean $(Q_\omega)_+=o(1)$.
Write $B$ for the number of its tips. Then
$$
   \liminf \frac{\log(B/n^2)}{\log v_*}
   \begin{cases}
     \ge 2/3 &\text{if }\mathbb E_\mathcal L|d_{bs}-1/3|=o(1),\\
     >2/3-\delta &\text{if }d_{bs}\ge 1/3-4\delta^2/5
                                \quad(0<\delta\le1/6).
   \end{cases}                                                     \tag{1}
$$
In the second line the strict excess can be taken to depend only on
$\delta$. More choices of strict exponents are given in
[negative reports §4](negative-reports.md). The conclusions concern
a given dense list. They do not force large biases on any list.

## 2. A public subset before optimization

Suppose $B\le n^2v_*^\beta$ along a subsequence and fix
$0<\gamma<1,\ 0<\alpha<1$ with $\beta<\alpha\gamma$.
Sample an occurrence on the list uniformly, with input label $s$,
public label $b$ and output $\omega=(a,b,c)$. Given $s$, draw $J$
uniformly among all $\ell$-subsets of the label set containing $s$,
where $\ell=\lfloor v_*\rfloor$. This is independent of every other
variable given $s$. Make $J$ public along with $b$. Thus
$$
 \begin{split}
 I(s;\omega\mid b,J)
   &=I(s;\omega\mid b)-I(J;\omega\mid b)\\
   &\le\log n+\log(B/|\mathcal L|)
    \le\beta\log v_*+O(1).                                        \tag{2}
 \end{split}
$$
In fact the input given a tip is uniform over its different
representations by the Latin key, and the mean of their inverse
multiplicity is $B/|\mathcal L|$.

Apply [posterior probes §2](posterior-probes.md) separately at each
$b,J$ of positive mass with threshold $v_*^\alpha$, reward
$2/\epsilon$ and tolerance $\epsilon=(\log v_*)^{-1/2}$.
By (2) and the information charge there, the unrewarded probability
is at least $1-\beta/(\gamma\alpha)-o(1)$. Now discard public values
with fewer than $\xi n\ell$ allowed occurrences, for fixed small
$\xi>0$. This costs at most $\xi n^3/|\mathcal L|$. Indeed each
public value has mass equal to its count divided by
$|\mathcal L|\binom{n-1}{\ell-1}$, and there are at most
$n\binom n\ell$ values. Thus one can retain positive probability.
We may also discard atypical matching sizes. The information bound
was used **before** these discards.

Let $u$ include $b,J$ and the remaining unrewarded message. Write
$\mu_u$ for its label posterior and $W_b$ for the channel to the tip.
The channel given $b,s$ does not depend on $J$. We have
$$
 D(\mu' W_b\Vert\mu_u W_b)\le\gamma D(\mu'\Vert\mu_u)
               \quad(\mu'\ll\mu_u).
$$
A set of light labels of mass at least $1-\epsilon$ at each $u$
has atoms at most $v_*^\alpha/(\xi\ell)$. Indeed each $s$ has at
most $n$ occurrences at fixed $b$. Before forming any auxiliary law,
the retained distribution of the occurrence and $J$ is dominated
by a constant times their original joint law. This follows by
conditioning on an event of positive total probability, even
though individual public values may be very rare.

## 3. Revealing the output and resampling the input

For light $s$ of positive mass let $\pi_{u,\omega}(s)$ denote the
original posterior also given the tip. Use
$L=\exp(\sqrt{\log v_*})$ and keep just
$\pi_{u,\omega}(s)\le1/L$ at this $u,s$. As in
[diffuse reports §2](diffuse-reports.md), with
$h_s=\log(1/\mu_u(s))$ and $l_{u,s}$ the probability kept under
$W_b(s,\cdot)$,
$$
 (1-l_{u,s})(h_s-\log L)\le\gamma h_s+\log 2 .
$$
Here $h_s\ge(1-\alpha)\log v_*-O_\xi(1)$, so
$l_{u,s}\ge 1-\gamma-o(1)$ uniformly. Use the auxiliary experiment
of that section, conditioning the inputs on the light part and
the outputs separately at each retained input. The joint law of
the occurrence and $J$ is still bounded by a constant times the
initial law. In particular for each $i\ne j$,
$$
       \Pr_{\rm aux}(s=i,\ j\in J)
                \le \frac{C}{n}\frac{\ell-1}{n-1} .               \tag{3}
$$
We use the original random set here. No claim is made that it
remains uniform after selection.

At each $u,\omega$, conditional input masses before the final
normalization are bounded by $C'/L$ relative to the original
output law given $u$. Where their sum is below $L^{-1/2}$ the
total auxiliary probability is at most $L^{-1/2}$. Off these
exceptional parameters draw $s,s'$ independently in the auxiliary
posterior given $u,\omega$. Each conditional atom is then at most
$C'/\sqrt L$, and the second label belongs to $J$. Equation (3)
gives the following estimates, using subprobabilities with the
exceptional parameters removed,
$$
 \begin{split}
 \Pr(s=i)&=O(1/n),\qquad \Pr(s=s')=o(1),\\
 \sup_{i\ne j}\Pr(s=i,s'=j)
     &\le \frac{CC'}{n\sqrt L}\frac{\ell-1}{n-1}
                           =o(1/(nR_0)).                          \tag{4}
 \end{split}
$$
The exceptional parameters can be charged by their mass in all
bounded tests below. In particular they are removed only after the
per-input normalization. Without the factor $(\ell-1)/(n-1)$,
this argument with the present $L$ would not pay for the angle errors.

## 4. Checking the uses of the atom bound

The original law still has the variance contraction of diffuse
reports §4. Both conditional means of the output bit there hold
with $J$ included. At fixed $b,s$, the law of $J$ and then of
the message is independent of the internal symbol. For the
auxiliary mean the retained subset of symbols may depend on both,
but the cut bound on its absolute row sums is uniform and
$1/l_{u,s}$ is bounded. The weights on all $J$ and messages at
this $b,s$ sum to a bounded number relative to the original law.
The linear cuts, pair loads and baseline exceptions therefore
still apply. In particular the $d$ average in negative reports (4)
uses the prescribed bias of the original list.

The two common-input counts in diffuse reports (6) use (4) directly.
The sum over distinct ordered label pairs of the numbers of common
inputs with both opposite crosses occupied is $O(N)$. Thus the
normalized loss is $o(1)+o(N/(n^2R_0))=o(1)$, in either orientation.

For clarity, we verify the negative activation estimate with (4)
in place of a uniform conditional atom bound. Rename the hidden
label as row $i$, and write $G(i,z)$ for the shadow being probed.
At each parameter $(u,\omega)$ let $\nu$ be the auxiliary posterior
and $S$ any subset of the probe part. Write $D$ for the mean
density of $S$ and $A$ for the mean integral of $G(i,z)$ on it.
We claim
$$
                           (D-A)^2\le4A+o(1).                     \tag{5}
$$
Push $\nu$ by a fresh uniform matching $P_y$. At fixed parameter
and $y$, let $b_y$ be the pushed mass, let $d_y$ be the density
of $T_y(S\cap B_y)$, and let $a_y$ be the integral of the pushed
positive probability on those rows, with full denominator and
without normalizing the pushed mass. By the flip and cuts as in
[probe gains (3)](ramsey/probe-gains.md),
$$
      \mathbb E b_y=1/2+o(1),\quad
      \mathbb E b_y d_y=D/4+o(1),\quad
      \mathbb E(b_y d_y-a_y)=A/4+o(1).
$$
Indeed $d_y=|S|/(2n)+o_{L^1}(1)$ uniformly in the chosen set.
Averaging $b_y$ over $y$ uses only typical row degrees in the
marginal law. The flip errors on the free pair $i,z$ are negligible
by that marginal bound. At each $i,z$ the surviving common-match
factor has mean $1/4+o_{L^1(i,z)}(1)$ over $y$ by the cuts. These
arguments use only the first line of (4).

The one use of a pair estimate is the positive activation bound
for two independent draws of the pushed subprobability. At each
fixed fresh $y$ the map $P_y$ is a partial injection independent
of both draws. Therefore, after averaging the parameters, the
two pushed draws retain **both** the off-diagonal bound and
the diagonal mass bound in (4). A further fresh matching charges
the double positives exactly as above. More explicitly, on
$b_y\ge\eta>0$ the two-draw comparison gives
$$
  \mathbb E 1_{b_y\ge\eta}a_y^2/b_y
                   \le 2\mathbb E(b_y d_y-a_y)+o_\eta(1).
$$
Before division the common input count is at least $a_y^2$
by Cauchy. A missing opposite cell in either order costs at most
$b_y(b_y d_y-a_y)$ by dropping one activation. Division multiplies
the double-positive error by at most $1/\eta$. Cauchy with weight
$b_y$ and then $\eta\downarrow0$ give (5). This applies to the two
transported tests of negative reports §2. There is no requirement
that the parameter be independent of the test set.

Thus for any fixed $\beta<\gamma$ one can take $\alpha<1$ close
enough to one to recover all of negative reports (3)–(7) with no
condition on $\log R_0/\log v_*$. This proves the second line
of (1), including the strict increase there. Sending $\delta$
down to zero proves the first line after discarding the negligible
fraction below each fixed bias cutoff. The tip count on the
thinned list is at most the initial one.

## 5. Checks and subsequent simplification

[DATA] [Checks](code/check_codex_public_sample.py) enumerated
916 public sets with 62 information identities, 2,682 pair
comparisons, 5,543 preserved input masses, 11,347 output fibres
and 390 fresh partial injections. The information identities use
floating point logarithms. The conditioning and pair checks use
rational arithmetic.

[Update] [Two representations](two-representation-tests.md) gives
a shorter proof of a stronger result on these lists. The public
sampling lemma is retained as a separate transfer for information
arguments that need diffuse conditional pairs after the output.

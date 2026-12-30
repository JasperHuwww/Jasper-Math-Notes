# Two fresh tests of representations of one tip

[PROOF, provisional hand proof] This gives a linear bound in $v_*$
in place of the fractional powers in [equal ends](equal-end-reports.md).
It uses [centre split §2](centre-split.md), the double-positive count in
[fresh flip (3)](fresh-flip.md) and, for the bounded end only,
[moving glue §1](ramsey/moving-glue.md).
The first test is related to [fibre descent §3](fibre-descent.md).
For the second, keep the same ordered pair of representations and
change which three coordinates are fixed. No entropy estimate, prediction
optimizer, angle Gram hypothesis or spectral assumption is needed.

**Continuation.** [Both equal types](both-equal-types.md) strengthens
the threshold in §5 to $1681/8994232$ under the same quadratic
hypotheses. [Strip products](strip-products.md) and
[tip patterns](tip-patterns.md) treat further test sets and
individual fibres.

## 1. Statement

Use the half setting $|E|=(1/2+o(1))n^2$, $N=o(n^3)$, and
$K_\sigma^Y=o(1)$ for either one fixed sign. Put
$R_0=1+N/n^2$, $v_*=n/R_0$. As in centre split write
$$
 \tau=((a,s,t),(r,b,t),(r,s,c)),\quad \omega=(a,b,c),\qquad
                   F(a,b)=G(a,c)=H(b,c)=0 .
$$
For $p\in A_b$ use $z=P_b p$ and
$$
 I_s(p)=F(p,s),\quad J_s(p)=H(s,z),\quad
 W_\omega(p)=g(p,c)g(a,z),\qquad
                Q_\omega=\frac2n\sum_{p\in A_b}W_\omega(p).
$$
For any list $\mathcal L$ of $\Omega(n^3)$ distinct triangles write
$B$ for the number of different tips on the list. Then
$$
     \boxed{\quad \mathbb E_\mathcal L(Q_\omega)_+=o(1)
                  \quad\Longrightarrow\quad B=\Omega(n^2 v_*).\quad}       \tag{1}
$$
In particular as $L\to\infty$ and $\epsilon\downarrow0$, the original
fraction of surviving occurrences with $Q_\omega\le\epsilon$ and
$m_{\rm remaining}\ge L R_0$ tends to zero, in limsup over $n$ and
uniformly in arbitrary occurrence deletions. The same holds for
the original multiplicity. Indeed a contrary diagonal list has
$B\le n^3/(LR_0)$.

With [moving glue §1](ramsey/moving-glue.md) this gives, at $N=O(n^2)$,
$$
       \boxed{\quad \lim_{\epsilon\downarrow0}\limsup_n
           n^{-3}\#\{\tau:Q_\omega\le\epsilon\}=0 .\quad}           \tag{2}
$$
This eliminates the small-score alternative for either vanishing sign
at quadratic count. In particular $K_-^Y+|Q_*|=o(1)$ is impossible
there, with $Q_*=n^{-3}\sum_\tau Q_\omega$. The assumption on one
centre statistic remains essential to this deduction.

## 2. A change of parameter in the pair law

At each $b,s$ let
$$
       V_{bs}=\{p\in A_b:I_s(p)=J_s(p)=1\}.
$$
Every occurrence at $b,s$ has $r\in V_{bs}$ and $b,s,r$ recover the
occurrence. Hence with $M=|\mathcal L|$, $k_{bs}$ its pair counts
and $D=\mathbb E_\mathcal L |V_{bs}|/n$,
$$
           D\ge\frac{\sum_{b,s}k_{bs}^2}{n M}\ge M/n^3 .            \tag{3}
$$
In particular no lower bound on $d_{bs}$ is necessary.

Use the uniform occurrence law on the list. Given its tip $\omega$
draw a second occurrence independently from the same conditional
law, with representing label $j$ and internal symbol $u$. Each
occurrence marginal is uniform. If $m_\omega$ counts the list
at $\omega$, each ordered pair has mass $1/(M m_\omega)$.

Here are two ways to condition this **same** probability law.

* Given $(\omega,s)$ the second label $j$ is uniform over $m_\omega$
  choices since a label appears only once at a tip.
* Given $(b,s,j)$, the value of $u$ determines the entire pair.
  In fact recover $a=T_j u$, $r'=T_b u$, $c=P_j r'$ from the second
  representation, then $t=P_s a$ and $r=T_b t$. Each evaluation
  is on an actual cell. The conditional law need not be uniform.

We work first at any finite order and with any nonempty list having
$m_\omega\ge l>0$ at every represented tip. Both $j$ and $u$ have
marginal atoms at most $1/(dn)$ where $d=M/n^3$, by the second
occurrence marginal and the $b,j,u$ key. For $h=(b,s,j)$ let
$P(h,u)$ denote the joint probability. The second observation gives
$$
                 \max_{h,u} P(h,u)\le 1/(M l).                    \tag{4}
$$
This bound is on the joint law. A uniform conditional bound of
order $1/l$ at every $h$ is unnecessary.

## 3. Two successive angular comparisons

For a shadow between hidden vertices and probe vertices let
$e(i,i')$ be the fraction of third-part matchings hitting both
hidden vertices with both opposite crosses occupied. Include
coincident vertices. Then
$$
                   \sum_{i,i'}e(i,i')\le n+12N/n\le12 n R_0 .
$$
Indeed each off-diagonal record uses two initial cells with a
common third coordinate and the two completing cells. All four
are distinct by linearity and use at most seven points. The
ordered choice of the initial two recovers the record.

Take any conditional distribution $\mu_h$ of the hidden vertex
at a parameter $h$ with probability $P_h$. Use any probe set known
at $h$, and a free uniform probe. If the total tested mass is $v$
and the mass with a missing shadow entry is $w$, then
$$
 v-w\le\sqrt{2w}+\sum_h P_h\sqrt{e_h},\qquad
 e_h=\sum_{i,i'}\mu_h(i)\mu_h(i')e(i,i').                           \tag{5}
$$
In fact at fixed $h$ draw two independent vertices and a common
fresh matching. The probability both have images in the test set
is at least $(v_h-w_h)^2$ by Jensen, where the subscript denotes
conditional masses. Each missing opposite cell costs at most $w_h$
by dropping one activation and using each image at most once as
the matching varies. This leaves $e_h$. Take square roots before
averaging and apply Cauchy to the missing-cell term.

On a uniform $p$ from all $n$ rows, write on $A_b$
$$
 X_\tau(p)=
   \begin{cases}
     f(p,s)&g(p,t)=\sigma,\\
     h(s,z)&g(p,t)=-\sigma .
   \end{cases}
\qquad
 \epsilon=\Pr(p\in A_b,\ X_\tau(p)\ne W_\omega(p)).
$$
The following estimates are finite. In the half regime under the
vanishing sign hypothesis, for every dense list we also have
$$
 \epsilon=\tfrac14\mathbb E_\mathcal L Q_\omega+o(1),\qquad
                   \mathbb E_\mathcal L (Q_\omega)_-=o(1).        \tag{6}
$$
Indeed [centre split (3)](centre-split.md) and its disjoint test
sizes show that the positive set of $X_\tau$ has size $n/4+o(n)$
and is contained in the positive set of $W_\omega$ up to $o(n)$
errors in occurrence absolute mean. The latter set has size
$n/4+nQ_\omega/4+o(n)$ in the same sense. If the two error
directions have different sizes the count $\epsilon$ still pays
for both.

**First test.** At $(\omega,s)$ ask on $p\in V_{bs}$ for
$I_j(p)=0$ when $\sigma=-1$, and $J_j(p)=0$ when $\sigma=+1$.
For the latter use $P_b V_{bs}$ as the probe set in the symbol
part. Its size and the number of successes are unchanged by this
bijection. Let $A$ be the resulting mass with the absence imposed.
The conditional atoms are at most $1/l$ and the marginal atoms at
most $1/(dn)$. Thus $\sum P_h e_h\le12 R_0/(d l)$ in (5), and
$$
                   D-A\le\sqrt{2A}+\sqrt{12R_0/(d l)}.            \tag{7}
$$

**Second test.** Now fix $h=(b,s,j)$. The entire set from the
first test, including the absence, is still known. Ask for the
single additional absence $G(p,u)=0$, for either value of $\sigma$.
Write $E_0$ for the resulting mass. There are at most $n^3$
parameters. In this application of (5),
$$
 \begin{split}
 \left(\sum_h P_h\sqrt{e_h}\right)^2
    &\le n^3\sum_{h,u,u'} P(h,u)P(h,u')e(u,u')\\
    &\le \frac{n^3}{M l}\sum_{u,u'}\Pr(u)e(u,u')
       \le \frac{12R_0}{d^2 l}.
 \end{split}
$$
Only (4) and the marginal bound were used. This is the reason for
taking a square root at each parameter in (5). Consequently
$$
            A-E_0\le\sqrt{2E_0}+\sqrt{12R_0/(d^2 l)},\qquad
                            E_0\le\epsilon .                       \tag{8}
$$
For the last inequality the first representation always predicts
$+1$ on $V_{bs}$. When $g(p,u)=-1$ the second representation reads
$f(p,j)$ for $\sigma=-1$ and $h(j,z)$ for $\sigma=+1$. The first
test made this value negative. Both test the **same** $W_\omega(p)$.
A negative $W$ costs a positive-to-negative error at the first
representation, a positive $W$ costs the other error direction at
the second. The two marginals agree, so the sum of these costs
is exactly $\epsilon$.

In particular put $z_0=\sqrt{12R_0/(d^2 l)}$ and
$H(v)=v+\sqrt{2v}$ for $v\ge0$. Equations (3), (7) and (8) give
$$
                d\le H(H(\epsilon)+z_0)+z_0 .                     \tag{9}
$$
If the list is dense and has vanishing mean positive score,
$\epsilon=o(1)$ and $z_0\ge d^2/6-o(1)$. Indeed
$2(d^2/6)+\sqrt{2d^2/6}<d$ for $0<d\le1$.

Finally apply this estimate to the part of the list on tips with
$m_\omega\ge M/(2B)$, which retains at least half the occurrences
and keeps the multiplicities of these tips unchanged. It has density
$d'\ge d/2$. Apply (9) with this $d'$ and $l=M/(2B)$. This proves
(1) with the explicit constant
$$
        \frac{B}{n^2v_*}\ \ge\ \frac{d(d')^6}{864}-o(1)
                          \ \ge\ \frac{d^7}{55296}-o(1).           \tag{10}
$$

## 4. The bounded end

We give the short bounded-multiplicity argument of
[positive outputs §2](ramsey/positive-outputs.md), using (3) in
place of a bias threshold. Even at $N=o(n^3)$, under the vanishing
sign assumption, the total number of different tips is $o(n^3)$.
Otherwise select one representation per tip. This list has positive
density along a subsequence. At each $b$ its positions give the
partial Latin table
$$
                       (a,s)\longmapsto c .
$$
Indeed $a,s,b$ recover the entry, $a,c,b$ recover the chosen
representation and $s,c,b$ recover $r=T_s c,t=P_b r,a=T_s t$.

On these positions use the masks $p\in V_{bs}$ and $g(a,P_b p)=+1$.
Their joint mass with denominator $n^4$ over $b,a,s,p$ is positive.
Before the second mask this is (3). At fixed $b,s$, $a$ runs
without repetition and $P_b$ is injective, so the cut of $g$
halves the mass to vanishing additive error. On the joint mask
$g(p,c)=+1$ except for negligible mass by the one-sided containment used in (6).
Choose a sequence of $b$ with positive normalized mass and vanishing
normalized failures by averaging. This contradicts moving glue (2)
on the displayed partial Latin table with the $XZ$ shadow tested
at the row $p$. No converse direction of moving glue is required.

Consequently any dense list at $N=O(n^2)$ has $B=o(n^3/R_0)$.
A contrary sequence for (2) would contradict (1). In this regime
after any deletion leaving a positive original fraction, all but
an arbitrarily small original fraction have a score above a positive
constant and surviving multiplicity greater than any prescribed
fixed bound. The constant may depend on the tolerated fraction.
No power lower bound on the multiplicity or positive lower bound
on $K_\sigma^Y$ itself follows here.

## 5. A local score floor and a reversal inequality

One can sharpen the score bound when $B=o(n^3/R_0)$. For the
first assertion here we **drop the hypothesis on** $K_\sigma^Y$.
Let $\epsilon$ be the full-row prediction error in §3, for a
fixed sign on a dense list. Then
$$
      \epsilon\ \ge\ \frac{2D^4}{2+D^2}-o(1)
      \qquad\text{if } B=o(n^3/R_0).                              \tag{11}
$$
This uses only the half assumptions, the specified list and its
number of tips. As in §2 one may discard whole tips of multiplicity
below $l$ with $l/R_0\to\infty$ sufficiently slowly. All bounded
marginals change by $o(1)$. Two improvements to (7)–(8) give (11).

**Restrict the first inputs.** Define $A_I,A_J$ as the masses of
$p\in V_{bs}$ with $I_j=0$ and $J_j=0$ respectively. For the first
use $T_s$ at the tip, retaining outputs $p$ in $V_{bs}$. Each
retained input $P_s p$ lies outside $B_b$ by the flip at $p$.
For the second use $P_s$ retaining outputs $P_b p$ for $p\in V_{bs}$.
The inputs $T_sP_b p$ lie outside $A_b$ by the flip at $P_b p$.
Here and below discard failures, which cost $o(1)$ in the list law
with a free probe since every angle leaves at most $n$ choices of
the original internal symbol. Both outside regions have density
$1/2+o(1)$ in absolute list mean. Take the two independent
representations at a tip and count common retained inputs in
either orientation. The mean is at least $2D^2-o(1)$ in full
units by Cauchy over the tip and the outside region. Each missing
opposite output in the **original** matching costs at most $A_I$
in the first orientation or $A_J$ in the second. The probability
of double positives is $o(1)$ as in (7). Thus
$$
                        A_I,\ A_J\ge D^2-o(1).                    \tag{12}
$$

**Use both output signs.** For $I_j=0$ ask for $g(p,u)=\sigma$,
and for $J_j=0$ ask for $g(p,u)=-\sigma$. In the test asking for
$-1$ use $p$ against the symbol $u$ as before. In the one asking
for $+1$ use $P_b p$ against the row $r'=T_b u$ and ask for
$g(r',P_b p)=-1$. This costs $o(1)$ by the flip at $b$ with the
second occurrence marginal. At fixed $h=(b,s,j)$, $r'$ determines
$u$ injectively. Its marginal atoms are again at most $1/(dn)$
by the $b,j,r'$ key. Hence the pre-square-root estimate in (8)
applies in both cases. The two requested events are disjoint up
to the flip errors. In both, $X_\tau=+1$ and the other prediction
is $-1$. Their total mass is at most $\epsilon+o(1)$ without using
any reversal hypothesis.

We record the slight sharpening of (5) for each second test.
At a parameter with probe set of mass $v_h$ and miss integral
$w_h$, the one-direction charge is at most
$w_h-w_h^2/v_h$. Indeed sum $\theta(1-\theta)$ over the probe set
for its pointwise occupation probabilities, and apply Cauchy to
$1-\theta$. Use zero at $v_h=0$. Consequently
$$
 (v_h-w_h)(1+2/v_h)\left(\frac{v_h^2}{2+v_h}-w_h\right)
                    \le e_h .
$$
When the bracket is positive the first two factors have product
at least $2$. Since $\sum P_h\sqrt{e_h}=o(1)$, averaging and using
convexity of $v^2/(2+v)$ gives $w\ge v^2/(2+v)-o(1)$. Apply this
with $v=A_I,A_J$ and use (12) to obtain (11).

In particular, at $N=O(n^2)$ and either vanishing sign, (6) and
§4 imply in original occurrence absolute mean of the positive
deficit
$$
      \boxed{\quad Q_\omega\ \ge\
            \frac{8x_{bs}^4}{2+x_{bs}^2},\qquad
                   x_{bs}=\frac{|V_{bs}|}n .\quad}                \tag{13}
$$
To localize choose a dense sublist of fixed positive deficit,
then bin $x_{bs}$ in sufficiently short fixed intervals. The
variation in the continuous right side can be made smaller than
the deficit in a single positive bin. Use (11) in that bin. Here
$x_{bs}$ can be replaced by $(1+d_{bs})/8$ by the pair counts
in [centre split §6](centre-split.md).

On the **entire** occurrence list of density $1/8+o(1)$ we have
$D\ge1/8-o(1)$ by (3). There $\epsilon=2Q_*+32K_\sigma^Y+o(1)$
even without a vanishing sign. Indeed the count of positive-to-negative
errors divided by $n^4$ is $2K_\sigma^Y+o(1)$ by centre split (3)
and the flip at $b$. Add twice this mass to the difference of the
two positive-set masses $Q_*/4+o(1)$ and divide by $1/8+o(1)$.
Therefore at $B=o(n^3/R_0)$,
$$
            Q_*+16 K_\sigma^Y\ge 1/8256-o(1).                     \tag{14}
$$
At $N=O(n^2)$ with a vanishing sign, $B=o(n^3)$ holds by §4, so
$\mathbb E_\tau Q_\omega\ge1/1032-o(1)$. In particular, if
$N=O(n^2)$ and $\limsup Q_*<1/8256$ then **both** centre
statistics have positive lower limits, by contradiction along
each subsequence on which one tends to zero. This includes
$D_4(g)n^{-3}\sum_\omega m_\omega^2=o(1)$ by centre split (3a).
The score threshold is additional.

## 6. Finite accounting

[DATA] [Checks](code/check_codex_two_representation_tests.py) on
134 nonempty partial boards using cyclic and binary tables compared
19,573 ordered pairs of representations, including 14,498 with
different labels. Both changes of parameter and both signs were
tested. There were 72,266 conditional comparisons, 4,504 comparisons
using the outside input sets, 48,894 sharpened charges and 32,957
opposite predictions in the additional transported test. The tests
keep the actual double positives and flip errors. These finite
checks do not certify the limiting cuts or the removal input.

## 7. Spectral and marked consequences

### Surviving multiplicity

Suppose again that $K_\sigma^Y=o(1)$ and $N=O(n^2)$. Uniformly
over occurrence deletions, in the original denominator and with
$m$ the remaining multiplicity, we have
$$
 \lim_{\eta\downarrow0}\limsup_n\sup_{\mathcal L}
 \frac1{n^3}\#\{\tau\in\mathcal L:
   Q_\omega\le\eta\ \text{or}\ B_g(m)\le\eta\}=0,\qquad
       B_g(m)=\sum_{j\le m}\sigma_j(g/n)^2 .                       \tag{15}
$$
This drops the extra spectral hypothesis from
[outer residuals §5](ramsey/outer-residuals.md) at quadratic count.
Indeed the first event follows from (2). For the second, on a
contrary dense list at a vanishing threshold let $U$ be the largest
multiplicity on this event. Then $B_g(U)=o(1)$ and
$\sqrt U\,\sigma_{U+1}(g/n)=o(1)$ by singular value ordering. At
fixed $a,b$ test $g(p,c)$ against $1_{A_b}(p)g(a,P_b p)$ and
replace it in $Q$ by its singular head through rank $U$, at entry
scale. The sum of squared replacement errors over $c$ is at most
$4n\sigma_{U+1}(g/n)^2$ by the operator bound. Thus the mean
squared error with denominator $n^3$ over selected occurrences is
at most $4U\sigma_{U+1}(g/n)^2$. The new squared comparison has
mean at most $4B_g(U)$ by Cauchy and at most $n^2$ occurrences
per $c$. This contradicts (2). In particular (15) also holds
with $mD_4(g)$ in place of $B_g(m)$ by Cauchy. It gives simultaneous
positive score and a power lower bound on $m$ whenever
$B_g(n^\xi)\to0$ for some $\xi>0$. No polynomial decay of the
singular values is assumed in (15).

At $N=o(n^3)$ the same argument applies if
$\liminf (B_f(j)+B_h(j))>0$ and $B_g(jR_0)=o(1)$ for some sequence
of positive integer ranks $j$, using [two heads (2)](ramsey/two-heads.md).
Indeed a dense small-score list would have negligible mass at
$m\le C R_0$ for each fixed $C$, since $B_g(CjR_0)=o(1)$.
The high end contradicts (1). When $R_0=o(\sqrt n)$ this compares
at a smaller rank than $j\sqrt n$.

### Two marked arms

For the local form take any three sets of actual cells
$D_1,D_2,D_3$ and allow only triangles whose three displayed cells
belong to those marks in order. At a centre $(p,t)$ of sign
$\sigma$, use ordered labels $b,s$ with all four arms defined.
Let $K^{(t)}$ count the original double-positive products in
[centre split §1](centre-split.md) with the two edges at $t$
restricted to $D_2,D_1$ in the order $b,s$, in denominator $n^4$.
Let $K^{(r)}$ be the dual count after transposition, with
$D_2,D_3$ at the row centre. These counts impose no marks on the
other two arms. If both counts are $o(1)$, equations (1)–(2),
(13) and (15) apply to the marked list and any of its sublists,
with their respective count assumptions. To see the only change,
a positive-to-negative error of the first baseline orientation
gives equal crosses, up to the angular exceptions. Its two arms at
$t$ carry the indicated marks. Drop the other restrictions. The two
eligible label sets at fixed $p,t$ are independent, and the number
with both crosses absent differs from the number with both present
by $o(n^2)$ uniformly by the cut of $g$ on the two relabelled
rectangles. The other orientation has the dual estimate. Thus
the positive-to-negative mass in denominator $n^4$ is at most
$2(K^{(t)}+K^{(r)})+o(1)$. This proves the containment for every
marked sublist needed in (6) and §4.

In particular this works for the two ordered labels in **different**
prescribed sets, imposing the first set on the middle cell and the
second set on both arms, with the corresponding two reversal
restrictions. No balance of both-present and both-absent was used
on a nonrectangular selector of label pairs.

## 8. The two possible pairs of defect graphs

For distinct parts $U,V$ let $E_{UV}(i,i')$ be the fraction of
matchings of the third part at which the two different vertices
$i,i'$ of $U$ are present with both opposite crosses occupied in
the $UV$ shadow. Denote the undirected graph of pairs with
$E_{UV}\ge\eta$ by $D_{UV}(\eta)$. We use the ordered notation
$UV$ because the graph has vertex set $U$.

There are two ways to obtain the incompatible predictions in §5.
Each requires bounds on just two of the graphs. The first graph
in a pair pays for the first absence, and the second pays for the
absence after fixing the three labels.

| Vanishing sign | $I_j=0$ | $J_j=0$ |
|---|---|---|
| $-$ | $YX, ZX$ | $YZ, XZ$ |
| $+$ | $YX, XZ$ | $YZ, ZX$ |

For example, the upper right entry uses a missing $H(j,z)$, then
a missing $G(T_b u,z)$ which gives $g(p,u)=+1$ by the flip at $b$.
The table specifies the shadows in (5), not the matching pivots.

Suppose that, for **one** entry in the applicable row, both graphs
have $O_\eta(nr)$ edges for every fixed $\eta>0$, after optional
deletions of $o(n)$ vertices depending on the graph and threshold.
Here $1\le r=r_n\le n$. Under the subcubic half and vanishing
sign assumptions, the conclusion (1) strengthens to
$$
                     B=\Omega(n^3/r)                              \tag{16}
$$
on every dense small-score list. In particular at $r=1$ all of
(2) and (15) hold without the quadratic count hypothesis. With
both entries available at $r=1$ the full estimate (13) holds.
One entry suffices for half its right side.

To verify (16) suppose $B=o(n^3/r)$ on a subsequence and trim
whole tips below $l$ with $l/r\to\infty$ and $l B=o(M)$. Use
the proof of §§2–3 with the indicated first and second tests.
At both stages, discarding hidden vertices of the exceptional sets
in the error estimates costs $o(1)$ by the two individual marginal
bounds. More explicitly the contribution to $\sum P_h\sqrt{e_h}$
from pairs touching these sets is $o(1)$ by Jensen. The part from
$E_{UV}<\eta$ is at most $\sqrt\eta$. The diagonals and remaining
pairs have unweighted sum $O_\eta(nr)$ and so contribute
$O_\eta(\sqrt{r/l})$ by the estimates in (7)–(8). For the second
test with hidden row $T_b u$ one uses the transported joint key
from §5. Send $\eta$ to zero after $n$. This proves (16). The
same estimates work in (12) and in the sharper second test in §5.
The final statement follows from the one-direction charge there,
which alone costs at most $\epsilon+o(1)$.

### Inverse form at the actual multiplicity

Conversely let a dense small-score list have minimum own
multiplicity $l=l_n\to\infty$ on its tips. Necessarily
$l=O(R_0)=o(n)$ by (1). There exist constants $\eta,\kappa>0$
such that at every large order the following holds for **each**
entry in the applicable row. At least one of its two threshold
graphs retains at least $\kappa n l$ edges after any deletion of
at most $\kappa n$ vertices. Indeed otherwise on a subsequence
both graphs of a fixed entry would have $o(n l)$ edges at some
threshold tending to zero after deleting $o(n)$ vertices. The
previous error argument works directly with these two graphs,
since the diagonal contribution uses only $l\to\infty$.
This contradicts (3), (6) and (8) for that entry.

In particular two different directed types in the table each
contain a graph on $\Omega(n)$ vertices of degrees between
$c l$ and $l$ for some fixed $c>0$. Each of its pairs admits
$\Omega(n/l)$ actual witnesses on at most seven vertices,
simultaneously disjoint as sets of cells within and across the
two graphs. The directed types may depend on the order.

Here are details of the packing, following
[residual profiles §7](ramsey/residual-profiles.md). Take integral
$l$, rounding down if needed. In each chosen graph take a maximal
subgraph with maximum degree $l$. It has at least $\kappa n l/2$
edges since otherwise deleting its saturated vertices contradicts
the preceding conclusion. For each of the two graphs each cell
belongs to at most $2l$ candidate witnesses counted with the
indexing pair and matching pivot. Indeed its $U$ coordinate has
at most $l$ partners, and its $V$ coordinate specifies the pivot
once the original one of the two $U$ vertices is specified.

Greedily process all pairs in both graphs, taking as many
cell-disjoint witnesses as possible up to
$\lfloor\kappa\eta n/(256l)\rfloor$ at each pair. The two graphs
together have at most $nl$ edges. Each pair falling short has
all its $\eta n$ or more candidates meeting used cells. The number
of such pairs is at most
$$
      4l\cdot 4nl\cdot\lfloor\kappa\eta n/(256l)\rfloor/(\eta n)
                 \le \kappa n l/16 .
$$
Delete those pairs, then repeatedly remove vertices of degree
below $\kappa l/8$. Each graph retains at least $\kappa n l/4$
edges, proving the assertion. This uses actual pairs supporting
linear numbers of four-cell tests. Their existence is compatible
with the subcubic hypothesis if $l=o(n)$.

[DATA] The extensions in the [same check](code/check_codex_two_representation_tests.py)
give 576 graph load tests, including 46,190 indexed witnesses on
the four oriented types. They use the full pair graphs, testing
the per-cell bound and the reconstruction from the chosen pivot.

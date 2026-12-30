# Arbitrary finite binary patterns among representations of one tip

[PROOF, provisional hand proof] The argument uses the two orderings
of the draws in [two representation tests §§2–5](two-representation-tests.md).
The first draw here can have a different allowed set from the second.
This is a conclusion about many representations in the *same* fibre,
whereas [strip products §3](strip-products.md) samples different tips.

**Later strengthening.** [Common probe patterns](common-probe-patterns.md)
raises the refined length in §7 to a constant times $\log D_\omega$.
[Exceptional pairs](exceptional-pairs.md) gives a first moment
in §8 and extends the split of §5 after further degree pruning
to every fixed $0<\alpha<1$. [Negative probes](negative-probes.md)
gives complementary columns with exact choices of arm at $W=-1$.

## 1. Statement

Use $|E|/n^2\to1/2$, $N=o(n^3)$ and $R_0=1+N/n^2$.
Take a list of distinct triangles
$$
      (a,s,t),(r,b,t),(r,s,c)
$$
with the three outer pairs missing. Its number $B$ of distinct
tips $\omega=(a,b,c)$ must be $o(n^3/R_0)$. At quadratic count
and either $K_\sigma^Y=o(1)$ this holds automatically, even after
arbitrary deletions. The positive incidence estimates below initially
require no centre assumption. At each tip use the **surviving**
fibre $\mathcal F_\omega$ of size $m_\omega$. Negligible tip sets
will always be measured by $n^{-3}\sum_\omega m_\omega$ on
the indicated set.

Fix a sign $\sigma$. At a probe $p\in A_b$ use $z=P_b p$ and
associate to each representation the three bits or signs
$$
      (I_s,J_s,U_s)=(F(p,s),H(s,z),g(p,t)).
$$
The following three indicators define slot requirements:
$$
        A=1_{I_s=J_s=1},\qquad
        B_1=1_{I_s=0,\ U_s=\sigma},\qquad
        B_2=1_{J_s=0,\ U_s=-\sigma}.
$$
The first predicts positive and the other two negative in
[centre split (3)](centre-split.md).

Take arbitrary fixed finite numbers of probe slots and row slots,
and choose strips $S_{bi}\subset A_b$ for the probes. Fix
$\kappa>0$ and initially retain only representations satisfying
$$
         n^{-1}\sum_{p\in S_{bi}} A(s,p)\ge\kappa
                         \qquad\text{for every }i.                \tag{1}
$$
In this statement $\mathcal F_\omega,m_\omega$ refer to the
list after (1). For each probe $i$ name a type $j_i=1$ or $2$.
Each entry of the finite matrix of row slots versus probe slots
may independently request $A$ or $B_{j_i}$.

**Conclusion.** With $k$ row slots and $h$ probe slots, except on
negligible tip mass, there are at least
$$
                          c_*\,m_\omega^k n^h                      \tag{2}
$$
assignments of distinct representations and distinct probes
$p_i\in S_{bi}$ realizing the entire request, with $c_*>0$ depending
only on the fixed parameters. If $K_\sigma^Y=o(1)$ we may also
require $W_\omega(p_i)=g(p_i,c)g(a,P_b p_i)=1$ in every column,
including a column not requesting $A$.

More precisely, for a positive proportion of ordered probe tuples,
**each** of the $2^h$ possible rows is realized by a positive
fraction of the fibre. In each column one may refine $A$ and
$B_{j_i}$ to two specific three-bit patterns, common to all the
assigned rows, with the patterns chosen within the fibre.
Different columns may use different refinements. In particular
the positive and negative predictors can be selected on the same
probe tuples. A negative predictor there is a surplus positive
test under the centre hypothesis.

With all strips of sizes at least $\delta n$ on the tested tips,
(1) can be removed at the cost of any prescribed small fixed
original mass and a corresponding dependence of the constants.
Indeed [strip products §2](strip-products.md) uses just the
half assumptions to show a vanishing lower tail of the left
side of (1). Choose $\kappa$ small and discard whole tips losing
more than half their fibres. On every other tip the new size
is at least half the old one. This argument also allows a
positive fraction of each fibre to be selected before applying
the result.

## 2. Two distinct row sets

Work on the list after (1). Fix $\delta'>0$. For each tip and
subsets $R,S\subseteq\mathcal F_\omega$ of sizes at least
$\delta' m_\omega$ use the averages $A_R(p),B_{j,S}(p)$ over
the respective subsets. With $\varphi(x)=x^2/(2+x)$, put
$$
                       \gamma=\tfrac12\varphi(\varphi(\kappa)).
$$
Outside negligible tip mass, for all such $R,S$ simultaneously,
for every prescribed strip and either $j$,
$$
             \mathbb E_{p\in X}1_{S_{bi}} A_R(p)B_{j,S}(p)
                                      \ \ge\ \gamma .              \tag{3}
$$
In the case $K_\sigma^Y=o(1)$ one may further restrict to $W=1$.
Importantly $\gamma$ is independent of $\delta'$.

For a contradiction select a positive mass of violating tips,
the offending subsets separately on each, and a single strip
index and type. Discard tips with $m_\omega<l$ for some
$l/R_0\to\infty$ so slowly that $lB=o(n^3)$. Sample a tip with
weight proportional to $m_\omega$, then draw $s\in R$ and
$j'\in S$ independently and uniformly at this tip. Both occurrence
marginals have density bounded by a fixed constant in original
units. The same holds for any choice of subsets at the fixed
relative size.

Given the tip and $s$ the hidden label $j'$ has atoms at most
$1/(\delta' l)$, and marginal atoms $O(1/n)$. On the first
$A$ probes of the chosen strip, the first test asks for the
$j$th bit of $j'$ to be zero. When $j=2$ transport the probe by
$P_b$. The unrestricted common-input inequality with the
sharpening of [two representation tests §5](two-representation-tests.md)
gives mass at least $\varphi(\kappa)-o(1)$ since the first test
set has density at least $\kappa$. We do not use the stronger
outside restriction, which would use two identical laws.

Now fix $b,s,j'$. The first set with the extra zero is known.
The hidden internal symbol $u=P_{j'}a$ has joint atoms with the
three labels at most $O(1/(n^3 l))$, since these four coordinates
recover the ordered pair. Its marginal atoms are $O(1/n)$.
The same is true of $T_b u$ in place of $u$. Thus (8) and the
sharpening in §5 of that note apply with the new constants,
with error $O(\sqrt{R_0/l})$ in the pre-square-root estimate.
Impose $g(p,u)=\sigma$ if $j=1$ and the opposite if $j=2$.
To impose a positive sign use the negative test on $T_b u$
against $P_b p$ as in that proof. This gives mass at least
$\varphi(\varphi(\kappa))-o(1)$. The sign $W=1$ when requested
costs only negligible errors, since $A$ on the first representation
forces it in original units. The resulting mass equals the
average of the integrals in (3) on the chosen tips. This
contradicts their selection.

## 3. Finding one set of rows for the entire array

We give the finite refinement argument. In each fibre view the
eight pattern indicators on its rows as vectors in the direct
sum of eight copies of $L^2(X)$. They are extended by zero off
$A_b$. Each row vector $v$ has norm at most one. For a fixed
$\epsilon>0$ find a subset $R$ of at least $\delta' m_\omega$
rows on which the centered covariance of $v$ has operator norm
at most $\epsilon^2$, where $\delta'>0$ depends only on
$\epsilon$. If a unit direction has larger variance, split by
the sign of the centred scalar in that direction. Its modulus
is at most two, so each side has mass at least $\epsilon^2/8$
by centering and the second moment. The expected increase of
the squared mean norm is at least $\epsilon^4/4$ by Jensen
applied to the absolute scalar. Keep a child with at least that
increase and repeat. At most $\lceil4/\epsilon^4\rceil$ splits
are needed.

On $R\times X$ each pattern indicator has cut error at most
$\epsilon$ from its column mean on $R$, using tests of modulus
at most one. Indeed apply Cauchy in the row variable to the
centered scalar against a column test. This is a finite analogue
of the covariance refinement used in [fibre descent](fibre-descent.md).

Choose $\epsilon$ below in terms of $\gamma,h$ alone. The fixed
$\delta'$ is then allowed in (3). Apply (3) with $S=R$.
For each column there is a probe set of relative size at least
$\gamma/2$ in its strip with $A_R$ and $B_{j_i,R}$ both at least
$\gamma/2$. Impose $W=1$ here if requested. Since each of these
events is the union of two three-bit patterns, we can fix a
pattern in each class and a probe set $D_i$ of relative size at
least $\gamma/8$ on which both pattern means are at least
$\gamma/4$. These sets may depend on the chosen fibre and $R$.

For any of the $2^h$ row requests let $Z(\vec p)$ be the
fraction of rows in $R$ realizing the corresponding refined
patterns. On the product of the $D_i$, in full tuple units,
$$
 \mathbb E_{\vec p}\left(\prod_i 1_{D_i}(p_i)\right)
       \left|Z(\vec p)-\prod_i z_i(p_i)\right|\le h\epsilon ,
$$
where $z_i$ are the respective pattern means on $R$. To see
this, test by the sign of the difference and telescope one slot
at a time. At each change freeze all the other probes. The
remaining test separates into a row factor and a probe factor.
Use the cut bound just proved, and then average. By a union
bound at least half the product mass is good for every request
if
$$
           2^h h\epsilon < \tfrac14(\gamma/8)^h(\gamma/4)^h.
$$
On good tuples every request has at least $(\gamma/4)^h/2$
of the rows of $R$. This proves the strengthened statement.
Repeated probes cost $O_h(1/n)$ in tuple units and repeated
rows cost $O_k(1/m_\omega)$ in fibre units. The latter is
negligible off negligible tip mass by the hypothesis on $B$.
This proves (2).

## 4. Scope of the fixed-size statement

This is a relative count inside typical fibres with a loss
threshold on their original mass. It does not insert a test
depending on a shrinking set of tips. The fixed refinements of
the three bits may depend on the fibre. In particular
the $B_j$ choice is allowed to be of type $00$. Neither joint
control of the two selector signs on a single mixed slot nor a
power rate on $m_\omega$ follows from the proof.

## 5. Relative size inside a fibre

Here is a version that keeps the error rates needed to grow
the number of probes. Fix one strip $S_b$ and retain (1) at
threshold $\kappa>0$. Write
$$
      D_\omega=m_\omega/R_0,\qquad
      \gamma=\tfrac12\varphi(\varphi(\kappa)).
$$
For each fixed $0<\alpha<1/3$, (3) with $R=S$ holds
simultaneously on every subset of relative size **at least
$D_\omega^{-\alpha}$**, off negligible tip mass, with the
following qualifications.

* First remove individual exceptional representations as
  specified below. The threshold may refer to the **original**
  $m_\omega$ and $D_\omega$ before this removal. In other words
  the required size is at least $m_\omega D_\omega^{-\alpha}$.
* Without a centre condition, one may take the whole strip.
  With $K_\sigma^Y=o(1)$ one may work on $S_b\cap\{W=1\}$.
  No other dependence of the initial strip on the tip is allowed.
* Under $B=o(n^3/R_0)$ the ratio $D_\omega$ tends to infinity
  in tip probability. More generally the same conclusion
  applies on tails $D_\omega\ge L$ as first $n$ and then $L$
  tend to infinity.

**Proof.** Remove each representation having more than
$\gamma n/10$ failures of the flip
$g(p,t)=-g(r,P_b p)$ on $A_b$. If requiring $W=1$ remove
also those with more than $\gamma n/10$ probes having $A=1$
and $W=-1$. Both removals together cost $o(n^3)$ occurrences
by the angular accounting and centre split (3) in its applicable
case. Discard tips losing more than half their fibres. In
particular no rate on either error term has to survive a later
conditioning on a small sublist.

Suppose (3) fails on a positive mass of tips on a contrary
sequence with $D_\omega\to\infty$ uniformly there, for a
single $j$. Group these tips by
$2^i\le D_\omega<2^{i+1}$. On each order choose a bin of
mass at least $c_0/(i+1)^2$ for a fixed sufficiently small
$c_0>0$, using summability. Here $i\to\infty$. At each tip
of this bin take only an offending subset, as a new list for
**both** draws. Its density $d'$ in units $n^3$ and minimum
multiplicity $l'$ satisfy
$$
       d'\ge c_0\,2^{-\alpha(i+1)}/(i+1)^2,\qquad
       l'\ge R_0\,2^{(1-\alpha)i}.
$$
In particular $R_0/((d')^2 l')=o(1)$. The arithmetic of
[two representation tests (7)–(8)](two-representation-tests.md)
works at these moving densities. For clarity, the first
conditional cap is $1/l'$ and the marginal cap $1/(d'n)$.
For the second comparison there are at most $n^3$ parameters,
joint atoms at most $1/(d'n^3 l')$ and marginal atoms at most
$1/(d'n)$. Thus the two mean square-root errors are at most
$\sqrt{12R_0/(d'l')}$ and $\sqrt{12R_0/((d')^2 l')}$.
For either comparison the conditional sharpened bound is
$w_h\ge\varphi(v_h)-O(\sqrt{e_h})$ since $e_h\in[0,1]$.
No cut or degree errors enter these estimates.

Apply the tests of §2 on the original strip, **before** requiring
$W=1$. The integrated mass of the selected $A,B_j$ probes is
at least $\varphi(\varphi(\kappa))-o(1)$ before paying at most
$\gamma/10$ for the flip of the second representation. The
restriction to $W=1$, if requested, costs at most another
$\gamma/10$ by the first representation. This leaves more
than $\gamma$ in the new list mean, whereas each selected subset
was offending. This proves the claimed simultaneous statement.

One consequence concerns **any binary completion** of the
two prescribed outcomes. At each tip fill an array $Y_s(p)$
by $+1$ on $A$ and $-1$ on $B_j$ on the tested strip, with
all other entries arbitrary there. Fill the untested columns
by $+1$ throughout. This includes the actual prediction and
also $f(p,s)$ for $j=1$ or $h(s,P_b p)$ for $j=2$ on the
strip. For each of these arrays a Hamming ball of radius
$\gamma n/2$ contains fewer than $m_\omega D_\omega^{-\alpha}$
remaining representations. Indeed two independent rows of
any larger or equal set disagree on at least $2\gamma n$ probes
in expectation, counting the two orders of (3). Within such
a ball they disagree on at most $\gamma n$.

## 6. A logarithmic number of common probes

For $\kappa$ fixed, some $\beta>0$ has the following property.
In the setting of §5, except on negligible tip mass, **every**
binary completion there has an ordered set of
$$
                  h=\lfloor\beta\log D_\omega\rfloor             \tag{4}
$$
distinct probes in the tested strip on which all $2^h$ sign strings
occur. Each string is attained by at least
$\sqrt{m_\omega R_0}/4$ surviving representations. In fact at
least a $D_\omega^{-\gamma/2}/2$ fraction of all ordered
$h$-tuples in $X^h$ work. This statement concerns the chosen
binary completion, without the refinements of §3. The probes
may depend on the completion. In the case $K_\sigma^Y=o(1)$
they can all be required to have $W=1$, so for the actual
prediction the negative bits are simultaneous failures against
the same positive target.

Here are finite details. Use $\alpha=1/4$, abbreviate
$D=D_\omega$, and work on the retained rows at a good tip,
of number $m'\ge m_\omega/2$. Sample
$r=\lfloor(\log_2 D)/2\rfloor$ independent uniform probes in
$X$. After any prefix let $\pi_i$ be the fractions of these
rows in the different answer classes. Put $Z=\sum_i\pi_i^2$.
Any class of fraction at least $2D^{-1/4}$ qualifies in §5.
For such a class the expected sum of squares of the two new
fractions is at most $(1-2\gamma)\pi_i^2$ by the disagreement
bound. All other classes have total square at most $2D^{-1/4}$.
It follows by induction that
$$
      \mathbb E Z_{\rm final}
               \le (1-2\gamma)^r+2D^{-1/4}\le 4D^{-\gamma}
$$
for all large $D$. We use $\gamma<1/4$, immediate for
$0<\kappa\le1$. With probability at least $1/2$ this square sum
is at most $8D^{-\gamma}$. Strings of mass below $2^{-r-1}$
have total mass at most half. Hence by Cauchy the remaining
family has size at least $D^\gamma/32$.

A family of binary strings of length $r$ that does not realize
every pattern on any $h$ coordinates has size at most
$\sum_{i<h}\binom ri$. For completeness, project away the last
coordinate. The union of the two projected families still
cannot realize every pattern on $h$ coordinates, and their
intersection cannot do so on $h-1$. Their sizes sum to the
original size, so induction gives the estimate, with the
empty family forced at $h=0$. Choose $0<\beta<1/4$ so small
that $\beta\log(e/\beta)<\gamma/2$. For large $D$ and (4),
$$
      \sum_{i\le h}\binom ri\le(er/h)^h\le D^{\gamma/2}
                                               <D^\gamma/32 .
$$
Thus the remaining family realizes all strings on some $h$
sampled indices. These must be distinct physical probes inside
the strip since repeated or constant columns cannot be used.
Each pattern there has at least $2^{-r-1}m'\ge\sqrt{m_\omega R_0}/4$
representatives. The union bound over the $\binom rh$ choices
of indices gives the asserted fraction of successful uniform
$h$-tuples. No growth rate for the multiplicity itself is needed.

## 7. Growing the refined patterns

The requests with the original three-bit refinements in §3 also
admit a growing number of columns. Use one strip throughout, with
the qualifications in §5. We allow either $j_i$ at each column.
There is some $b_\kappa>0$ such that one may take
$$
          h=\lfloor b_\kappa\log\log D_\omega\rfloor
$$
for $D_\omega\to\infty$ in the sense of §5. On each good fibre
at least $\tfrac12(\gamma/8)^h$ of all probe tuples admit fixed
three-bit refinements for which each of the $2^h$ rows occurs on
at least $D_\omega^{-1/4}(\gamma/4)^h m_\omega/2$
representations. In this count one may allow repeated probes.
Deleting repetitions only changes the factor $1/2$ to $1/3$
for all large $D_\omega$ since $D_\omega\le n$.

Indeed in §3 take $\epsilon=(\log D_\omega)^{-1/6}$. The
reciprocal of the retained fraction in the covariance step has
logarithm at most
$$
      \lceil4/\epsilon^4\rceil\log(8/\epsilon^2)
                                  =o(\log D_\omega).
$$
Even starting at half the fibre we thus retain at least
$m_\omega D_\omega^{-1/4}$ rows. Use (3) there with identical
row sets by §5 at $\alpha=1/4$. There are only the two tests
on the same strip, independent of the growing number of columns.
The condition $4h\epsilon(64/\gamma^2)^h<1$ of §3 holds for
all large $D_\omega$ if $b_\kappa\log(64/\gamma^2)<1/6$.
This proves the assertion. The column refinements and sets
can be selected once for each of the two kinds of requirement.

## 8. A bound on the total mass in large Hamming balls

The simultaneous control has another form with no lower cutoff on
$m_\omega$. Make the individual deletions of §5 and use **all**
the remaining rows of the fibres, even if a large fraction of a
particular fibre was removed. Use $m'_\omega$ for the current
size. There is no need to assume $B=o(n^3/R_0)$ here. As before
we require (1) on one common strip at $b$. Choose in each fibre
any binary completion $Y$ of §5, including the convention of
constant columns off the tested strip. Let
$$
   Z_s=\#\{j'\text{ remaining in this fibre}:
                   \operatorname{dist}_{\rm Ham}(Y_s,Y_{j'})
                                    \le r n\},\qquad r=\gamma/8.
$$
Uniformly over the choices and every $L\ge R_0$,
$$
  n^{-3}\#\{(\omega,s): Z_s\ge L\}
                           \le C_\kappa\sqrt{R_0/L}.               \tag{5}
$$
This is a finite bound on the pruned list. In particular for every
$0<q<1/2$,
$$
            n^{-3}\sum_{\omega,s}(Z_s/R_0)^q=O_{\kappa,q}(1).      \tag{6}
$$
In the version with no $W$ requirement and with the requested
selector value negative, neither individual deletion is needed.

**Proof.** In each fibre greedily take disjoint radius-$rn$ balls
with at least $L$ rows, centered at rows, until maximal. Enlarge
them to twice the radius. Each original centre with $Z_s\ge L$
is now covered since its ball intersected a selected ball.
Make the enlarged sets disjoint by keeping each original ball
intact and assigning any new points to one containing enlarged
set. Every resulting class has size at least $L$ and diameter at
most $4rn$.

Let $d n^3$ be the total number of class members. If $d>0$ sample
a uniform member and then another independently and uniformly
within its class. Both marginals are uniform on the union of the
classes. Again $(b,s,j',u)$ determines the ordered pair, and the
class is recovered from the first member. Thus §5 works with $d,L$
in place of $d',l'$ even though there may be many classes per tip.

More explicitly the first comparison gives at least
$\varphi(\kappa)-\sqrt{12R_0/(dL)}$ on its mask. The second gives
at least
$$
         \varphi(\varphi(\kappa))-2\sqrt{12R_0/(d^2 L)}
                                        -\gamma/5
$$
on the requested ordered outcomes, by the Lipschitz bound one
for $\varphi$, $d\le1$, and the two individual deletion thresholds.
The conditional miss estimate used here follows directly from
the factorization in two representation tests §5. For a positive
deficit its value is at most $e_h/2\le\sqrt{e_h}$, since the
defect is at most one. Ordered successes disagree in the completed
array. Their mass is therefore at most $4r=\gamma/2$.
This implies (5), for example with $C_\kappa=8/\gamma$.
A dyadic sum proves (6).

**Observation cost.** With natural logarithms take in each
nonempty fibre
$$
        k_\omega=\left\lceil r^{-1}
                  \log^+(m'_\omega/R_0)\right\rceil
$$
independent uniform probes. At a row $s$ let $J_s$ count the rows
giving exactly the same answers as $s$ at all sampled probes.
Then
$$
       n^{-3}\sum_{\omega,s}\mathbb E\log J_s
          \le n^{-3}\sum_\omega m'_\omega\log R_0+O_\kappa(1).     \tag{7}
$$
Indeed at each row the expected number of collisions outside
its ball is at most $m'_\omega e^{-r k_\omega}\le R_0$.
Jensen gives the additional term $\log(1+Z_s/R_0)$, bounded in
the required average by (6). In a positive-mass list the left
side divided by its density is the conditional entropy of the
uniform retained representation given the tip, probes and answers,
averaged also over the sampled probes. At quadratic count it is
bounded. The bound is on entropy, not on the worst-case answer
class or the probability of unique recovery.

## 9. Local tensor ranks after pruning

Fix a tolerated original loss $\eta>0$. Work under (1), with
one binary completion as in §8 in each fibre. The completion
may be chosen separately on each tip. Off tips of mass at most
$\eta+o(1)$ one can retain at least half the original rows
so that, writing $m=m_\omega$, $D=m/R_0$, the following hold
as $D\to\infty$.

1. For a fixed $q\ge1$ a subspace fitting the $q$-fold products
   of these rows to sufficiently small constant mean squared error
   has dimension at least $c_{\eta,\kappa,q}(\log D)^q$. The
   subspace can depend on the entire tip and all its rows.
2. For $q\ge r^{-1}\log D$, $r=\gamma/8$, even mean squared error
   $1/2$ requires dimension at least $c_{\eta,\kappa}D$.
   In fact there are $\Omega_{\eta,\kappa}(D)$ rows whose
   $q$-fold products have ordinary Gram eigenvalues in
   $[1-o(1),1+o(1)]$ if $q\ge 2r^{-1}\log D$.

For the proof remove rows with $Z_s>L R_0$ for a large fixed
$L$ using (5), and then tips losing over half of their members
in all deletions together. Take $L$ so the loss assertion holds.
There are at most $L R_0$ remaining rows within distance $rn/2$
of either a given vector or its negative, **for each** of the
two balls. Indeed if the ball meets the remaining family then
it lies within distance $rn$ of one such member. Greedy choice
therefore extracts $\Omega(D)$ representatives separated by
$rn/2$ in Hamming distance even after an individual sign change
of either vector. This still works inside any half of the
remaining rows. In particular at small mean squared error we
can extract such a family among the rows with squared errors
at most twice the mean. Their probability $L^2$ distances are
at least $\sqrt{2r}$. Apply [entropy powers §1](ramsey/entropy-powers.md)
to this separated family. For clarity that dimension estimate
samples $O_r(\log D)$ independent coordinates to distinguish all
the representatives. The $q$-subset products of successive
centered prediction errors satisfy Bessel by induction on the
largest index. A fixed positive fraction of prediction mistakes
on a positive fraction of the strings gives a positive normalized
pairing with the true products. Hence an approximation of small
enough error has dimension at least a constant times the number
of $q$-subsets. These hypotheses hold here on the full probe
space with the specified constant padding.

For the second assertion, outside the two balls the absolute
inner product of two original rows is at most $1-r$. Hence the
squared Hilbert-Schmidt norm of the probability covariance of
the $q$-fold products on the remaining rows is at most
$$
                     4L/D+(1-r)^{2q}.
$$
It is the mean squared Gram entry. Cauchy on the eigenvalues
gives the claimed dimension since a fitting subspace must
capture at least $1/2$ of the unit trace. On the individually
separated family retain a constant times $D$ rows. At the
larger degree every off-diagonal entry has modulus at most
$D^{-2}$, so the operator norm of the off-diagonal matrix is
$O(1/D)$. This proves the final assertion. The upper-rank
conclusion of [strip products](strip-products.md) is on a
different matrix, at fixed degree and for a positive amount
of energy. There is no contradiction between the two estimates.

## 10. Finite accounting

[DATA] [Test script](code/check_codex_tip_patterns.py). It checks
ordered pairs and the two types on partial Latin fibres, the
packing and collision identities on binary arrays and the
finite shattering step by exhaustive families on up to four
coordinates. These tests are separate from the asymptotic
growth assertions.

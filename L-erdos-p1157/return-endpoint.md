# A deterministic return criterion on one input

[PROOF, provisional hand proof] The following replaces the
common orbit assumption in [one endpoint witnesses](one-endpoint-witness.md).
It also suffices to test a positive fraction of the $U$ names.

## 1. The test

Keep its full abelian base $r=j-s$, prescribed fillings and
two uniform images with eight independent boxes, shuffling
only $V$. Fix $\tau,\kappa>0$. On a set $J$ of at least
$\tau m$ names $j$ choose a partition of the ordered pairs
$U_j^2$ into classes of maximum size $o(h^2)$ uniformly.
The partitions are deterministic before exposure. For $r$
uniform and $a,b$ independent uniform physical pivot tags set
$$
   T=(H^0_{r,j,b})^{-1}H^0_{r,j,a},\qquad
   w_j(u,u')=\Pr_{r,a,b}
       [(Tu,Tu')\ \text{in the same class as }(u,u')] .
$$
Here $H^0$ uses the prescribed filling. Require
$$
        \mathbb E_{u,u'\in U_j}1_{\{w_j(u,u')\ge\kappa\}}
                                 \ge 1/2+\kappa                  \tag{1}
$$
for each $j\in J$. Then the same strict half bound and cubic
exact-seven conclusion hold at the prescribed pivot with constants
depending only on $\tau,\kappa$. No lower bound is required on
the return probability of each individual pair. In particular
we do not condition the random permutations on a return.
All restrictions are on the two unshuffled inputs.

## 2. Compress rather than require invariance

By [half endpoint witnesses §§2–4](half-endpoint-witness.md)
it suffices to consider vanishing total two-colour counts at
this pivot. Use the sign $f$ on $UV$ and the repeated-$U$
field $F(u,u',v,v')$ of [endpoint rigidity §3](endpoint-rigidity.md).
The near-invariance (4) there holds over all $r$ without any
orbit hypothesis. It asserts a vanishing mean squared difference
between $F$ and $F$ composed with the four-coordinate relative
permutation. Write $L=I-\mathbb E_{v,v'}$ in each state, removing
only the joint constant on the two $V$ slots. This projection
commutes with every such permutation, so the same difference
bound holds for $LF$.

Restrict to $j\in J$ and distinct $s,t$ as the $V$ names, paying
only a fixed normalization factor and a vanishing loss. In a
class $C$ of ordered $U$ pairs, replace each Gram $G_r$ there
by its principal compression $1_C G_r 1_C$. It is a positive
contraction on the class even though a summand need not preserve
$C$. The estimate of the expectation on any centered type
survives compression, since $C$ acts only in the two $U$
coordinates. In particular
$$
  \mathbb E\|\mathbb E_r 1_C G_r 1_C\|^4
              \le 6/m + 4\sqrt{|C|}/h
$$
on the range of $L$, by the same four independent Grams as in
[endpoint rigidity §4](endpoint-rigidity.md). Weight by
$|C|/h^2$, average and apply Markov as there.

Summing the compressed quadratic forms on $LF$ thus gives $o(1)$.
Explicitly this is the mean product of $LF$ before and after the
relative move with the indicator of return. By near-invariance
and Cauchy one may replace the second value by the first
at cost $o(1)$, **retaining the indicator**. Integrating out
the move now yields
$$
             \mathbb E w_j(u,u') |LF(u,u',v,v')|^2=o(1).         \tag{2}
$$
The expectation includes $j$ uniform in $J$ and all $s,t$,
restoring the diagonal at cost $O(1/m)$. The estimate without
the indicator also gives
$$
       \mathbb E \left|
           e_j(Tu,Tu')-e_j(u,u')\right|=o(1),\qquad
       e_j(u,u')=\mathbb E_{s,t,v,v'}|LF|^2.                    \tag{3}
$$
Indeed conditional on $j,r,a,b,u,u',s,t$, the two maps on $V$
are bijections of their respective fibres. Compare squared
values by Cauchy and average. All these estimates are uniform
on the same good events for colourings after exposure.

## 3. From more than half the pairs to every typical pair

For $v$ in $V_s$ let
$K_s(u,u')=\mathbb E_{v\in V_s} f(u,v)f(u',v)$ at fixed $j$.
The two $V$ variables are independent, so
$$
            e_j(u,u')=1-\left(\mathbb E_s K_s(u,u')^2\right)^2 .
$$
For all but $o(1)$ of $j$ in $J$, (2) and (1) give a reference
row $u_0$ and a set $D\subset U_j$ of size at least
$(1/2+\kappa/2)h$ with $e_j(u_0,u)=o(1)$ uniformly on $D$.
Indeed discard the vanishing fraction of pairs with
$w_j\ge\kappa$ but $e_j$ above a suitably slowly vanishing
threshold, then take a row of at least the mean retained degree.

On all of $D^2$ we have $e_j=o(1)$. For clarity the averaged
distance
$$
      \mathbb E_s (1-|K_s(u,u')|)/2
$$
is the mean Hamming distance modulo a constant sign in each
fibre. It obeys the triangle inequality and is between
$e_j/8$ and $e_j/2$, by $1-z\le1-z^2\le2(1-z)$ for $0\le z\le1$.
For any pair, at fixed $r,a$ the random $b$ makes each of $Tu,Tu'$
uniform by Latin uniqueness. The probability of landing in
$D^2$ is at least $\kappa$, without independence. Hence (3)
implies $\mathbb E_{j\in J,u,u'}e_j(u,u')=o(1)$. More explicitly,
multiply $e_j(u,u')$ by the landing indicator and use (3) to
replace it by the uniformly small landed value. This proves
rank-one sign approximation on average for $j\in J$ by the row
selection of endpoint rigidity §4.

## 4. Moving from good names to all names

For a board $U_j\times V_t$ let $d_{jt}$ be its least relative
distance to products of two signs. In the anti-product equation
[endpoint rigidity (3)](endpoint-rigidity.md) fix the base data
$r,j,t$ and physical pivot tag $a$. The crossed board is
$U_l\times V_s$ with $l=Q_r^{-1}(t),s=Q_r(j)$. It is read after
separate bijections of the two axes and their exchange. The
additional two matched signs are a function of $u$ alone and a
function of $v'$ alone. Thus $d_{jt}\le d_{ls}$ plus the
conditional failure fraction. Restrict to $l\in J$, at cost
at most $1/\tau$ in mean error. For the abelian base $l=r+t$
and $s=j-r$, so $(j,t)$ still has uniform product law and
$(l,s)$ has uniform product law on $J$ times the output names.
The same reasoning uses just the Latin property. It follows
that $\mathbb E d_{jt}=o(1)$ everywhere in mean. Now apply the
one-pivot gluing of [one endpoint witnesses §§2–5](one-endpoint-witness.md).

## 5. A version for prescribed errors inside the fillings

For example on the tested $j$ suppose at least $\tau m$ boxes
have an ideal group table in common $U_j$ coordinates as in
one endpoint witnesses §1, with at most $\alpha h^2$ discrepancies
in each box, $\alpha<1/8$ fixed. The prescribed fillings themselves
are full Latin. Other boxes are arbitrary. Take the partition by
the group difference. At each of the tested boxes, for uniform
$u,u',a,b$, the two images under $T$ agree with their ideal
values except with probability at most $4\alpha$. Indeed the
first two lookups each fail with probability at most $\alpha$.
In the reverse lookups use the ideal intermediate outputs, uniform
and independent of $b$, and pay another $2\alpha$. Thus if $w^*$
denotes return probability conditional on the tested boxes,
$\mathbb E w^*\ge1-4\alpha$. For any sufficiently small fixed
$\kappa>0$, $w\ge\tau w^*$ implies
$$
 \Pr(w\ge\kappa)\ge 1-4\alpha-\kappa/\tau > 1/2+\kappa .
$$
This error allowance is imposed **before** drawing the output
permutations. The resulting density and count constants need
not dominate the prescribed error fraction. The conclusion
concerns the actual perturbed table.

More generally a positive fraction of all base boxes with these
agreements suffices, provided the ideal $U$ coordinate system
and group are shared at each tested name. Select names with
a fixed positive fraction of such boxes by averaging. This
criterion still imposes structure. Its negation is not a
discrepancy estimate for arbitrary fillings.

## 6. Stronger version using the output permutations

**This supersedes (1) and the $1/8$ restriction.** The following
averaged test alone suffices under the same sampling law. Put a
partition of maximum class size $o(h^2)$ on each $U_j^2$ before
exposure and define $w_j$ as in §1. It is enough that
$$
                      \mathbb E_{j,u,u'} w_j(u,u')\ge\omega>0.  \tag{4}
$$
In particular the return probability can concentrate on a
small fixed fraction of pairs or names. The constants in the
one-pivot theorem can depend on $\omega$ alone.

Use (2) with $J$ all names. Since $1-\mathbb E_t K_t^2\le e_j$,
$$
 \mathbb E_{j,t,u,u'} w_j(u,u')
       \left[1-\left(\mathbb E_{v'\in V_t} f(u,v')f(u',v')\right)^2
       \right]=o(1).                                             \tag{5}
$$
Transport the two rows by the **same actual** pivot $p=(r,a)$.
Let $s=Q_r(j)$ and $l=Q_r^{-1}(t)$. Conditional on $j,t,r,a$
write $H=H_{r,j,a}$. By the anti-product equation,
the expression in brackets in (5) may be replaced by
$$
          1-\left(\mathbb E_{y\in U_l}
                        f(y,Hu)f(y,Hu')\right)^2                 \tag{6}
$$
with mean absolute error $o(1)$ over $j,t,r,a,u,u'$. Indeed
apply that equation at $(u,v')$ and $(u',v')$. The common
matched sign at $v'$ cancels. The remaining two matched signs
depend on $u,u',p$ but not on $v'$, so they disappear on
squaring. At fixed $p$ its inverse matching sends $V_t$
bijectively to $U_l$. Average the two failure probabilities
using the unrestricted product marginals before multiplying
by the bounded $w_j$.

In (6) change variables from $u,u'$ to $z,z'=Hu,Hu'$ in $V_s$.
The names $s,l,r$ are independent uniform, and the new bracket
depends just on $s,l,z,z'$ once the colouring is fixed. It is
therefore tested against the matrix
$$
  W_s(z,z')=\mathbb E_{r,a}
             w_{Q_r^{-1}(s)}(H^{-1}z,H^{-1}z') .                 \tag{7}
$$
Here $H$ uses $j=Q_r^{-1}(s)$. Crucially the entire array of
$w_j$ is fixed before sampling. The average over $a$ for a fixed
$r,s$ in (7) is the simultaneous random relabelling of both
coordinates of **one deterministic matrix** in $[0,1]$.
Off the diagonal its expectation is the off-diagonal mean of
$w_j$ by the two-image hypothesis. The averaging over $r$ at
fixed $s$ uses pairwise independent boxes, and $Q_r^{-1}(s)$
ranges over all names. Thus with $\bar w=\mathbb E_{j,u,u'}w_j$,
$$
           \mathbb E_{\rm host}\mathbb E_{s,z,z'}
                  |W_s(z,z')-\bar w|^2\le 1/m+3/h.               \tag{8}
$$
For instance the diagonal costs at most $1/h$, and omitting
it changes any matrix mean by at most $1/h$. On a further
good event the average absolute error tends to zero. This
estimate is on the matrix itself, so no independence from
the bracket is needed.

Consequently (5)–(8) and (4) force the mean of (6) on independent
uniform $s,l,z,z'$ (the last two inside $V_s$) to tend to zero.
Thus the mean within-board box fourth power tends to one.
Selecting a best column as in endpoint rigidity §4 gives the
rank-one sign approximation on all boards in mean. This gives
the stated strengthening by [one endpoint witnesses §§2–5](one-endpoint-witness.md).
The deterministic majority argument of §§3–4 is unnecessary for
this version.

## 7. Positive agreement suffices

Suppose for each name $j$ there is a group of order $h$ with a
fixed identification of $U_j$. For each box allow arbitrary
identifications of $P_r$ and the **old** $V_s$ with this group.
Let $\alpha_{rj}$ be the fraction of all entries of the prescribed
Latin filling agreeing with the resulting group operation
$v=pu$. It suffices that
$$
                      \mathbb E_{r,j}\alpha_{rj}\ge\alpha>0.     \tag{9}
$$
Take the difference partition on $U_j^2$. At fixed $r,j$ put
$D_a=\{u:H^0_{r,j,a}u=H^{\rm ideal}_{r,j,a}u\}$ and
$E_a=H^{\rm ideal}_{r,j,a}D_a$ in the old output fibre. For
independent uniform tags $a,b$, the fraction of rows whose
ideal output at $a$ belongs to $E_a\cap E_b$ is
$|E_a\cap E_b|/h$. On all such rows the actual relative
permutation agrees with the ideal one, including the inverse
lookup. On two independent such rows the difference is
preserved. Thus the mean return in the box is at least
$$
   \mathbb E_{a,b} (|E_a\cap E_b|/h)^2
     \ \ge\ \left(\mathbb E_z \Pr_a(z\in E_a)^2\right)^2
     \ \ge\ \alpha_{rj}^4 .
$$
Average by Jensen for (4) with $\omega=\alpha^4$. On untreated
boxes the chosen identifications may be arbitrary. The argument
also works with any ideal matching family whose relative
actions preserve the specified small classes.

This positive-agreement test gives a strict half gap in the
actual random lift. It does not say that dense agreement forces
a witness in a general subtable of the *ideal* group table.

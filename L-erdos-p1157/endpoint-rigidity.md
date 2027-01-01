# Two-colour rigidity from repeated endpoint names

[PROOF, provisional hand proof] We work directly at the two
nonrandomized pivots. A repeated base name is useful here even
though it has vanishing mass in the square law. We can prescribe
it after obtaining an almost everywhere sign identity.

## 1. Setting and two hypotheses

Use a full Latin base of order $m$ on $P,U,V$. At every cell
use a prescribed full Latin filling of order $h$, $n=mh$. Relabel
only $V$ within each box by a permutation with uniform ordered
pairs of distinct images, independently on every list of at most
eight distinct boxes. Both orders grow at arbitrary relative rates.
Write
$$
     H_{r,j,a}:U_j\longrightarrow V_{s(r,j)}
$$
for the matching at physical pivot $(r,a)$ in the box over base
pivot $r$ and base $U$ name $j$. Thus $H_{r,j,a}=\pi_{r,j}
H^0_{r,j,a}$ with $H^0$ prescribed.

Assume the following for this pivot.

* The base operator averaging the opposite cross given one cross
  is positive semidefinite on base boards. Equivalently, for
  every real base function the expected product at the two crosses
  of a uniform base description is nonnegative. This holds for
  abelian addition tables in all orientations, since after signs
  and relabelling one can take $r=j+s$. The two crossed base
  positions then have independent uniform rows conditional on
  their common column-minus-row difference.
* Except for $o(m)$ names $j$, the ordered pairs in $U_j^2$ have
  a partition into classes of maximum size $o(h^2)$, uniformly,
  each preserved by the simultaneous action of
  $$
           H_{r,j,b}^{-1}H_{r,j,a}
              =(H^0_{r,j,b})^{-1}H^0_{r,j,a}                    \tag{1}
  $$
  for all $a,b$ and every $r$ in a prescribed set $D_j$ of
  size at least $\tau m$, for some fixed $\tau>0$. No assumptions
  on the other $r$ are needed. In particular use the difference
  of the two arguments for addition fillings in common coordinates
  at this endpoint.

For a two-colouring write $f(u,v)$ for the sign of the physical
entry at that pair. Let $\mu_P$ be the probability of four equal
signs in the experiment at $P$ with one uniform physical pivot
and two independent uniform matching arms. Repetitions are included.

**Claim.** With high probability, uniformly for the colourings,
$\mu_P=o(1)$ implies that $f$ is within $o(1)$ in normalized
Hamming distance of signs
$$
                      b_{j,s}(u)d_{j,s}(v)                      \tag{2}
$$
on the individual physical $U_j\times V_s$ boards. The assertion
has the sequence meaning, on deterministic good events whose
probability tends to one. In particular colourings can be chosen
after exposure. No compatibility between different boards is
claimed in this lemma.

## 2. Positive pair terms

For each physical pivot $p$ let $H_p$ be its full matching. On
boards put $T_p(u,v)=(H_p^{-1}v,H_p u)$. This is an involution.
For arbitrary fields of norm at most one on each base board the
average opposite-position product agrees up to $o(1)$ with the
base calculation on the board means, with high probability. Here
the estimate is for the uncoloured host and the two fields may
differ.

To see this, project the input onto the four types, constant
or centered separately on each endpoint. Each move transports
the type with a swap. If the $V$ input is active use the forward
direction. If only $U$ is active use the adjoint, reversing the
step. At a fixed source state let $P_r$ be the average transport
over $a$, and $G_r=P_r^*P_r$ on the type. The shuffle on the
target cancels in $G_r$. The one active $V$ input uses an
independent permutation for each $r$ on any three indices.
In the two-letter expansion of $G_r$, terms $a=b$ cost $1/h$.
For $a\ne b$ the relative action on the active $V$ input is a
random conjugate of a derangement, whose expected matrix on
centered vectors is $-I/(h-1)$ by the two-image hypothesis.
All other factors are deterministic contractions. Thus
$\mathbb E G_r\preceq (2/h)I$, including when the two boxes
coincide. With dimension at most $h^2$, the three-factor argument
of [image requirements (1)](image-budgets.md) bounds
$\mathbb E\|\mathbb E_r G_r\|^3$ by $3/m+\sqrt{8/h}$.
Average over source states and use Cauchy on the two fields,
as each base transport at a fixed $r$ is bijective. This proves
the asserted uniform comparison by Markov. The constant type
gives exactly the product of board means in the base calculation.

In the identity for eight times the monochromatic probability,
the empty product gives one and the six pair terms split as
follows. The matched pair gives a mean square by conditioning
on $p$. Each adjacent pair gives a mean square by conditioning
on its common endpoint, because the two other endpoints are
independent uniform there. The opposite crossed pair is at
least $-o(1)$ by the preceding estimate and positivity on the
base. Therefore if $\mu_P=o(1)$ the product of the four signs is
$-1$ with probability $1-o(1)$. In the uniform law of $p,u,v$,
$$
        f(T_p(u,v))=-f(u,v) f(u,H_p u) f(H_p^{-1}v,v)             \tag{3}
$$
up to a fraction $o(1)$ of failures.

## 3. Repeating the unshuffled name

Draw $j,s,t$ independently uniform base names and
$u,u'\in U_j$, $v\in V_s,v'\in V_t$ independently uniform
in their fibres. Set
$$
        F(u,u',v,v')= f(u,v)f(u',v)f(u,v')f(u',v').
$$
For each of the four corners separately its endpoints have
uniform product distribution on the physical sets. Use (3)
at a common uniform $p$ and multiply. All extra unary signs
cancel, so the four-coordinate transport preserves $F$ up to
$o(1)$ in mean squared error, evaluating the transported corners
in their new base state. This remains true with $r$ restricted
to $D_j$ in full denominators. For $r$ fixed, two independent
$a,b$ then show that the relative transport back to the original
state preserves $F$ up to $o(1)$ in mean squared error. Indeed
the comparison of the two forward images in the target state is
bounded by twice the sum of their squared errors there, using
bijectivity at each fixed $a$ or $b$.

More explicitly use pushforwards $L_a$ on the four slots at this
state and base pivot, $P_r=\mathbb E_a L_a$ and $G_r=P_r^*P_r$.
For the normalized inner product in the original state,
$$
 \mathbb E_{j,s,t}\mathbb E_{r\in D_j}
         \langle F,(I-G_r)F\rangle=o(1) .                        \tag{4}
$$
Discard exceptional $j$ and $s=t$, at vanishing cost. The
average in (4) uses the uniform measure on each retained list,
justified by its lower density. The identity behind (4) is
$\mathbb E_{a,b}\|L_a F-L_b F\|_2^2=2\langle F,(I-G_r)F\rangle$.

## 4. A Gram estimate on each class of pairs

At a fixed retained state restrict $u,u'$ to a class $C$ in
the partition of §1, and use uniform probability there. In the
Gram of §3 each term acts on that class by (1), a deterministic
bijection. It acts separately on $v,v'$ by random conjugates.
These involve two distinct boxes because $s\ne t$. For $r$
varying, four of these Grams are independent by the hypothesis
on eight boxes. The two repeated target shuffles cancel, even
in terms where the repeated box agrees with one of the source
boxes. All this holds after restriction since each relative
move preserves the class. In particular each restricted Gram
is still a positive contraction.

Project $v,v'$ separately onto constants or their orthogonal
complements. On a type with at least one centered coordinate,
the same conjugation estimate gives
$\mathbb E G_r\preceq (2/h)I$ on dimension at most $|C|h^2$.
Thus for $D=D_j$,
$$
       \mathbb E\left\|\mathbb E_{r\in D}G_r\right\|^4
              \le \frac6{|D|}+4\frac{\sqrt{|C|}}h=o(1).          \tag{5}
$$
Indeed when the four indices are distinct, the expected
squared Hilbert–Schmidt norm of the product is at most
$|C|h^2(2/h)^4$. Use the operator norm bound one otherwise.
Average the resulting norm bounds over states and classes with
weights $|C|/h^2$, then apply Markov. There is no union bound
over classes. The projected fields have norm at most one on
each class, also when the colouring depends on the permutations.

Combining (4) and (5) kills all types except the two constants
in $v,v'$. Indeed the corresponding projections commute with
the Grams, and every contribution to (4) is nonnegative. Thus
$$
        \mathbb E_{j,s,t,u,u'}
              |\mathbb E_{v,v'} F(u,u',v,v')|^2=1-o(1).         \tag{6}
$$
The expectation inside is the product of
$K_{j,s}(u,u')=\mathbb E_{v\in V_s} f(u,v)f(u',v)$ and the
analogous $K_{j,t}$. As both factors are bounded by one,
$\mathbb E_{j,s,u,u'} K_{j,s}^2=1-o(1)$. On each board choose
the row $u'$ of largest mean absolute row correlation, use it
as $d_{j,s}$, and choose $b_{j,s}(u)$ to be the sign of that
correlation. The average error is at most
$(1-\mathbb E K_{j,s}^2)/2$. This proves (2).

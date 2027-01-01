# Where seven-slot proofs put their three outside pairs

[PROOF, provisional hand proof] Use [seven flattenings](seven-flattenings.md)
with the same probability normalization. A tip is the extra letter
of an actual owner of a target pair. In particular two tips are read
from two physical arms, with their actual common pivot. We compare
the distribution on their pair even for tests of unbounded matrix
rank. The step which asks for the **third** owner has a separate
error accounting for both crosses.

## 1. Two actual arms

For a target $(s,y,z)$ prescribe $(s,p,z),(s,y,u)$ and read the
pair $(p,u)$. For general nonnegative input densities $a,b$ as in
seven flattenings §1 form
$$
     D(W;a,b)(p,u)=\mathbb E_{s,y,z} W(s,y,z)a(s,p,z)b(s,y,u).
                                                                    \tag{1}
$$
In a partial Latin table both arms use $\mu=n1_T$. Thus for any test
$|R(p,u)|\le1$,
$$
     \mathbb E R D =\mathbb E_{s,y,z}W(s,y,z)G(s,z)F(s,y)R(p,u).
                                                                    \tag{2}
$$
The letters in $R$ are the unique answers, with a zero contribution
when either is unavailable. The map in (1) contracts $L^1$ and $L^2$
in $W$ by the two marginal bounds. In particular $0\le D\le1$
is **not** needed. In a single partial Latin table,
$n^{-2}D(p,u)$ is the mass of the pair from seven-slot proofs
with both arms present, in units of $n^5$ proofs.

There is an absolute constant $C$ such that
$$
 \|D(W;a,b)-D(W';a',b')\|_1
   \le \|W-W'\|_1+C K^{3/4}
            \big(d_3(a-a')^{1/8}+d_3(b-b')^{1/8}\big).              \tag{3}
$$
Here $K$ only bounds the seven slots of $W$. In the term for $b$,
fix $R$ bounded by one and write
$$
    L(s,y,z)=\mathbb E_{p,u} R(p,u)a(s,p,z)(b-b')(s,y,u).
$$
Its absolute bound is two. On the $Y$ versus $(s,z)$ view its
operator norm is $O(d_3(b-b')^{1/4})$. Indeed testing a unit vector
$v(y)$ yields the matrix
$J(s,u)=\mathbb E_y v(y)(b-b')(s,y,u)$ with this operator norm by
the unit trilinear truncation in seven flattenings §3. Hence
$JR^*$ has Hilbert-Schmidt norm at most this bound. Applying the
contraction $a(s,\cdot,\cdot)$ to each row separately preserves
that upper bound. Interpolation with $\|L\|_2\le2$ gives the eighth
root for $S_4$. Use seven flattenings (3), rotate the two tips,
then change $W$. This proves (3). The proof uses the independence
of $R$ from $s$. It does not permit a different joint test chosen
at every pivot.

In particular for **bounded** $K$ the three pair densities are
approximated in mean absolute error by (1) on one bounded product
partition to any fixed precision. Use seven flattenings (5) and
§7 on all slots. The test read after projection can still be an
arbitrary mask on physical pairs. This distinguishes (3) from
cut approximation of the final distributions.

## 2. Paying for the third owner

In a single table use $W=G_7/n^2$ including all repetitions. Put
$$
  e_s(y,z)=G(s,z)F(s,y)1_{\{H(y,z)=H(p,u)\}},\qquad
  \gamma_X=\mathbb E e_s(y,z)=\pi_X+\nu_X ,
$$
the actual plus and minus record fractions of
[negative capacity (1)](negative-capacity.md). Write $D^+$ for
(1) with the additional indicator $H(y,z)$ in the integrand.
Then, in unhalved absolute mean,
$$
 \|D^+-(1-H)D\|_1
      \le\mathbb E W e_s(y,z)\le\sqrt{K\gamma_X}.                   \tag{4}
$$
The first inequality is equality, since at each fixed $p,u$ the
differences all have the same weak sign. The last bound follows
from [five and seven (2)](five-seven.md), which also holds with
repetitions by its first Cauchy proof. Apply (3) to $D$ while
keeping the literal mask $1-H$ on the resulting pair. At half
density with $N=o(n^3)$ all three $\gamma$ tend to zero by the
cited plus-minus identity and the cut conclusion of
[half cap](half-cap.md). For growing $K$ the product in (4)
must be checked separately.

The actual hit mass at this pivot is exactly
$\mathbb E H(p,u)D^+(p,u)$. It is one part of (4)'s error.
Thus one cannot use (4) alone to show this hit mass is positive.

## 3. Simultaneous owner and tip laws at half

Suppose $d\to1/2$, and write $\epsilon=\max\|F-d\|_\Box$ over
the shadows and $\gamma=\max\gamma_X$ over the orientations. Assume
$$
                         K\gamma+K^{3/2}\epsilon=o(1).              \tag{5}
$$
Here $K=\max(1,\mathcal N_T/n^4)$. Repetitions give
$\gamma\ge d/n$, so $K=o(n)$. This regime includes the putative
case $K=O(1)$ and $N=o(n^3)$ at half.

Choose uniformly an ordered seven-slot proof with the three owners
$$
                (x,y,z),\qquad(s,p,z),\qquad(s,y,u).
$$
One may require an originally missing target $(s,y,z)$, all three
pairs of tips absent, and an injective split cube upon closing with
**any one** of the owners. There are $(2^{-10}+o(1))n^5$ such proofs.
With one common choice of this law the following hold.

* All three owner laws approach uniform on $T$ in total variation.
* The tip law at $(p,u)$ is, to $o(1)$ in unhalved absolute sum,
  $$ \frac{(1-H(p,u))D(W;\mu,\mu)(p,u)}{d^{10}n^2}.                \tag{6} $$
  Both rotations hold for the same law. At bounded $K$ this is a
  hole mask times a function determined to arbitrarily small
  absolute mean error by the common finite comparison in §1.
* If in addition $K^{12}d_3(\mu-d)=o(1)$ then all **three** tip
  laws approach uniform on their respective hole sets in total
  variation. In that case the same six marginal conclusions hold
  when choosing a qualifying **target** uniformly instead of a proof,
  retaining $(d^7+o(1))n^2$ qualifying proofs per target on the
  selected family.

Indeed (10) of seven flattenings gives each owner density
$d^9+o_{L^1}(1)$ on its occupied projection before the exclusions.
The total mass is $d^{10}+o(1)$. By (4) each occupied pair of tips
costs $o(1)$. The cost of actual targets is at most $K/n$, and
the three separate injectivity exclusions cost $O(1/n)$ by
[seven-slot transfer §2](seven-slot-transfer.md). This proves the
first two assertions. For the last, replace $W$ by $d^7$ using
seven flattenings (7), then use (1) to obtain
$$
        D(p,u)=d^7\mathbb E_s F(s,p)G(s,u)+o_{L^1}(1)
              =d^9+o_{L^1}(1)
$$
by the shadow cut bounds, for instance by the Hilbert-Schmidt norm
of the product of a small operator with a bounded kernel. The
normalizer is correct since $(1-d)/d\to1$. Finally the mean-square
comparison gives $W=d^7+o(1)$ off $o(n^3)$ targets. All exclusions
cost $o(n^5)$ on the previously eligible proofs, so by Markov a
family of $(d^3+o(1))n^3$ targets remains with the indicated
multiplicity. Its uniform law differs in total variation by $o(1)$
from the target law of the qualified proofs. Each comparison between
a target letter and its corresponding tip has word cost at most eight
by adjoining that owner to the seven-slot proof.

## 4. A limitation of the reference model

Uniform pair projections alone do not make (1) constant for arbitrary
nonnegative comparison densities. On three uniform copies of a
three-set take $f$ of values $(-1,-1,2)$, $d=1/2$, $0<\alpha<1/16$
and $\mu=d+\alpha f\otimes f\otimes f$. All line averages equal $d$
and $0\le\mu\le1$. In the connected punctured cube expansion,
an internal edge with just one nonconstant endpoint gives zero.
Thus
$$
 W(s,y,z)=d^7+\alpha^7 2^9 f(s)f(y)f(z),\qquad
 D(p,u)=d^9+\alpha^9 2^{12} f(p)f(u).
$$
The second formula uses the two extra second moments and
$\mathbb E f^3=2$. This example concerns only the comparison
formula. It is not a partial Latin example satisfying (5), and
does not show that the extra hypothesis in §3 is necessary.

[DATA] [Exact checks](code/check_codex_seven_flattenings.py) include
2,377 physical two-arm records, 72 tip-mask identities, 72 one-arm
replacement bounds, and the nine biased values in §4. See also
[seven fibres](seven-fibres.md) for a relative criterion at growing
name order.

# Prescribing both cross signs on strips and moving probes

[PROOF, provisional hand proof] Throughout take the half regime and
$N=O(n^2)$. We use [ordinary scarcity](ordinary-scarcity.md), including
its metric input. In particular any list of triangles
$$
       \tau=((a,s,t),(r,b,t),(r,s,c))
$$
with missing outer pairs has $\sum m(a,b,c)^2=o(n^4)$. On a test
$p\in A_b$ put $z=P_b p$. Write
$$
   W=g(p,c)g(a,z),\qquad f=2F-1,\qquad h=2H-1 .
$$
We distinguish tests at one of the internal vertices from tests
depending only on the two outer vertices at fixed $b$.

## 1. Quantitative statement with a strip at the middle label

For any $0<d\le1/2$ choose $J_b\subseteq A_b$ arbitrarily. For
each sign $\alpha$ and each $\eta<d^6/792$, except for $o(n^3)$
triangles with $|J_b|\ge dn$,
$$
      n^{-1}|\{p\in J_b:F(p,s)=1,\ W=\alpha\}|>\eta .             \tag{1}
$$
This includes a negative or positive product. By exchanging rows
and symbols it also holds with $H(s,z)=1$ in place of $F(p,s)=1$.

Repeat [ordinary scarcity §§4–6](ordinary-scarcity.md) on any contrary
positive list, this time with target $W=-\alpha$ on $J_b$. In the
bounded-multiplicity case use $\mathbb E_p 1_{J_b} W=o(1)$ in absolute
list mean, by cut at fixed $a,b$ with $c$ free before restricting.
Also $|J_b\cap A_s|=|J_b|/2+o(n)$ in list mean by cut of $F$ and
the pair load. The approximation on $J_b$ is now
$f(p,s)\simeq-\alpha g(a,P_b p)g(p,c)$, to $(2\eta+o(1))n$ errors.
The extra scalar cancels in the six-cycle. The diagonal errors still
cost at most $\eta$ each before the forest saving. The activation is
at least $d/2-o(1)$ instead of $1/4-o(1)$. Consequently
$(d/2)^6\le(99/8)\eta+o(1)$, a contradiction.

For growing multiplicity let $U=\{p\in J_b:W=\alpha\}$. We first
check in occurrence probability
$$
                      |U|/n\ge d^2/(4+d)-o(1).                    \tag{2}
$$
On a contrary positive list trim away whole roots of multiplicity
above $o(n)$ by the second moment and then keep $(a,b)$ with at
least $\delta n$ occurrences for small fixed $\delta>0$. This
retains a positive list. Given a sampled $(a,b)$ in that law, draw
$c$ from its occurrence distribution. Conditional atoms are $o(1)$
and marginal atoms are $O(1/n)$. Let
$$
 J^+=\{p\in J_b:-\alpha g(a,P_b p)=1\},\quad u=|J^+|/n,\quad
 v=\mathbb E_{c\mid a,b}|J^+\cap G(\cdot,c)^{-1}(1)|/n .
$$
The $g$ cut gives $u=|J_b|/(2n)+o(1)$ and the same estimate for
the mean density of $g(p,c)=1$ on $J_b$ with full denominator,
in absolute mean. The pair laws of $a,b$ and $b,c$ are bounded by
constant multiples of uniform. Hence the conditional mean of $|U|/n$
is $2(u-v)+o(1)$ in this sense. By [activation cap §1](ramsey/activation-cap.md),
$$
                       \mathbb E v^2\le2\mathbb E(v-v^2/u)+o(1),
$$
where the ratio is zero at $u=0$. One must localize this bound in
$u$ before using it. Restrict $(a,b)$ to any fixed positive bin
of $u$ in an interval $[l,l+\xi]$, $l>0$. The same atom estimates
and cut estimates apply. Thus $\mathbb E v\le 2(l+\xi)/(2+l+\xi)+o(1)$
there by Jensen. Take a fine fixed partition with bins meeting
$u\ge d/2-o(1)$. Since $2l-4l/(2+l)$ increases and equals
$d^2/(4+d)$ at $l=d/2$, a putative fixed positive deficit on every
retained occurrence is impossible. This proves (2).

Now use the fresh matching comparison on $U$ given $a,b,c$, with
$s$ sampled among the growing list of representations of this root.
As in ordinary scarcity §5 we would have
$$
                 d^2/(16+4d)\le\eta+\sqrt{2\eta}+o(1).
$$
But $d^6/792+d^3/\sqrt{396}<d^2/18$ for $0<d\le1/2$.
This proves (1).

## 2. Four outcomes at fixed pairs

At $(b,s)$ take any common row set $J=A_b\cap A_s$ and common symbol
set $B_b\cap B_s$, writing
$$
          L=g(T_b t,P_s p),\qquad L'=g(T_s t,P_b p)
$$
on the common rectangle. For each of the four pairs $(i,j)$ of
signs the normalized count of $L=i,L'=j$ on this rectangle is at
least $1/405504$ in mean positive deficit over $(b,s)$. Indeed
$LL'=-W$ in either triangle order by the flip at its repeated label.
Use (1) with $J_b=A_b$ and $d$ approaching $1/2$ from below, then
the common-symbol degree $n/4+o(n)$. To split each product equally
use the uniform cut estimate on both individual signs. Thus the same
bound holds simultaneously on all four outcomes outside $o(n^2)$
pairs with any fixed slack.

More precisely, take any one external row set $J_0$ of density
$\theta>0$ bounded below, and any sets $V_{bs}\subseteq B_b\cap B_s$,
chosen separately for each ordered pair. For each outcome the count
restricted to $p\in J_0$ and $t\in V_{bs}$ divided by $n^2$ is at
least
$$
                      \frac{(\theta/2)^6}{1584}
                            \frac{|V_{bs}|}{n}                      \tag{3}
$$
up to vanishing mean positive deficit. For (1) take $J_b=A_b\cap J_0$
in the appropriate order, using the cut of $F$ to control all but
$o(n)$ labels at fixed slack. The exceptional triangles still cost
$o(n^4)$ when restricted to any of the symbol sets. The sign
splitting holds on each such rectangle by separate injections. Varying
$\theta$ follows by subsequence extraction. One can exchange the
two axes of the tests. This argument allows only one of the two
test sets to depend on the pair.

## 3. A qualitative insertion rule with moving masks

Give any list of triangles an arbitrary additional mark and count
its probes $p\in A_b$ with two further restrictions
$$
                       U(a,b,p)V(c,b,p)=1.                        \tag{4}
$$
These are arbitrary zero-one masks. Suppose the count has positive
lower density in units of $n^4$. Then one can additionally prescribe
**either sign of any one** of
$$
                      f(p,s),\quad h(s,z),\quad g(p,t),\quad g(r,z)
                                                                      \tag{5}
$$
and retain positive lower density. The last two signs are opposite
up to flip errors. The inputs of $U,V$ can include $z$ since it is
determined by $b,p$.

If the desired count vanishes on a subsequence, first consider the
part of (4) with list multiplicity at most a fixed $C$. At fixed
$b$ each of the outputs $s,t,r$ forms a table on $(a,c)$ of load
at most $C$ and is injective given either coordinate separately
on each layer. Indeed $t$ and $r$ correspond by $P_b$. Given $t,a$
recover $s$ at $a,t$ and given $t,c$ recover $s$ at $r,c$. Given
$s,a$ or $s,c$ trace the original path. Split into $C$ partial Latin
tables by numbering the occurrences at each position. The moving
test lemma [moving glue §§1,3](ramsey/moving-glue.md) on these
tables, using $p$ or $z$ as the test and the corresponding shadow,
inserts the desired sign. A failure on positive mass would give a
sequence of single $b$ and layer choices retaining positive density
and vanishing desired sign density, by averaging.

Thus we can keep positive mass with growing multiplicity, discarding
whole roots only. Sample a root with its occurrence weight. Conditional
on that root, the desired output has atoms $o(1)$ by the same
uniqueness. Its marginal atoms are $O(1/n)$ by the original triangle
loads. Apply [probe gains (2)](ramsey/probe-gains.md) to that law
with the other coordinate a free test. The allowed set of tests
in (4) depends only on the root. When testing $z$ use the image
under $P_b$. The integrated smaller of the two sign probabilities
on this set is bounded below, since the total mass is positive.
The atom assumption there holds because $1+N/n^2$ is bounded.
This proves the rule. One can equivalently use the two-draw
activation for the positive direction of the comparison and a
fresh matching for the other.

## 4. Inserting an outer cross first

If only $U(a,b,p)$ is imposed at the start, one may first prescribe
either sign of $g(p,c)$ and **then** use §3, preserving that sign
in $V$. Indeed trim to an upper multiplicity $o(n)$ by ordinary
scarcity (3) and to holes with at least $\delta n$ retained triangles,
losing at most $o(n^4)+\delta n^4$ probes. With $(a,b)$ as parameter
the law of $c$ now has the atom bounds just used, so both signs
occur on the moving test set. The dual statement starts with a
mask $V$ and first prescribes $g(a,z)$.

For instance if the initial probe mark depends on $b,p$ alone,
both signs of $g(a,z)$ can first be imposed by the cut of $g$ at
fixed $b$ and the load on $a,b$. Thus either choice of the two
outer signs and one of (5) occurs with positive lower mass, on
every positive joint restriction of this form. In particular the
choice $F(p,s)=1$ gives the two actual cross signs on common
arms with arbitrary triangle marks. The hypotheses here are just half density and quadratic
four-set count. We use (3) of ordinary scarcity in that regime.

At a fixed hole one may also take two tuples of any fixed sizes,
one of triangles with this $a,b$ and one of probes in $A_b$, with
independent joint marks on the two tuples given $a,b$. Use full
denominator $n^{2+k+l}$ for $k$ triangles keyed by $s$ and $l$
probes keyed by $p$. On positive starting mass one may impose
$g(p_j,c_i)$ and one choice from (5) separately in every slot
$(i,j)$ with prescribed signs. Work one slot at a time, freezing
all other $s$ and $p$ coordinates. Every previous slot then
restricts only the triangle, only the probe or just $a,b$. Failure
would select fixed frozen values retaining positive previous mass
but negligible new mass. The full normalization makes this averaging
valid without conditional estimates on a sparse fibre.

This transfer does not allow simultaneous prescription of $F(p,s)$
and $g(p,t)$ in the same slot together with both outer signs. That
is the distinction between the two-cross conclusion and a prescribed
centre.

## 5. Checks

[DATA] [Checks](code/check_codex_diagonal_boards.py) cover 500 rational
values of $d$, 99,546 projection-key comparisons and 4,248 nonsingleton
fibres counted over choices of internal output. These check the finite
loads before any triangle or probe selections.

# Preserving both extensions at a fixed crossing without a logarithmic loss

Use [cyclic fans](quadrangle-cyclic-fans.md) throughout. The
argument here supersedes the multiplicity split in
[crossed extensions](quadrangle-crossed-extensions.md) for the
main lower bound. It needs the JJMT input, and is independent
of the Chan–Zheng preprint.

## 1. A fixed side charged by the other three [PROOF]

With frozen $g_x=\gamma_x$ at positive degrees and 1 elsewhere,
let $m_{xy}$ count **current** physical copies and
$D'_x=\sum_y m_{xy}$. Thus $g_x D'_x\le w$,
$\sum D'_x\le2I$. The four-factor mass is denoted by $Y$.
In a fixed position, say $ap$, allow at most $s$ exceptional
physical copies depending arbitrarily on the four ordered
marks and even on the other three copies. Their entire
four-factor cost is at most
$$
 \begin{aligned}
 s\sum_{a,p,b,q}g_a g_p g_b g_q\,m_{pb}m_{bq}m_{qa}
 &\le s\sum_{b,q}g_b g_q\,D'_b m_{bq}D'_q\\
 &\le 2s I w^2=2s w^6/k.                         \tag{1}
 \end{aligned}
$$
This drops all tests, including the existence of the fourth
side. There is also a fractional version. At any vertex tuple
one may take an exceptional fraction at most $s/m_{ap}$ of
the **full product** of the four lists, with the same bound,
by multiplying out. Neither version requires crossing to be
independent of the exceptions. The charge is made in the
unrestricted product. The formulas hold in every position.

For instance a prescribed real polynomial of degree $s$ in
the parameter of $ap$ after the other three choices is paid
by (1) on every tuple where the polynomial is not identically
zero on this pencil. This follows by one-variable restriction.
The saved factor can also be spent on several different tests.

## 2. A simultaneous exceptional weight estimate [PROOF]

Use $P=n^{1/3}$, $k=w^3/n$ in the excess range, with
$R\asymp P^{1/3}k^{-2/9}$ and $S\ll Pk^{-2/3}$.
Start with any graph obeying the caps, carrier exclusions and
part bounds of [cyclic fans, §4](quadrangle-cyclic-fans.md).
All nonzero current endpoint multiplicities are assumed at
least $\xi k$ for fixed $\xi>0$. Use the four factors even
for rectangles for which no original eligibility was required.
There is an exceptional set of four-factor mass
$$
                         O(w^6/k)=o(w^6) .             \tag{2}
$$
Every full-rank root outside it has the following property.
In **each** orientation it can be extended, keeping its four
actual copies, to a $K_{3,2+\lfloor c k\rfloor}$ of current
gaps. All its four-cycles are noncyclic and have actual rank
four. Every chosen support contains exactly its two assigned
marks among the entire selected mark set. The two extensions
are separate, as in the previous statements. One can also
require the root itself to have these exact zeros by including
all its extra incidences among the exceptions. This costs
only a bounded number of uses of (1). The same applies to
singular choices on noncyclic roots by the last-pencil test.

First use (5) of the cyclic fan proof, with
$\theta=1/10$, $J=\lceil k\rceil$, $M=k^2$,
$T=k^{-2/3}T_0$, $T_0=P^{1/3}k^{16/9}$.
The deficient four-factor loss in either orientation is
$O(w^6/k^{4/3})$. For every remaining ordered vertex tuple
choose in advance a third row and $J$ additional columns with
all four-cycles noncyclic. Do this separately in each orientation.
The choices depend only on the tuple and current graph,
before using any of the four individual root copies.

For a prescribed side and orientation discard choices whose
support contains the third row or at least $J/8$ of the extra
columns. The former condition allows at most one support,
the latter at most eight, since the two endpoints and each
distinct column determine at most one circle. Apply (1) over
the eight tests.
For a surviving root at least half the extra columns avoid
**all four** old supports. At this stage the crossing, if
specified, is still present on the same physical pair.

Keep any $\lfloor c k\rfloor$ of these clean columns.
At each newly filled edge forbid extra incidences with the
entire chosen mark set and rank failure in each completed
four-cycle. There are at most $3+\lfloor ck\rfloor$ tests
of the first kind and $2(1+\lfloor ck\rfloor)$ of the second.
Each eliminates at most one support by uniqueness through
three marks and the [rank argument](rank-four-quadrangles.md).
Take $c$ small compared with $\xi$. The claimed drawing
results. This proves (2).

The proof also gives a version with
$M\asymp k^{9/4}$, $J\asymp k^{3/2}$, $T=k^{-1/2}T_0$
and $64\le 16J\le M$, with suitable constants, at the same
cost (2). In this case $\gg k^{3/2}$ simple extra columns
can be kept free of incidences on the actual root supports,
before selecting order $k$ of them for simultaneous rank.

## 3. Crossing consequence and the fixed opposite lists [PROOF]

Take any fixed positive density restriction of the prepared
original gaps, and discard endpoint pairs with fewer than
$\xi k$ copies inside it. The cost is $O(nS\xi k)$, an
arbitrarily small fixed fraction of $I$ for small $\xi$.
[Homogeneous stars, §3](quadrangle-homogeneous-stars.md)
as detailed in [crossed extensions, §3](quadrangle-crossed-extensions.md)
gives four-factor weight $\gg w^6$ of actual single-crossing
full-rank rectangles here. The cost (2) is negligible.
Therefore
$$
 \boxed{Y(\text{actual crossed roots admitting both extensions})
                         \gg w^6 .}                 \tag{3}
$$
This holds on original unshifted copies throughout the excess
range. It also holds with the actual roles prescribed by the
star extraction, requiring the one branch type and orientation
on its roots. The extensions can use the whole chosen restriction.
One can further discard any of the exceptional sets in (1)
with total budget $o(k)$.

Choose a crossing pair per root and fix its order $ap,bq$.
There are at most two original interior crossing sites for
each ordered pair of supports. At each site there is at most
one physical gap in whose interior it lies on each support.
Consequently a site contributes at most a constant times
$$
                   g_a g_p g_b g_q\, m_{pb}m_{qa}.        \tag{4}
$$
Here $m_{pb},m_{qa}$ use the genuine cyclic lists. One may
take only connectors occurring in one of the counted events
at this site. Discarding all sites carrying less than
$\epsilon k^2$ actual mass each costs at most $2\epsilon w^6$
for ordered sites. This restores the full $k^2$ threshold
from the $k^2/L^3$ of the multiplicity splitting argument.

In (4) the admissible upper problem can be restricted to
root copies permitting **both** noncyclic induced extensions.
By (1) even after fixing one of the two remaining connectors,
any list of $o(k)$ choices of the other is negligible in total,
independently of the site. Neither (1) nor (3) bounds the
remaining product (4) on all sites. The crossed-root count
uses the four factors. For original certified events (4) of
the cyclic fan proof transfers (2) to an exceptional upper
bound $O(w^6/\sqrt{k})$ with the original weight. It does
not convert (3) to a crossed lower bound in that measure.

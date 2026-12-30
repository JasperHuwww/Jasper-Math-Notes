# Repeated gaps of one circle in a part and heavy opposite pairs

Local manuscript. Use the existing original selected quadrangles
$a,C,p,D,b,F,q,E,a$ with $U\gamma_p\gamma_q/W_{ab}$ from
[the ordered sum](quadrangle-orders.md). Work in the planar excess
range $I=nw$, $w\ge n^{1/3}$,
$w\ll n^{4/11}\ell^{2/11}$, $\ell=\log(2n)$.

## 1. Local crossing and return counts [PROOF]

Use the connected parts in [the separator proof, §7](quadrangle-planar-partition.md)
with $A\ge1$. Write $s_i$ for the number of marks there, so
$\sum_i s_i\le n$, $\sum_{i\,\mathrm{nonsingleton}}s_i^2\ll A^2n^2/w^2$.
Take any family of uncut short gaps with disjoint interiors on
each supporting circle, with pair multiplicities at most $M\ge1$.
Do not count both orientations of a gap. Let $q_{iG}$ count
those gaps of $G$ in part $i$. For $r\ge1$ one has
$$
 \sum_{i,G:q_{iG}\ge r}q_{iG}
 \ll M n+ M A^2 n^2/(w^2r^2). \tag{1}
$$

Indeed restrict in part $i$ to circles contributing at least $r$
gaps, and count just their gaps there. If there are $e_i$ such
gaps there are at most $e_i/r$ distinct supports. The drawing
has $O((e_i/r)^2)$ crossings after resolving multiple contacts
and arcs through other vertices by the local port construction
in [the switching proof](rank-four-switching.md). More explicitly,
only contacts of distinct used supports can require a crossing,
and two supports meet at most twice. At a terminal on the
interior of a single used arc with no other used support, route
the arc around the terminal. The
[multigraph crossing inequality](next-dense-low-codegree.md) gives
$$
 e_i\ll M s_i+(M s_i^2(e_i/r)^2)^{1/3}
 \quad\Longrightarrow\quad
 e_i\ll M(s_i+s_i^2/r^2).
$$
Summing proves (1). The use of $e_i/r$ rather than the number
of all circles visiting the part is essential.

Take
$$
 R=\left\lceil(n^{1/2}\ell^2/w)^{2/3}\right\rceil,\quad
 K_0=w^3/n,\qquad r_0=A\sqrt{R/K_0}.
$$
The gap multiplicity cutoff $R$ costs $o(I)$ by the
[rich-lens bound](quadrangle-rich-traces.md). For $M=R$ the
right-hand side of (1) is $O(nR+I(r_0/r)^2)$. In particular
one can discard $o(I)$ more gaps to ensure
$$
 q_{iG}\le \ell r_0\ll A\ell^{5/3} n^{2/3}w^{-11/6}
 \ll A\ell^{5/3} n^{1/18}. \tag{2}
$$
This counts **usable gaps**, hence at most twice this many
usable endpoints on each circle in a part. It does not bound
all its geometric incidences there. The estimate applies directly
to the original family, or separately to the short sublists.

## 2. A second moment without the multiplicity cutoff [PROOF]

There is a useful version on *all* uncut original minor gaps.
Assume $1\le A\le\ell$. Define
$$
 R_1=(n^{1/2}\ell/w)^{2/3},\qquad
 b=A\sqrt{nR_1/w^3}.
$$
Then the counts $q_{iG}$ of all these gaps satisfy
$$
 \sum_{i,G}q_{iG}^2\ll I(1+b). \tag{3}
$$
For each $r\ge1$ split by a multiplicity threshold $M$,
using multiplicities in this uncut family. On each circle/part
pair with at least $r$ gaps at least half the gaps are either
above the threshold or at most the threshold. In the latter
case apply (1) with $r/2$ (use 1 if necessary) just to the
low multiplicities. In the former case use the total degree
bound for nonoverlapping lenses, [Ezra, Raz, Sharir and Zahl,
Theorem 1](https://arxiv.org/pdf/2012.04204), with a bounded
coloring for closed arcs as in the
[matching proof](quadrangle-short-matching.md). This gives
$$
 T(r)=\sum_{q_{iG}\ge r}q_{iG}\ll nM+
 M A^2 n^2/(w^2r^2)+ n^{3/2}\ell M^{-3/2}+n.
$$
For $1\le r\le d=A\sqrt n/w$ use
$M=\max(10,R_1(r/b)^{4/5})$. The expression
$R_1(r/b)^{4/5}=R_1^{3/5}(w^3/n)^{2/5}(r/A)^{4/5}$
is polynomially large in our range. Thus
$T(r)\ll I\min(1,(b/r)^{6/5})$ there, including the trivial
bound $I$. Its sum over these integers is $O(I(1+b))$.

For $r>d$ use the elementary fact that three distinct marks
lie on at most one circle. On each support in a part the number
of marks is at least the number of its gaps. Hence
$T(r)\ll \sum_i s_i^3/r^2\ll n d^4/r^2$ on the nonsingletons.
To avoid a loss at the join, use the *better* rich-circle tail
from [the partition proof, §6](quadrangle-planar-partition.md),
dyadically for $r>d$. For $r$ to $2r$ the total count is
$O(n+n d^2/r^2+n d^4\ell/r^{9/2})$ by counting circles with
at least $r$ marks in each part. Multiplication by $2r$ and
dyadic summation to $2d^2$ gives $O(nd^2+nd+nd^{3/2}\ell)$.
This is $O(Ib)$ since $d$ grows polynomially and
$nd^2/(Ib)=A/\sqrt{R_1 K_0}=o(1)$. Summing $T(r)$ counts each
$q_{iG}$ exactly $q_{iG}$ times. This proves (3). In particular
if $\gg I$ gaps survive the cuts then at least $\gg I/(1+b)$
distinct circle/part pairs contribute, by Cauchy.

## 3. A stronger cutoff on the original weighted sum [PROOF]

Take $A=\ell$. After $o(I)$ physical gap deletions the total
**original** weight on ordered opposite pairs contributing
at least $\Lambda=n^{93/200}$ each is $o(n^2)$. This sharpens
the $n^{13/25}$ cutoff of
[the earlier trace proof, §4](quadrangle-rich-traces.md).
It applies with either choice of opposite positions.

Delete cut gaps, apply §1 with $M=R$, and also use the cutoffs
of [the four-shift argument](quadrangle-four-shifts.md) and
the earlier trace proof. In particular every remaining endpoint
has full incidence degree at most $H=n^{2/3}w^{-5/6}\ell$,
and a surviving circle has at most $h_*=n^{10/27}\ell$ selected
marks on the original list. These cost $o(I)$ deletions. The
gap load bound pays $o(w^6)$ for all these deletions. We prove
the $o(n^2)$ estimate on the family *after* them. Write
$m_{pb}$ for the surviving multiplicities and $d_b=\sum_p m_{pb}$.
Retain the original $\gamma,W,U$.

Let $P_C^*$ contain just the endpoints of surviving gaps of $C$.
For each $b$ put
$$
 Z_C(b)=\sum_{p\in P_C^*}\gamma_p m_{pb}.
$$
By (2) only endpoints from the part of $b$ can contribute, and
$$
 Z_C(b)\le 2R\ell r_0\ll n w^{-5/2}\ell^4=:T_1.
$$
Here and below enlarge the implicit constant in $T_1$ to give
a literal bound. In particular no tested family is thrown away
in deriving this inequality.

There is a second bound after discarding negligible *weight*.
For fixed $b,C$, the total weight over all $F$ of events using
$b,C$ in these positions is at most $2U Z_C(b)$. Indeed for
fixed $p$ there are at most two choices of $a$ on $C$, and
summing $\gamma_q m_{aq}m_{qb}$ gives at most the original
$W_{ab}$. This is where normalization matters. For fixed $b$
sample each $p$ independently with probability $\gamma_p m_{pb}/R$.
The point-circle estimate gives, for any $j$ selected circles,
$$
 \sum_C Z_C(b)\ll R^{1/3}d_b^{2/3}j^{2/3}
 +R^{5/11}d_b^{6/11}j^{9/11}\ell^{2/11}+d_b+Rj.
$$
We may count all geometric incidences of the sampled points for
this upper bound. Apply it to the circles with $Z_C(b)\ge t$
for $t$ larger than a sufficiently large multiple of $R$,
and use $j\le\sum_C Z_C(b)/t$. Absorption gives
$$
 \sum_{C:Z_C(b)\ge t}Z_C(b)
 \ll d_b+R d_b^2/t^2+ R^{5/2}d_b^3\ell/t^{9/2}.
$$
Set $T_2=n^{1/27}w^{10/27}\ell^3$. All events with
$Z_C(b)\ge T_2$ cost at most
$$
 O\left(UI(1+RH/T_2^2+R^{5/2}H^2\ell/T_2^{9/2})\right)=o(n^2).
$$
Indeed $UI\asymp w^5$. The last term is $O(n^2\ell^{-43/6})$,
and the middle one has maximal power strictly below two
even at $w=n^{4/11}\ell^{2/11}$.

On the remaining sum set $Z_C(b)=0$ on the discarded indices.
We have $Z_C(b)\le T=\min(T_1,T_2)$,
$S_C=\sum_b Z_C(b)\le w h_C$ for original list size $h_C$,
and for each pair the remaining weight is at most
$4R\sum_{b\in P_F}Z_C(b)$ by the two adjacency choices on
each list. Apply the earlier trace proof, §4, with this $T$ in
place of $R_0t$ and threshold $\Lambda/2$. Since $RT=o(\Lambda)$
the weight on those pairs is at most
$$
 O\left(Rnw^2+\frac{R^3 T n h_* w^3}{\Lambda^2}
 +\frac{R^{11/2}T^{5/2}\ell n h_*^2w^4}{\Lambda^{9/2}}\right)=o(n^2).
$$
For clarity put $w=n^v$ ignoring logarithmic factors. Write
$\rho=1/3-2v/3$ and
$z=\min(1-5v/2,1/27+10v/27)$. The two required threshold
exponents are
$$
 (3\rho+z+10/27+3v-1)/2,\qquad
 (11\rho/2+5z/2+20/27+4v-1)2/9 .
$$
Both are maximal at $v=52/155$ where the two bounds on $z$ agree.
Their values are $3629/8370$ and $17486/37665$, strictly below
$93/200$. Fixed logarithmic powers are harmless.

Finally any pair of original post-deletion weight $\ge\Lambda$
either still has at least half that weight or has lost at least
half to the discarded indices. Charge twice to the corresponding
estimate. Reversing the cycle exchanges the two opposite pairs
while keeping the diagonal and the weight. The upper proof did
not need eligibility on either intermediate. This completes the
claim.

## 4. Remaining issue

After these tests $\Omega(w^6)$ original weight remains on
ordered opposite pairs of weight below $n^{93/200}$ in both
directions. The $O(n^2)$ available pairs still suffice at this
cutoff. In particular this does not address the complete
high-multiplicity sum for the actual crossing pairs of the
strip comparison, whose two-connector weight is already at
most $R^2$ per ordered crossing.

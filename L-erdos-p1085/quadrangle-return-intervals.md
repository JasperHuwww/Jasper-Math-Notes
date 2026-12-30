# Repeated order tests on one fixed terminal circle

Combine [return orders](quadrangle-return-orders.md) with
the independent collaborator's minimum-multiplicity argument
for the two connector orders. All three pairwise interval
minors can be forced in many disjoint intervals on the very
same terminal circle, for one **fixed physical starting gap**.
These are not necessarily projections of a common 3D grid.

## 1. Statements

Use the notation of return orders. Put
$$
      X=n^{1/9} k^{-11/9},\quad R\asymp_\delta X k,\quad
      w=X^3 k^4,\quad n=X^9 k^{11}.
$$
Thus $X\gg1$ by the log-free incidence bound. At each
surviving tuple choose the opposite gap $bq$ to have
**minimum current multiplicity** on the four sides. The
corresponding first side $h=ap$ is the one opposite $bq$.
Use a fixed tie-breaking rule depending only on the tuple.
Orient it with $p$ a weighted intermediate as before.
Different assignments can be accounted for separately.
This reindexing does not impose a new eligibility condition.

At fixed $h,F$ order $x,y$ on $C$ and $z$ on $F$ as in
return orders. On an interval of the $z$ order ask for
the following three grids, using the given family of roots
and their induced continuations restricted to that interval.

1. An $r_0$-grid in $x,y$, with no further restriction.
2. An $r_1$-grid in $x,z$ at **one** value of $b$.
3. An $r_1$-grid in $y,z$ at **one** value of $q$.

The $b,q$ exhibiting the two mixed grids may differ from
all pairs on the first grid. The cuts can be fixed in
advance, arbitrarily for each list. Put
$M_i=3r_i 2^{8r_i}$.

**Positive weight.** Take any family with
$Q_0(\mathcal Q)\ge c w^6$ after at most the allotted
$\delta I$ additional deletions described below. Take any
assignment of quarter-lists to its roots. For some $h,F$
at least $s$ disjoint ordered intervals of $z$ each pass
all three tests whenever
$$
       M_1\le c_1 k,\qquad s M_1\le c_1 k^4,\qquad
       s M_0^3\le c_1 X k^6,                                \tag{1}
$$
where $c_1>0$ is sufficiently small depending on $c,\delta$.
For example one may take $s=\lfloor c_2 k^3\rfloor$,
$r_1\gg\log k$ and $r_0\gg\log n$ since
$X^{1/3}k=n^{1/27} k^{16/27}$. If only the first test is
required the middle condition in (1) can be replaced by
$s\le c_1 k^4$ and $M_1$ is irrelevant. Section 5 also
gives a larger count in that case.

**Upper bound at the target scale.** For a family containing
all remaining certified copies of its selected ordered
mark tuples, absence of these $s$ intervals at every $h,F$
gives
$$
 Q_0\ll_\delta n^2(1+\sqrt{s M_1})
   \quad\text{if}\quad M_1\le c_3 k,\quad
                   s M_0^3\le c_3\sqrt X\, k^2 .           \tag{2}
$$
Here $c_3>0$ depends on $\delta$. When only the first
test is required replace the right hand side by
$O_\delta(n^2)$ and omit $M_1$. Thus for the first test
alone use $s$ and $M_0$ both of small constant times
$X^{1/8}k^{1/2}\ge n^{1/72}$, with rounding for $M_0$.
For all three tests take $s M_1\le L^{12}$ in (2).
For $o(I)$ deletions use $s M_1\le L^{10}$ and strict
slack in the other parameter bounds, as explained in §6.
For a subfamily one may test its full closure under
certified copy choices at each ordered tuple with any
extension of its interval assignments. The positive-weight
statement (1) does not require that closure.

## 2. Preparation and slicing [PROOF]

Use the preparation of [return orders §§2–3](quadrangle-return-orders.md),
including its extra partition and capped continuations.
Additionally take the large-site deletions of
[two orders §2](quadrangle-two-orders.md) with a large
constant $A_\delta$ at both ends of all originals.
Use the degree cutoff of [connector codegrees §2](quadrangle-connector-codegrees.md),
so the sum $S_2$ of squared frozen degrees over the retained
marks is $O(I H)$, with $H/w=\sqrt X$ for
$H=n^{2/3}w^{-5/6}$. The root cap and all constants can be
chosen for the given loss. Finally erase whole pairs with
remaining multiplicity less than half their frozen original
multiplicity. Their remaining copies cost at most the
preceding losses. Budget for this in advance. This still
costs at most $\delta I$ in total, leaves a current floor
$\gg k$, and does not change $W_{ab}$ or any other frozen
data. Use the auxiliary family of return orders unchanged
for the continuation.

An exceptional endpoint is a large projective intersection
of its two incident supports in the inverted system of two
orders §2. At fixed tuple the fraction of all original
choices with such an endpoint on surviving sides is
$O_\delta(1/k)$. Thus its original mass costs
$O_\delta(w^6/k)$ for an arbitrary subfamily. In the
tuple-closed case it costs $O_\delta(1/k)$ of the **actual**
mass. Indeed in the current product the side lists have
size $\gg k$. Each side loses at most two supports to
extra incidences. At most one last choice gives singular
rank for fixed other valid choices by
[rank-four quadrangles §4](rank-four-quadrangles.md).
Eligibility, the noncyclic test and weights only use the
marks and the frozen graph. Thus the closed family at
any contributing tuple has at least $1-O_\delta(1/k)$
of the current full product. This also applies to the
large-site fraction by the at most $A_\delta$ choices at
a fixed incident support. We charge exceptional endpoints
once, even if an interval decomposition is later used.

Suppose the required intervals do not exist. At each $h,F$
take the shortest initial segment satisfying all requested
tests and repeat on the remainder until impossible. Remove
the last site of each selected interval as a single atom,
keeping all ties together. Fewer than $s$ atoms are removed
and at most $s$ intervals remain, each failing at least
one test. Assign each such interval one failing test.
All histories on it are charged using that test. No tests
at different assignments need share their cuts.

The single atoms are covered by the first rule of return
orders §4 with $P_1=s$. For a failing mixed test orient
its matrices on each interval and use that same §4 with
$P_1=2sM_1$, $J=2M_1$. Outgoing from a given connector
one must allow the union over intervals. In the other
direction the continuation fixes $z$ and hence its
interval. The first-rule costs together, after normalizing
the product weight by $w\lambda$, are
$$
                 O_\delta(n^2\sqrt{sM_1}).                  \tag{3}
$$
Use $M_1=1$ for (3) if mixed tests are absent.
The second-rule cost is $O_\delta(w^6 M_1/k)$ in an
arbitrary family. In the closed case it is
$O_\delta(Q_0 M_1/k)$, by the current product comparison
above and the common majorant in return orders §2. It
can be absorbed for $M_1$ a sufficiently small multiple
of $k$.

## 3. Large multiplicity in a failed connector interval [PROOF]

Choose a real threshold $T\ge1$. At an interval without
an $r_0$-grid in $x,y$, consider first the tuples with
minimum multiplicity at least $T$. Fix the base consisting
of the four old marks, $h$ and the physical $bq$ on $G$.
For a fixed continuation, $z$ specifies its interval.
The remaining pair choices $D,E$ occupy distinct $x$ for
distinct $D$ and distinct $y$ for distinct $E$, by the
three-point property and absence of extraneous incidences.
If the two current lists have lengths $d,e$, the number
of such pairs on this continuation is at most
$M_0(d+e)$ by [Fox Theorem 13](https://arxiv.org/pdf/1310.8378#page=9)
as applied in two orders §4. In particular it is at most
$2M_0 de/T$. This uses the interval's entire projection,
even though we count just one continuation here.

Sum against the common auxiliary majorant of return orders
§2 before summing over the base, dropping other restrictions.
The normalized cost is $O_\delta(w^6 M_0/T)$, or
$O_\delta(Q_0 M_0/T)$ for tuple-closed families. Take
$T=C M_0$ for a sufficiently large constant. This charge
does not contain $s$. It also allows the original quarter-list
to depend on both actual connector choices.

## 4. Small multiplicity in a failed connector interval [PROOF]

Now $bq$ has fewer than $T$ choices. This fact only uses
that the opposite side was chosen to be minimal. Work
first on an arbitrary family and use the four factors
$Y=g_a g_b g_p g_q$ for the **root**, as in return orders §3.

After the exceptional endpoints already charged, a site
class with more than $B\ge1$ incident copies at either
end costs $O(D_v^2/B)$ ordered adjacent pairs at that
end in total by [two orders §3](quadrangle-two-orders.md).
For the pair $ap,pb$ at $p$ sum the remaining $aq$
using $g_a D_a\le w$ and pay $T$ for $bq$, retaining
$g_p$. For $ap,aq$ at $a$ use $g_pD_p\le w$ and
retain $g_a$. Thus this medium-site charge is
$O_\delta(I w^2 T/B)$ in $Y$, also after weighting by
the normalized auxiliary mass, which is bounded at each
root. Relative to $w^6$ this is $O_\delta(T/(kB))$.

For the other histories in any one failed interval at
$h,F$, pad each site class to size $\lceil B\rceil$ and
sample one copy per class. Applying Fox and averaging gives
$O(M_0 B(D_p+D_a))$ pairs of physical adjacent copies.
Each fixes $b,q$. There are at most $T$ choices of $G$
and at most $O(R^2)$ continuations for $G,F$, since their
intersection fixes the crossing gaps up to bounded choices.
Retain $g_a g_p$. Summing over the at most $s$ intervals,
all $h$ and all $F$ gives
$$
    O_\delta(s n M_0 B I w T R^2)
$$
in the product count with root weight $Y$. After division
by $w\lambda$ and then by $w^6$, this is
$O_\delta(s M_0 T B/(X k^5))$. Indeed $w=X^3 k^4$.
Consequently by [return orders (5)](quadrangle-return-orders.md)
the relative original cost is at most a constant times
$$
           \left(\frac{T}{kB}
                  +\frac{s M_0 T B}{X k^5}\right)^{1/2}.     \tag{4}
$$
When this case is nonempty $T\gg k$. Take $B=C' T/k$
with $C'$ large enough for a small first term. With
$T=C M_0$ the second term is
$O_{C,C'}(s M_0^3/(X k^6))$. Combining (3)–(4) and
the large multiplicity cost proves (1), by choosing
constants in order of dependence. The normalized total
product is at least a constant times $Q_0$ by return orders.

## 5. Direct small-multiplicity charge at the target scale [PROOF]

For (2) use the original weight at small multiplicity.
As before the case needs attention only if $T\gg k$.
Take site caps
$$
                    B_p=k^2,\qquad B_a=T k\sqrt X
$$
up to rounding. By two orders §3 the medium cost at $p$
is $O_\delta(n^2 k^2/B_p)$. At $a$ the same argument
improves to $O_\delta(T w S_2/B_a)$, since $bq$ has
fewer than $T$ copies and one sums over $pb$ using
$\gamma_p D_p\le w$. This is $O_\delta(n^2)$ as well.
The normalized continuation weight at each root is bounded.

In each failed interval at fixed $h,F$ count the remaining
adjacent pairs by sampling classes separately at the two
caps. The bound is $O(M_0(B_a D_p+B_p D_a))$.
Pay $T R^2$ for the rest and retain $\gamma_p$.
The relative cost after all summations and normalization
as in §4 is
$$
  O_\delta\left(\frac{s M_0 T (B_a+\sqrt X B_p)}{X k^5}\right)
   \ll_\delta \frac{s M_0 T^2}{\sqrt X k^4}
   \ll_\delta \frac{1}{k^2}
$$
under (2). All earlier proportional terms can be absorbed
in the tuple-closed case. This gives (2) for the three
tests together.

For just the connector test one may improve the atom
charge (3). At a fixed $h$ write $A_h(G)$ for the sum
of original weights on that opposite support. Remove from
this charge calculation any extraordinarily heavy
$G$ by the following estimate. At fixed $p$ use the
current multiplicities to put $t_b=\gamma_p m_{pb}/R$
and $D=w/R$. We have $\sum t_b\le D$ and $t_b\le1$.
For $M_p(G)=\sum_{b\in G}t_b$ we have
$A_h(G)\le 2 R^2 M_p(G)$ by first choosing $b$ then
the incident gap of $G$ and at most $R$ choices at $aq$.
The pair-intersection Cauchy bound of
[recursive windows §2](quadrangle-recursive-windows.md)
gives $\sum_{M_p(G)>3\sqrt D}M_p(G)\le 4D$.
Thus those roots cost $O(IwR)=O_\delta(n^2/R_0^2)$,
where $R_0=Xk$. For all others
$A_h(G)\ll R^2\sqrt D\ll_\delta w/\sqrt k$.
Also $\sum_G A_h(G)\ll wU$ by the frozen gap load.

Filter the continuation anchors additionally at each $h,G$
using weights $A_h(G')$ on the remaining middle circles,
as in return orders §3. Threshold $B_\delta w k$ for
the sum over other circles loses at most $O(w/B_\delta)$
anchors on each list by pair intersections. The common
majorant is preserved. At any retained $h,F,z$ the
product cost with original root weight is now
$O_\delta(wkR^2)$. Hence $s$ singleton sites per $h,F$
cost at most
$$
      O_\delta\left(w^6 \frac{s}{X k^4}\right)               \tag{5}
$$
after dividing by $w\lambda$. In (2) this is $O_\delta(n^2)$.
For (1) with just the first test, one may therefore replace
$s\le c_1 k^4$ by $s\le c_1 X k^4$.

## 6. Scope and losses

All losses before the argument are independent of the family
and the assignments. The constants for fixed $\delta$ in
(2) can be handled by slow diagonalization along the excess
sequence. For example take $s=\lfloor L^4\rfloor$,
$r_1=\lfloor(\log_2 L)/4\rfloor$ and
$r_0=\lfloor(\log_2 n)/2000\rfloor$.
Then $s M_1\le L^{10}$, $M_1/k\to0$, and
$s M_0^3/(\sqrt X k^2)\to0$.
Decrease $\delta$ so slowly that the implied constant in
(2) is at most $L$ and the conditions hold. This gives
the stated target scale. At fixed small $\delta$ the
original lower bound survives by the per-gap budget.

In these results the three grids occur in each of the
same terminal intervals on the same pair $h,F$. Their
partitions **inside** one interval need not align, and
$F$ may differ for different starting gaps. No conclusion
about a three-dimensional interval minor follows solely
from the three projections.


## 7. A common residual family inside every selected interval [PROOF]

The collaborator proposed a stronger test using successive
erasures. Here are the details, including two extra degree
requirements. In (1) require each of the $s$ intervals to
contain a **nonempty subfamily** of its histories with the
following properties.

* The global $x,y$ projection has the required grid.
  For every represented $b$, its $x,z$ projection has the
  required grid, and likewise $y,z$ for every represented $q$.
* For every represented base and entire fixed continuation
  (in particular fixed $z$), the bipartite graph of actual
  $D,E$ choices has minimum degree $\ge t$ on both shores,
  ignoring isolated vertices. One can take $t=\lfloor c_4 k\rfloor$.
* For each used physical adjacent copy, at fixed $h,F$
  within the subfamily, there are at least
  $u=\lfloor c_4 k^4/s\rfloor$ distinct $z$ values.

Here $c_4$ is sufficiently small depending on the mass fraction
and the preceding constants. The mixed and degree assertions
alone allow **any** starting-side assignment and need only
the first two conditions in (1). In (2) one may add the same
conditions with $t=\lfloor c_4 k\rfloor$ and $u=M_1$ when
both mixed tests are used. The constants can be decreased.

Indeed take existence of such a subfamily as the property for
the shortest-prefix procedure of §2. In each remaining failed
interval, repeatedly erase any failing projection in full, or
all histories at a single deficient vertex in either degree
test. Continue until empty. Each erased projection is charged
once. The matrices in the first bullet are charged at the
moment of erasure, so their subfamilies can be arbitrary.
Equations (3) and (4) and the large-multiplicity charge still
apply, since each $z$ determines its interval and each fixed
key is emptied at most once. In particular closure is used
only in comparing with the original pool **before** peeling.

For the second bullet, at most $t(d+e)$ pairs are erased at
any fixed base and continuation, by charging each vertex when
it is removed. As in §3 this costs a relative $O_\delta(t/k)$
by the floor and common majorant. In each surviving matrix
the second sites are injective on the two lists. It therefore
also contains a grid at any parameter $M_{\rm loc}<t/2$ by
Fox, since its number of edges is at least $t(d'+e')/2$ on
the nonisolated lists of sizes $d',e'$. For the third bullet
the first rule of return orders §4 costs only
$O_\delta(n^2\sqrt{su})$ for each type of physical copy,
using the union of its lists over intervals. This proves
the assertions. For the improved atom bound of §5 when
using only the global connector test, remove the heavy
roots and impose its additional filter **before** slicing.
All subsequent counts can use that restricted law.

## 8. The issue of common cuts

Here is the collaborator's obstruction for abstract **linear**
orders. Place consecutive groups $X_b$ on the first axis
and $Y_q$ on the second, indexed in increasing order.
The third axis consists of $z_{bq}$ in lexicographic order
of $(b,q)$. Include exactly
$$
                 X_b\times Y_q\times\{z_{bq}\}
$$
for all $b,q$. One can make all three local grids, the
two degrees in §7 and the global connector grid arbitrarily
large. Yet there is no $2\times2\times2$ interval minor.
The third coordinate is nondecreasing in both of the first
two. The product of the earlier two intervals cannot hit
a strictly later third interval than the product of the
later two. This tests these linear cuts only. It does not
realize the circle incidences or the weighted hypotheses.
See [common boxes](quadrangle-common-box.md) for positive
results using more than the projections.

# Restoring many connector pairs at once

This improves the last step of
[double separation](quadrangle-double-separation.md).
It uses the original availability of connectors and does not
introduce a stronger circle cutting assumption. The other
input is the logarithm-free incidence estimate as in
[signed poles §4](quadrangle-signed-poles.md).

## 1. Statement

Suppose there are $N$ wedges with all sites and ordinary marks
on the prescribed poles, as in double separation §1 before
connector restoration. Each wedge has the same two fixed poles
$P_1,P_2$ and a private common opposite $K_i$. Each of its two
records has a nonempty family of connector pairs in which each
positive fiber in either variable has size at least $s$.
The two connectors are original consecutive gaps joining an
endpoint on $P_j$ to one on $K_i$. All admissible choices satisfy the individual
record's rank and exact incidence tests. Assume $s$ exceeds
a sufficiently large absolute constant.

There are at least
$$
     \boxed{\quad c\min\{N,N^{7/11}s^{2/11}\}\quad}   \tag{1}
$$
jointly restorable wedges with no change of the four marks,
the pole choices or either recorded intersection in each
retained record. All the new connectors are distinct and the
full union has exactly the prescribed incidences. In particular
the allowed repetition of an ordinary mark on its own pole
causes no extra incidence.

For $T\gg w^6$ in double separation this gives
$$
        N\gg X^{1/4} k^{11/2},\qquad s\gg k,\qquad
        \text{joint size }\gg X^{7/44} k^{81/22}.                \tag{2}
$$
For arbitrary ordered applications first thin
the skeleton to the required order, then use its resulting
size $N$ in (1). The sign separation on both fixed poles already
holds before any additional thinning.

## 2. Bound on the frequency of a connector [PROOF]

For each record use the uniform distribution on its admissible
pairs. Each marginal has maximal atom at most $1/s$: a vertex
of degree $d$ on one side of the bipartite graph has $d$ neighbors
and each has degree at least $s$. Take independent choices for
the two records within a wedge.

Fix a connector role, including which of the two records it is
in. Write $v_i$ for its prescribed endpoint on the corresponding
fixed pole $P$, and $x_i$ for the other endpoint on $K_i$.
The $x_i$ are distinct across the wedges by the pole tests and
none are on $P$. The $v_i$ can repeat. Group the indices by $v$. The
collaborator observed that we can use **original cyclic adjacency** here. A fixed
connector support $J$ differs from $P$ and hence contains at most
two possible $v$. At each $v$ it has at most two neighbors in its
original cyclic list. All connector choices in this application
are original consecutive copies, with the list unchanged even
after erasures. Thus $J$ is possible at at most four indices
in this role, since the $x_i$ are distinct. Under a uniform draw
of the wedge index and a uniform admissible pair at each record,
the unconditional probability of any given support at this role
is at most
$$
                          \frac4{Ns}.                         \tag{3}
$$
This argument would require a replacement if arbitrary nonconsecutive
copies were allowed.

Discard outcomes with a conflict inside the wedge. Each
specified extra ordinary mark or site costs at most one member
in a connector pencil, and a specified forbidden support costs
at most one. Repeated prescribed endpoints are identified first.
The two connectors within a record are already valid and distinct.
Between the two records independence before the discards bounds
a collision by $1/s$ per pair of positions. The absolute loss is
$O(1/s)$. Choose the lower bound on $s$ so that
the retained mass is at least half. Condition on this retention
globally, without normalizing separately at each index.

## 3. Points on the two fixed poles [PROOF]

A further constant probability loss handles all cross-wedge
incidence tests where the point is an ordinary mark on a fixed
pole. Color the finite set of such candidate marks independently
green or red. For each outcome require its own such marks green
and any **other** such marks lying on any of its four connectors
red. Within the outcome there are no unwanted incidences by §2.
Each connector meets each fixed pole at most twice. Thus there
are only boundedly many color tests per outcome and they are
consistent. Choose one coloring retaining a constant total
probability, and condition on it.

Any two retained outcomes then satisfy these incidence tests.
An outcome's connector can contain a green mark of the other
one on a fixed pole only when this is already its own prescribed
endpoint. Shared marks have their union of prescribed incidences.
The coloring is common to the entire distribution. All marginal
bounds increase by at most an absolute factor.

## 4. Sampling the joint set [PROOF]

All ordinary points off the fixed poles, and **all** sites,
including those on the fixed poles, have atom $O(1/N)$ at
any specified role in the current law. Indeed each such point
appears in only one wedge before conditioning. The connector
atom bound has reciprocal scale
$$
          B\asymp Ns.
$$
For two independent draws use the incidence estimate of
signed poles §4 with these marginals. A point in any one of
these roles hitting a connector in the other draw has probability
$$
     O\left(N^{-5/11}B^{-2/11}+(N B)^{-1/3}
                +N^{-1}+B^{-1}\right).
$$
A connector collision costs $O(1/B)$, a repeated wedge $O(1/N)$.
All remaining geometric incidences involving a pole were checked
in the original skeleton. There are boundedly many tests.

For $N>s$ the total cost is
$O(1/N+N^{-7/11}s^{-2/11})$, using
$N^{2/3}s^{1/3}\ge N^{7/11}s^{2/11}$. Sampling a small absolute
multiple of (1) independently, then deleting one draw per
conflict, proves the assertion. For small bounded sample sizes
one internally valid outcome suffices. For $N\le s$ simply restore
a small constant times $N$ wedges greedily by double separation
§5 with $s$ in place of $\eta k$. The mixed incidence term alone
would not give the linear estimate in this last argument.

## 5. Retaining membership in a tested subfamily [PROOF]

The collaborator suggested a separate peeling step inside a
tested subfamily. The following applies also when its connector
lists are sparse relative to the ambient ones.

Let the tested mass be $n^2 d$ with $1\le d\ll k^2$.
Peel positive connector fibers of size less than $s$ **inside**
the tested subfamily until stable, separately for both connector
positions. If the remaining mass is at least half, run double
separation on it and use (1) with
$N\gg X^{1/4}k^{1/2}d^{5/2}$ and this $s$. All resulting
records belong to the tested subfamily. The other outcome
has the following distinct advantage.

**The peeled records.** For a fixed pair of designated supports
there are only boundedly many choices of anchors. Each of the
two erasure directions charges a fixed other connector at most
once per such assignment and there are at most $R$ choices of
that connector. Thus the price of a pole pair in the peeled
records is $O(sR)$. Also on any fixed pole gap the total price
of peeled records is $O(\lambda\min(1,s/k))$: in each erasure
direction fix the other three copies, enlarge to the unrestricted
frozen product with the missing multiplicity $\gg k$, and use
the original gap load there. This is a charge to unchanged
weights. Only the pair price will be needed in the next argument.

Suppose the peeled mass is $\gg n^2d$. Take
$A=C\min(R^2,sR)$, divide by $A$, and form the long blocks
of double separation §3 with $M\asymp n^2d/A$.
Their number is $b\ll n^3/M$. All constants may be adjusted
for the half-mass split. For active parameters $M\lesssim n^2$
by the pair cap and $M^2/n^3\gg H$, since $A\ll R^2$.
At a common opposite $K$ take two independent draws on its
incident records. Keep only columns with original mass at
least $c n d$. The discarded total can be made a small fraction.
This sampling scale is $\gg\lambda$; explicitly
$n d/\lambda = X^3 k^2 d$. The proof of
[signed poles §4](quadrangle-signed-poles.md) at $K$ now
discards only a small fraction of ordered pairs to obtain
the full joint incidence checks there, including connectors
and distinct ordinary marks. Use its estimates at any sufficiently
large fixed sampling parameter. These valid pairs have total
product weight $\gg (n^2d)^2/n$ in original units.

Some two different physical poles and their corresponding blocks
therefore have total valid product weight
$\gg(n^2d)^2/(n b^2)$. In the normalized law of these wedges,
each leg is dominated by its original measure divided by
$$
            \gg \frac{(n^2 d)^2}{n b^2 A}
             \gg\frac{n d^4}{A^3}
             \gg \lambda\frac{d^4}{k s^3}.                   \tag{4}
$$
Indeed the compatible other leg at a specified $K$ has price
at most $A$, and $n/R^3\asymp\lambda/k$. Apply the same
two-marginal argument as in
[two-pole families §2](quadrangle-two-pole-families.md) to
different wedges, with sampling parameter a small constant
times $\min(Xk^4,d^4/(ks^3))$ when this is sufficiently large.
The outcome has both strict orders, **distinct** ordinary marks
and full incidence without changing any record. This proves
the peeling alternative.

## 6. A uniform bound inside any tested subfamily [PROOF]

We now incorporate the collaborator's nested peeling idea. We
sum the *upper bounds* over the scales. This also handles the
bottom residue, where no restoration list need be available.

Put $B_0=X^{1/4} k^{1/2}$ and let $r\ge 1$. In **any** tested
subfamily of the prepared projected records, let a witness be
a set as in double separation §1, with both strict orders and
the full joint incidence conclusion, **all records from the test**.
As there, an ordinary mark on its own pole may repeat. If there
is no witness of size at least $r$, its original weight satisfies
$$
 \boxed{\quad Q_0\ll n^2\left[1+
      \left(\frac r{B_0}\right)^{2/5}+
      \left(\frac{r^{11/7}\min(R,r)^{12/7}}
                  {B_0 R^2}\right)^{2/5}\right].\quad}        \tag{5}
$$
This is a restricted upper bound. The two fixed poles and the
two intervals may depend on the tested subfamily. All weights
are unchanged and no loss from a logarithmic pigeonhole occurs.

**Bottom residue.** Fix a large absolute integer $s_0$ for (1).
First peel at $s_0$ as in §5. Suppose the erased mass is $n^2 d$,
$d\ge1$. Use §5 through (4) with $A\asymp R$. We obtain two
fixed blocks and a distribution on internally valid full wedges.
The effective denominator of either leg in (4) is at least
$$
            m_0\gg n d^4/R^3\asymp X^6 k^8 d^4.
$$
Apply §3 to the fixed poles, now requiring red also for the extra
ordinary contacts of the other private support $K$ with the two
fixed poles. All private circles are distinct from the fixed poles
and each wedge already passes its joint tests. This costs a bounded
factor, even with repeated ordinary marks on the fixed poles.

In each leg, any specified site or off-pole ordinary point lies
on a $K$ of at most $H$ possibilities, with price $\le A$ each.
A private circle has price $O(wR)$ at the fixed pole by the
adjacent-pair estimate of signed poles §4 or the pair cap.
Thus reciprocal atom bounds for these points and circles are
respectively at least constant multiples of
$$
         m_*=X^{3/2} k^3 d^4,\qquad c_*=X^2 k^3 d^4.
$$
As in §4 the inverse cross-wedge failure probability is at least
a constant times
$$
 \min\{m_*,c_*,(m_*c_*)^{1/3},m_*^{5/11}c_*^{2/11}\}
          \gg B_0 d^{5/2}.
$$
Here $28/11>5/2$ and $8/3>5/2$. Repeated $K$ and other
coincidences are included. Incidences on the fixed poles
themselves were already tested within either wedge. Independent
sampling therefore gives a witness of size $\gg B_0 d^{5/2}$
without changing any connector. This accounts for the first
two terms in (5).

**Layers.** Continue peeling from the current stable core,
doubling the integer threshold $s$ from $s_0$. Stop if the
current core is empty or $s\ge C r$ for a large fixed $C$.
The layer removed between $s$ and $2s$ has pair price
$A\ll sR$ by §5. It has a restoration pool in the core at
$s$ even if its own fibers are small. Consider a nonempty
layer of weight $n^2 d_s$ and write $z=R/s\gtrsim 1$. Use
$A=C' sR$ and the estimates in double separation §§3–5,
with $M=n^2 d_s/A$, $G\asymp\lambda/A$ and $D=\delta M^2/n^3$.
If $d_s z <1$, charge this layer $O(n^2/z)$ directly.
Otherwise all site and block hypotheses there apply since
$M\gtrsim n^2/R^2$, $G\gtrsim\lambda/R^2$ and $M\lesssim n^2$.

In the latter case the number of indices available before
restoration is at least a constant times
$$
 N_s=B_0 d_s^{5/2} z^2.
$$
Indeed the inverse contamination bound from the square is
$\gg \sqrt{M^5/(n^8 H G)}\asymp N_s$. The repeated-side
probabilities are $O(n^5/M^3+n^7/M^4)=O(1/N_s)$, by the
same estimates with $d$ replaced by $d_s z\ge1$ and
$N_s=B_0(d_s z)^{5/2}/\sqrt z$. If $N_s$ is bounded the
following numerical inequality holds automatically. Otherwise
apply (1) with the core at threshold $s$. Absence implies
$$
 N_s\ll r+r^{11/7}s^{-2/7},\qquad
 d_s\ll z^{-4/5}
       \left[(r/B_0)^{2/5}
            +(r^{11/7}s^{-2/7}/B_0)^{2/5}\right].              \tag{6}
$$
The powers of $s$ in the two terms are $4/5$ and $24/35$,
both positive. Sum geometrically up to $O(\min(R,r))$,
including the direct charges $O(n^2/z)$. If a core remains at
$s\ge C r$, use double separation on that core with the original
pair cap and restore greedily there. Its mass is
$O(n^2[1+(r/B_0)^{2/5}])$. This proves (5). In particular no
restored record needs to remain in its specific layer, but
every restored record is in the original test.

**Scales.** Inverting (5) for $Q_0=n^2 d$ with $d$ sufficiently
large and $N_0=B_0 d^{5/2}$ gives size at least
$$
    c\min\{N_0,\ \max(N_0^{7/11} R^{2/11},
                        N_0^{7/23} R^{14/23})\}.              \tag{7}
$$
The two powers agree at $N_0=R^{9/7}$. In particular for
$Q_0\gg w^6$ the size is at least a fixed multiple of
$$
 \min\{X^{1/4}k^{11/2},
       \ \max(X^{15/44}k^{81/22}, X^{63/92}k^{105/46})\}.
$$
All three expressions are $\gtrsim n^{1/36}$.
For the target put $r\asymp B_0 L^{15}$, where
$L=\max(1,\log\log n)$. Now $r=o(R^{7/8})$ since
$B_0/R^{7/8}\asymp X^{-5/8}k^{-3/8}$ decays by a fixed
power of $n$. Thus the third term in (5) is bounded by the
second, and absence implies $Q_0=O(n^2 L^6)$.
An unconditional exclusion of these witnesses is open.

## 7. When both orders can also have distinct anchor endpoints

Under the same assumptions, put $d=Q_0/n^2$ and $1\le d\ll k^2$.
There is a second, sometimes stronger, bound if **all** ordinary
points must be distinct. In §5 start the argument of (4) on the
whole test directly with $A=C R^2$. No connector erasure is
needed. We may use the two fixed blocks and the valid wedges
there as soon as the following scale is sufficiently large:
$$
                 h_1=\frac{n d^4}{R^6\lambda}
                       \asymp \frac{d^4}{X^3 k^4}.
$$
Indeed the denominator in (4) is $\gg\lambda h_1$.
Since $d\ll k^2$ and $X\gtrsim 1$, $h_1\lesssim Xk^4$.
Use the distinct-point sampling of §5, reducing its parameter
by an absolute factor if needed. This yields $\gg h_1$ joint
wedges **in the test**, with both separating orders and all
anchor endpoints distinct. Thus absence of such a family of
size $r\ge1$ implies
$$
          Q_0\ll n^2\max\{1,X^{3/4} k\, r^{1/4}\}.
$$
For $Q_0\gg w^6$ the forced size is of order at least
$k^4/X^3$ when that ratio grows. This argument gives no
diverging size when $X\gtrsim k^{4/3}$. In particular the
repeated marks allowed in (5) cannot simply be declared distinct.

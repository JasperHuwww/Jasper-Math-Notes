# Actual crossed roots in one block with distinct anchors

This combines [the reverse moment](quadrangle-reverse-moment.md)
and [signed poles](quadrangle-signed-poles.md). The collaborator
proposed clipping actual crossing mass on boxes and selecting
a long direction in a block. Here we use a direct cap on physical
gaps and a second cap indexed by block and partner site. A test
in the six-copy expansion pays for the latter. The private-point
bounds below give larger joint families. No stronger cutting
preprint is needed.

## 1. Statement

In the original excess regime choose the fixed constants as in
the reverse moment proof. There is a pole $P$ and a block of
at most $c k^4$ consecutive original gap positions on it with
$\gg k^4$ different anchor gaps supporting **actual crossed**
original certified roots. Each crosses the opposite gap once
transversely in its open interior. The other intersection of the
two poles is outside the block, at cyclic distance $\gg k^4$
on $P$ from its anchor. Order the sites on the block. Each
opposite circle separates all earlier from all later sites,
in one common direction.

One can require the entire family of size $\gg k^4$ to have
all its ordinary marks distinct, all supports distinct except
for $P$, and the exact union of prescribed incidences on every
recorded point and support, including **both** sites per record.
This holds for all $k\to\infty$. The collaborator supplied
the initial multiplicity split and the observation that the
off-pole mark charge can sum over a whole block at once.

These are results on the original quadrangles themselves. No
claim is made about marks or circles external to the union.
For example a site not among the recorded ordinary points need
not be unmarked on the full input.

## 2. Robust crossing mass [PROOF]

Keep the prepared pool and a fixed strip with $\gg I$ good-column
ends as in [reverse moment §2](quadrangle-reverse-moment.md).
Use the price condition (3) there on both paths of each paying
rectangle. In particular $U/W_{ab}\ll g_a g_b$. Delete supports
containing at least three points of full concurrence degree
$\ge n^{17/25}$. There are $O(n^{8/25})$ such points by
[signed poles (2)](quadrangle-signed-poles.md), hence at most
$O(n^{24/25})$ deleted circles by uniqueness, costing $o(I)$
incidences by the full incidence bound.

Split endpoint pairs by strip multiplicity at $k^4$, keeping
one side carrying at least half the good ends. Write $F=k^4$
on the large side and $F=k$ on the small side. In every
restriction retaining half the chosen ends, repeat the proof
of the reverse moment with floor $\xi_0 F$ on the six lists.
On the large side there are $O(I/k^4)$ initial pairs, hence
deleting pairs below that floor after the sign selection and
row coloring costs $O(\xi_0 I)$. On the small side the proof
is unchanged. Choose constants uniformly for these fractions.

In particular crossing weight $\ge c_0 w^6/X$ is forced
in every such restriction. The same lower bound with a smaller $c_0$ holds under these
additional tests:

* Both intersections of the crossing supports must avoid each
  connector of the record.
* At every physical gap independently specify at most $\delta F$
  forbidden site locations. Neither intersection may be forbidden
  at either crossing gap. Take $\delta$ sufficiently small depending
  only on the fixed density and floor.

In the expansion of the six lists, before choosing which of the
two rectangles pays, enforce these tests on either candidate
opposite pair when transverse. For the first test fix the poles.
Each site excludes at most one connector through its assigned
endpoints, since the four ordinary mark tests put both sites off
the endpoints. For the second fix the pole with the list. Its
opposite endpoints are off that pole, so each forbidden site
costs at most one choice through them. These estimates count
losses from the full product, also paying the original failures
in that product. They cost $O((1+\delta F)/(\xi_0 F))$ relative
to the noncyclic part of the expansion. Thus (4) and the sign
argument of the reverse moment proof persist. This works even
when the lists are chosen after seeing the entire strip.

Always forbid the at most two extreme sites on each pole
from the first deletion. This fits the lists for large $k$,
reserving half of their budget for the next step.

## 3. Capacities and one block [PROOF]

Put $H_0=\lambda/X=X^5 k^9$, $\lambda=w^2 k$, and
$B=\lfloor b_0 k^4\rfloor$ with small fixed $b_0\in(0,1)$.
Before any clipping partition every circle into consecutive
blocks of at most $\lfloor B/4\rfloor$ original positions,
using $O(n+I/B)$ blocks in total. Give a crossed record its
particular opposite crossing and first and second sites $z,z'$.
Consider the resulting records with the connector and extreme
site tests of §2. Use one designation per actual crossing pair
of gaps in a root, allowing only bounded multiplicity. Greedily
take fractional weights up to $c_1 w^6/X$ subject to
$$
 \begin{array}{ll}
 H_0 &\text{per physical gap in any role},\\
 C H_0 &\text{per (pole, block of its crossing gap,
                              partner site }z'\text{), large side only}.
 \end{array}                                                 \tag{1}
$$
Charge the second capacity on **each** crossing pole when used.
Each block has at most $k^4/C$ saturated sites by the first
bound. For $C$ large this fits $\delta F/2$ on the large side.
If the target fails, delete all saturated gaps. These are at
most $4c_1 I$ since $I H_0=w^6/X$. For each remaining gap
forbid its block's saturated sites when applicable. Every
residual admissible record avoiding those lists has been taken
fully, contrary to §2 when $c_1$ is small. This is a finite
greedy argument. Only the selected submeasure is clipped.

At a fixed pair of crossing supports the price is $O(R^2)$
since the intersection fixes the crossing gaps. On the small
side this improves to $O(r^2)$ for $r=\min(R,\lceil k^4\rceil)$.
On that side discard all records having either site of full
degree above $D_*=n^{2/3}w^{-5/6}=X^{7/2}k^4$. Summing degree
squares dyadically from $D_*$ to $n^{17/25}$ by the rich-point
bound costs
$$
 O\left(r^2(n^{42/25}+n^2/D_*+n^{9/5}/D_*^{1/5})\right).
$$
The ratio to $w^6/X$ is
$$
 O\left(\min(1,k^6/X^2)
      (X^{3/25} k^{-88/25}+X^{-1/2}k^{-4}+X^{1/2}k^{-3})\right)
   =o(1).
$$
Indeed the increasing powers attain their maxima after multiplication
at $X=k^3$. For each fixed pole and site the other pole now has
at most $D_*$ choices, giving total price
$O(D_*r^2)\ll H_0$ since
$D_*r^2/H_0\ll\min(1,k^6/X^2)X^{1/2}k^{-3}$.
This supplies the same partner-site bound on the small side
without imposing any large lists of exclusions there.

On either side
[near lenses §1](quadrangle-near-lenses.md) with $A=O(R^2)$
and $H=H_0$ charges records near on both poles at most
$$
 O(n^{3/2}R\sqrt{B H_0})=O(\sqrt{b_0}\,w^6/X).
$$
Choose $b_0$ small after $c_1$. Assign the rest to a pole
where $z'$ is farther than $B$ positions from the anchor.
Keep a common role and orientation of the transverse passage,
losing bounded factors. Since $w=X^3 k^4\gg k^4$ the number
of blocks is $O(I/k^4)$. Some block carries
$$
                         M\gg k^4 H_0.                       \tag{2}
$$
It therefore has $\gg k^4$ anchor gaps. Every $z'$ lies outside
the block, giving the side separation directly. One can pick
one record on each gap before making any joint-incidence tests.

## 4. Independent draws in the block [PROOF]

Sample by weights in (2). The anchor endpoints and first site
have atoms $O(k^{-4})$ by the physical cap. The partner site
has the same bound by the second capacity or the small-side
estimate. A private support has atom $O(wR/M)=O(1/(Xk^8))$
by the adjacent charge in [signed poles §4](quadrangle-signed-poles.md).

At a specified off-pole mark $x$, sum over all physical opposite
copies through $x$ with this endpoint. For each such copy
the two crossings of its support with $P$ determine at most
two anchor gaps on $P$ over the **entire block**. After fixing
these two copies we pay at most $O(g_x R^2)$: there are at most
$R$ choices per connector and the weight is
$O(g_a g_b g_p g_q)$ by §2. Since $g_xD_x\le w$, the atom
of either off-pole mark is at most
$$
              O(wR^2/M)=O(k^{-7}).                           \tag{3}
$$
There is no factor for the number of anchor positions.

For two independent draws an on-pole point against a private
circle costs at most twice its maximal atom. For an off-pole
point versus a private circle use the incidence sampling in
signed poles §4 with reciprocal atom bounds
$m_0\asymp k^7,c_0\asymp k^8$. Its cost is
$$
 O(m_0^{-5/11}c_0^{-2/11}+(m_0 c_0)^{-1/3}+1/m_0+1/c_0)
       =O(k^{-51/11})=o(k^{-4}).                             \tag{4}
$$
Coincidences are also $O(k^{-4})$ by the atom bounds.
Sample a small multiple of $k^4$ records and delete one per
conflict in an outcome with at most half that many conflicts.
This gives the full joint conclusion. The sampled records
are original certified choices without any subsequent change
of supports.

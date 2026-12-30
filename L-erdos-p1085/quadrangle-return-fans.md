# Two successive crossings with a common terminal circle

The independent collaborator suggested branching paths,
finding coincident endpoints and thinning by common cores.
Here **two** attachments suffice, using one fixed physical
starting gap, many possible departures along the newly opened
list and the full four-factor load. We count the two steps
with their product weight. There is no assumption of
independence between the choices. We get a common terminal
circle and a simultaneous induced family with all crossing
sites distinct. The terminal gap may vary.

## 1. Statement

Use [recursive windows §§1–7](quadrangle-recursive-windows.md)
at $j=1$, $m=2$, with $\eta=1/100$ and fixed $L$ in §6.
On roots of original certified weight $\gg w^6$ choose a
permitted fresh crossing anchor $h$ on a root circle $C$.
The two steps are as follows.

* Cross $h$ with a gap on a new circle $G$ in the first
  attached quadrangle.
* On the original list of $G$ take a fresh crossing anchor
  in an interval of $\lfloor N_G/4\rfloor$ positions, where
  $N_G$ is its list length. Cross it with a gap on a new
  terminal circle $F$ in the second attached quadrangle.
  The interval can be specified separately after each
  first attachment, for example centered halfway around
  the list from its entering position.

There is some **single** $F$ supporting the following family.

1. At least $\gg k^4$ such two-step histories at this fixed
   $h,F$ have pairwise disjoint sets of the five other new
   supports (the middle circle $G$ and the four connectors).
   All their recorded crossing sites are different. Each
   history individually has the induced incidences of
   recursive windows.
2. On a subfamily of size $\gg k^{2/7}$, the **union**
   of all the geometric incidences on the recorded objects
   is exactly the union of the prescribed ones. All crossing
   sites have degree exactly two. Some of the six new
   ordinary marks of a history may be common to the subfamily.
   All remaining new marks are private to one history.

This is a repeated pair of outer supports with distinct
intervening supports. It is not a family of events crossing
directly between $C$ and $F$.

## 2. Capping the actual site degrees [PROOF]

In the depth-one constructions erase before any ordered
tests all events with crossing at a point of full support
degree at least
$$
                 T=C_T (R/k)^2
$$
for a sufficiently large fixed $C_T$. Degrees here count
all original supports through that point. Recall that points
of degree $\ge n^{2/5}$ have already been excluded from
open gaps in the preparation of ordered depth. At a fixed
point and ordered pair of crossing supports the two crossing
gaps are determined up to orientation. The connectors have
at most $R^2$ choices. By the rich-point summation of
[location fans §2](quadrangle-location-fans.md), the loss is
$$
 O(R^2(n^{7/5}+n^2/T+n^{9/5}T^{-1/5}))
        \ll R^2 n^2/T = w^6 O(1/C_T).
$$
Indeed $T\ll n^{2/9}=o(n^{1/4})$ and $R/k\gg1$.
This charge is in the weights $g$, and dominates that
in the smaller local weights. At $j=1$ the initial mass
on any common failed restriction in recursive windows §7
is at least a fixed positive multiple of $w^6$. Thus one
can make this extra charge arbitrarily small for that
argument. Test both crossing and completing families with
this initial erasure. The original root recount uses no
such restriction on the root.

## 3. Product count at fixed outer supports [PROOF]

Fix the original root and $h$. In each step take all
admissible outcomes of the prescribed crossing request.
Use the weight $g_a g_p g_b g_q$ of its four marks and
multiply the two event weights. Use one copy of each
ordered choice. The first request offers $\gg\lambda$
weight, where $\lambda=w^2 k$. For every such outcome
the second step has $\gg w$ choices of actual anchors
because $N_G\ge\epsilon_2 w$ and §6 applies on the live
opposite list by §7. At each anchor it has $\gg\lambda$
weight. Summing and grouping by $F$, at least one $F$
therefore carries product weight
$$
       Z_{hF}\gg w\lambda^2/n=w^2 k^3.                \tag{1}
$$
This sum is over geometric choices, with no additional
multiplicity for certificates of the choices.

At fixed $h,F,G$ the two pairs of crossing supports
$C,G$ and $G,F$ specify both crossing locations up to
at most two choices each. The four physical crossing gaps
are then specified up to orientation by disjoint interiors.
In particular the number of choices of the second anchor
no longer carries a list-length factor. Thus at fixed
$h,F$ the price of a prescribed $G$ is $O(R^4)$.

A prescribed first connector costs $O(wR)$ at $h$ in
the first step by [long windows §6](quadrangle-long-windows.md).
For every such outcome the second step costs $O(R^2)$
since $G,F$ are now fixed. Thus this connector costs
$O(w R^3)$ overall. For a prescribed second connector
$D$, the circles $F,D$ have at most two common marks.
The second terminal gap on $F$ has an endpoint there
and hence at most four possibilities up to orientation.
Run the same fixed-connector bound on the second event
anchored at that gap, with $D$ prescribed. Its cost is
$O(wR)$. Once that event is given, $G$ is fixed, so the
first event costs $O(R^2)$. This proves the same bound
for any of the four connector roles. It is legitimate to
forget the history tests in these upper bounds.

A prescribed first site determines at most $T$ choices
of $G$ through the site. So does a prescribed second site.
Both charges are at most $O(TR^4)$. From $w\asymp R^3 k$,
the ratios to the lower bound (1) are
$$
 \frac{wR^3}{w^2 k^3}\ll k^{-4},\qquad
 \frac{R^4}{w^2 k^3}\ll R^{-2}k^{-5},\qquad
 \frac{T R^4}{w^2 k^3}\ll k^{-7}.                     \tag{2}
$$
In particular the total product weight uses
$\gg R^2 k^5$ distinct middle circles, and separately
one can select $\gg k^7$ histories with both sites fresh.
Greedily choose a history and remove all histories sharing
any of its five private supports or either of its two sites,
in any roles. The first assertion follows from (2).

## 4. Simultaneous incidences [PROOF]

Each history chosen in §3 has six ordinary new marks beyond
the common root and the two endpoints of $h$. They consist
of two endpoints on entering $G$, two on departing $G$,
and two on $F$. All six are distinct within one history.
An ordinary mark in one history cannot equal the crossing
site of another. The sites are in interiors of uncut gaps
and all original marks on those interiors are in the same
part. They were excluded in [ordered depth §4](quadrangle-ordered-depth.md).

For $H$ histories there is a subfamily of $\gg H^{1/7}$
whose sets of six new marks have a common intersection
and disjoint remainders. Indeed if one set occurs at least
$H^{1/7}$ times, take its repetitions. Otherwise use at
least $H^{6/7}$ distinct sets. For distinct $d$-sets
more than $d!(s-1)^d$ sets suffice to force $s$ with a
common core and pairwise disjoint remainders. To see it
take a maximal disjoint family. If it has fewer than
$s$ members, some point of its union lies in at least
a $1/(d(s-1))$ fraction of the sets. Delete that point
from these sets and apply induction, starting with
singletons. This proves the asserted bound at $d=6$.
If necessary keep a fixed positive fraction to agree on
the positions of the common marks in the two steps.

Call the remaining number $l$. The root, $h$, $F$, and
the common marks belong to every history. Their incidences
with every object are already correct by the individual
histories. All other objects are private, including both
sites. There are $O(l)$ private points and $O(l)$ private
circles. The total number of incidences between them
is $O(l^{3/2})$: if $d_x$ counts the circles through a
point, then $\sum d_x(d_x-1)=O(l^2)$ by pair intersections,
and apply Cauchy. Join histories if a private point of one
lies on a private support of the other. The graph has
$O(l^{3/2})$ edges. In a random ordering keep vertices
earlier than all their neighbors. The expected number
$\sum_v 1/(1+\deg v)$ is $\gg\sqrt l$ by Cauchy.
The resulting independent set proves assertion 2, since
$H\gg k^4$. Each shared ordinary mark has precisely the
union of its individually prescribed incidences. No extra
common site remains.


## 5. A joint family of order $k$ [PROOF]

One can get **$\gg k$ simultaneous two-step histories**
if the connector choices may be renewed. Here we retain
the exact same ordinary points, crossing gaps and locations
on $C,G,F$ for each selected history. Each new event still
belongs to the final family for its role. We do not require
that its new connectors pass tests previously imposed on an
individual history. The geometric incidence relation on the
union after replacement is exactly prescribed, with every
crossing site of degree two. Two ingredients are a sharper
common-core selection and the collaborator's suggestion
of rechoosing supports using the last-position test.

Use $j=1$ and $m=\lfloor c_0 k\rfloor$ instead of $m=2$
in §§1–3. The second anchor interval is still of length
$\lfloor N_G/4\rfloor$ and all estimates there are unchanged.
Take $H\gg k^7$ histories with both sites fresh by (2).
Their middle supports can also be taken distinct, since
one $G$ costs $O(R^4)\le O(TR^4)$. Forget the four
connector supports provisionally. All other supports apart
from $G$ are common. The new sites are private, and as in
§4 never coincide with ordinary marks.

**Sharper extraction.** Obtain $l\gg H^{1/4}$ histories
in which the ordinary marks beyond the common starting data
are common to all or private. Each history has four distinct
new marks on $G$ and two on the fixed $F$. Its four on $G$
are off $F$ by the induced construction. Keep core assignments
fixed by position. Seek $s=\lfloor c H^{1/4}\rfloor$ histories
with disjoint remaining marks. If a maximal such family has
fewer than $s$ members, its at most $6s$ remaining marks
hit every remaining nonempty set. Some one of these marks
in some one position is common to at least a $1/(36s)$
fraction. Restrict to those histories and add the mark
to the core. If it is on $F$, fix both $F$ marks immediately,
losing a factor of at most two since the gap on $F$ is
incident to the first mark on its original list. If it is
on $G$, after two such marks have been fixed no other mark
on a middle support can be shared by two histories, since
their distinct middle circles already have two common
points. Thus at most three such restrictions are needed.
After three there are still at least $H/(72s)^3\ge s$
histories for small $c$, and their remaining marks are
pairwise disjoint. This proves the claimed extraction.
All private sites are retained. Empty remaining sets, if
present, can simply be included in the maximal disjoint
family.

**No extraneous incidences.** Apply the graph argument
of §4 with just the middle circles as private supports.
For $O(l)$ distinct points and $l$ circles the full
[JJMT Corollary 1.12](https://arxiv.org/pdf/2411.07188#page=4)
gives $O(l^{15/11})$ incidences. Thus the independent
subfamily has size
$$
                 \gg l^{7/11}\gg k^{49/44}.
$$
Retain $s_0=\lfloor c' m\rfloor$ of them for a sufficiently
small absolute $c'>0$. This is where the strict inequality
$49/44>1$ is used. At this stage the root, fixed anchor
points, terminal support, middle supports, all ordinary
marks and all sites have exactly their required incidences.

**Restoring the connectors.** For each of the $2s_0$
events keep its two crossing supports and all four marks.
In the final crossing family at level one, each of the
other two positions has more than $m$ choices given the
other three physical copies, by the ordered erasure with
$J=m$. Rechoose one connector at a time, keeping the previous
replacement fixed when choosing the second. The first
replacement stays in the family, so the second test is
still valid. At each choice exclude every fixed circle
and every connector already restored. Exclude passage
through every recorded ordinary mark or site other than
the two prescribed endpoints. Each such point excludes
at most one circle through the endpoints. There are only
$O(1+s_0)<m$ exclusions for small $c'$ and large $k$.
A possible collision with an as yet unrestored connector
of another event is harmless since that connector will be
replaced too. The two fixed crossing copies still specify
the very same site. The gap positions on all middle circles
are unchanged. This restores all four private supports
per history, proves the joint assertion, and keeps each
individual rectangle noncyclic with rank four. No claim
of full rank on a matrix of all these circles is needed.

After this extraction there are at most two shared new
marks on the middle circles. On $F$ one may have either
a common terminal gap or endpoint-disjoint terminal gaps.
Every first site on the one physical gap $h$ is distinct.
Every second site on $F$ is distinct. The orders of those
two sets of sites are still unrestricted.


## 6. Disjoint marks when both outer gaps can vary [PROOF]

There is a complementary conclusion with a stronger joint
count. As suggested by the collaborator, vary the **first**
anchor as well. Choose any one macroscopic interval of
length $\lfloor N_C/4\rfloor$ on a prescribed initial root
circle $C$, and the second intervals as before. There is
a common $F$ and a family of $\gg k^{28/11}$ histories
in which the only common objects are the initial root
configuration and the terminal support $F$. All the added
ordinary marks, the sites and the five other new supports
per history are pairwise disjoint across histories. The
geometric incidences on the union are exactly prescribed.
No support needs to be reselected. In particular there
are distinct gaps used on both outer circles, in their
actual cyclic orders. This version works at $m=2$.

Indeed there are $\gg w$ choices of first anchor $h$.
The product averaging now gives one $F$ with
$$
                     Z_{CF}\gg w^3 k^3.                     \tag{3}
$$
At fixed $C,F,G$ the two sites again determine both pairs
of crossing gaps up to bounded choices. Thus a fixed $G$
costs $O(R^4)$, and a fixed site costs $O(TR^4)$.
A fixed connector on either step costs $O(wR^3)$ as in
§3: a first connector meets the fixed $C$ in at most two
possible endpoints, just as a second connector meets $F$.

For a prescribed new mark $x$ on $C$ there are only two
incident original positions there. For either such $h=ap$,
the first event has weight at most $O(w^2R)$ by summing
the two incident connector copies against $g_a,g_p$ and
using at most $R$ opposite completions. Given this event
$G$ is fixed, so the second costs $O(R^2)$. This gives
$O(w^2 R^3)$ for $x$. The bound for a prescribed mark
on $F$ follows by reversing the two events, dropping order
and history restrictions. Finally a prescribed ordinary
mark $x$ on $G$, on either the incoming or the outgoing
gap, allows at most $d_x$ choices for $G$ since that gap
is prepared. Retaining $g_x$ gives a bound
$O(g_xd_x R^4)=O(wR^4)$.

Every one of these prices divided by (3) is $O(k^{-4})$.
For the outer marks this is $R^3/(wk^3)$, while the
middle marks cost at most an additional factor $R/w$.
By greedy removal we can keep $\gg k^4$ histories with
all private objects disjoint. The incidence argument
using JJMT in §5 on all their private circles and points
keeps $\gg (k^4)^{7/11}=k^{28/11}$ mutually induced
histories. This proves the assertion. The count is only
on the selected family of histories. It does not bound
how often two outer circles can appear in the full problem.

In particular cut the two cyclic lists anywhere and read
the histories by increasing initial gap index. The terminal
indices are distinct. Some $\gg k^{14/11}$ histories are
monotone in both lists, reversing one orientation if needed.
Indeed the lengths of the longest increasing and decreasing
subsequences ending at each entry give distinct ordered
pairs. The same argument applies to the two lists of
crossing sites in §5 at a fixed initial gap, with a bound
$\gg\sqrt k$. These are relative orders, with no angular
separation asserted.


## 7. Sharp extraction in the varying-anchor version [PROOF]

The collaborator improved §6 to $\gg k^4$ **joint** histories,
hence $\gg k^2$ in monotone order, by sampling from the
product weights before any greedy thinning. We include the
proof since the point and support distributions are different.

Normalize the weights in (3) at the chosen $C,F$ to a
probability law on histories. By §6, for each fixed role
the following bounds hold on the largest atom.

* An ordinary mark on either outer support has probability
  $O(k^{-4})$.
* Any of the four marks on the middle circle and either
  site have probability $O(wR^4/Z_{CF})=O(k^{-7})$ since
  $T\ll w$, $w\asymp R^3k$ and $R\gg k$.
* A private support has probability
  $O(wR^3/Z_{CF})=O(k^{-8})$, since $w\gg k^4$.

Draw two histories independently. Coincidences among the
private points or among the private supports have probability
$O(k^{-4})$ by conditioning on the first choice and summing
over the boundedly many roles. For an ordinary point on an
outer circle and a private support from the other draw,
there are only two possible intersection points given the
private support, so incidence costs $O(k^{-4})$ as well.

For one of the other points and a private support in the
opposite history let their marginals be $p_x,q_D$.
Take $M=c k^7$ with a small fixed $c$. Independently retain
points with probabilities $Mp_x$ and supports with
probabilities $Mq_D$. Both sample sizes have mean $M$ and
second moment at most $M+M^2$. If $N$ is their sum, the
expected full incidence count is at most
$O(\mathbb E N^{15/11})=O(M^{15/11})$ by JJMT and the
second moment. It is also
$M^2\sum_{x\in D}p_xq_D$, so the probability of this
incidence is $O(M^{-7/11})=O(k^{-49/11})$.
The union of all forbidden pair events has probability
$O(k^{-4})$. With $\lfloor c' k^4\rfloor$ independent
draws the expected number of forbidden pairs is less than
half the sample size for small fixed $c'$. Delete one
member of each forbidden pair in a good outcome. This
retains the claimed joint family without changing any
choices in the histories. Use the subsequence argument
of §6 for its order conclusion.


## 8. Four common initial circles and many common terminal circles [PROOF]

The collaborator gave the following global use of §7.
Keep only the two-step histories, including all their
points and supports. Omit the initial certifying root
apart from its starting support $C$. There are four
distinct initial circles and $\gg k^4$ distinct terminal
circles disjoint from these, with a history on every
initial-terminal pair. All private objects across the
histories are disjoint and the full incidence relation on
the union consists exactly of the prescribed ones. Thus
the indexing graph is $K_{4,t}$, $t\gg k^4$. Its edges
stand for two successive crossings, not single incidences.

By the original root load bound there are $\gg I$ actual
starting gaps available on retained roots. There are thus
$N_0\gg I/N_*\gg n(k/R)^{1/3}$ possible initial circles.
Choose one certifying root for each. Let $Z_1$ be the
first-event load over the specified interval on $C$.
The counts of §6 give
$$
   Z_1\gg w\lambda,\qquad
   \sum_F Z_{CF}\gg Z_1 w\lambda,\qquad
   Z_{CF}\ll Z_1 R^2.
$$
The last inequality fixes $G,F$ for the second step.
Thus for each $C$ at least $\gg d=w\lambda/R^2=n(k/R)^2$
distinct $F$ have
$Z_{CF}\gg Z_1 w\lambda/n\gg w^3 k^3$. Keep these pairs
and their separate laws of §7. By randomly assigning roles
to the supports, keep disjoint initial and terminal classes
with $\gg N_0d$ pairs. Discard terminal circles of degree
below a small constant times $N_0d/n$, preserving this
order of magnitude. All remaining degrees satisfy
$$
        D_F\gg n(k/R)^{7/3}\gg k^{11}
$$
using $n\asymp R^9k^2$ and $R\gg k$.

For each pair call an external support exceptional if the
probability of any middle mark or either site lying on it
exceeds $k^{-4}$. There are $O(k^7)$ exceptional supports.
Indeed a uniform choice among $\lceil k^7\rceil$ of them
would give expected incidence probability $O(k^{-49/11})$
by the sampling argument of §7 and a union bound, a
contradiction. An outer mark costs $O(k^{-4})$ against
any circle distinct from its own by pair intersections.

At each $F$ all but $O(D_F^3 k^7)$ ordered quadruples of
distinct neighboring initial circles avoid an exceptional
initial circle for the law on any of the other three edges.
Sum the remaining quadruples over $F$ and use convexity
with at most $n$ terminal circles. Dividing by $N_0^4$
gives a fixed ordered quadruple having
$$
                  \gg n(d/n)^4=n(k/R)^8\gg k^{11}
$$
common nonexceptional terminal circles.

Draw $\lfloor c k^4\rfloor$ columns independently and
uniformly from this common set. For each column draw four
histories independently conditional on that terminal.
Within the column the probability of a conflict is
$O(k^{-4})$ by §7 for private objects and by the
nonexceptional condition for incidences with other initial
circles. The same holds between two columns. For the latter
include identical terminal circles, with probability
$O(k^{-11})$. The other terminal is independent of the
first history with atom size $O(k^{-11})$, so again the
middle marks and sites use the sampling estimate, and
outer marks on distinct poles use two intersections after
conditioning on the poles. Coincidences between a private
support and another pole cost $O(k^{-8})$ by §7.
The incidences with the intended shared circles are already
correct in the individual histories. Thus the expected
number of faulty columns plus conflicting pairs of columns
is below half the sample size for small fixed $c$ and large
$k$. Deleting one column for each such fault gives the
joint configuration.

One can also arrange **a common order** on the four initial
lists in a subfamily of $\gg k^{1/2}$ columns. The
departure gaps on each initial circle have distinct endpoints.
Order the columns by the first list, and apply the monotone
subsequence argument successively on the three other lists.
Each may be read in its own orientation. If desired, first
keep a fixed positive fraction of columns agreeing on the
order of the four terminal gaps on their terminal lists,
using a cut on each list. This discrete order condition
says nothing about absolute arc lengths or other intersections.

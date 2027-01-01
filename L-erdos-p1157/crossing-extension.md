# Keeping the entire input as the only uncontrolled projection

[PROOF, provisional hand proof] A separate reduction from [crossing seventeen](crossing-seventeen.md). This one uses all the original entries on the same three parts, adds any fixed number of fresh columns, and preserves each witness. It yields just **one** hidden projection. The price is a constant-factor order enlargement. The degree estimate and the avoidance argument below are self-contained.

## 1. Statement

Let $M$ be any partial Latin table on three $n$-sets. Fix $b\ge1$ and put $N=128bn$. Append to every entry $e$ a vector $t(e)$ of $b$ names, one in each of $b$ new parts of size $N$. Regard the result as a $(3+b)$-partite family $\mathcal B$ of $|M|$ records. The following choices can be made simultaneously.

* The records are linear. For **every** four distinct records the sum of their sizes minus their span is at most five, except on the original Pasches of $M$, where the difference is six and comes entirely from the original entries.
* On every projection to three parts other than the original three, padding the old parts to size $N$ with isolated points, every partial subtable satisfies at all pivots
$$
          \mathbb E_s b_\square(g\overline{f_s})
                \le (6/5)^4\min(b_\square(f),b_\square(g))+o(1).   \tag{1}
$$
Here $b_\square$ is the alternating box fourth power and $f_s$ is the matching move. This gives hereditary (H). There is simultaneous one-sided comparison with cap $6/5$ for the catalogues of [crossing integrals §§1–4](crossing-integrals.md).
* More generally for any $\exp(o(n^2))$ prescribed functions $\phi:M\times[N]^b\to[0,1]$ one may impose
$$
       \sum_{e\in M}\phi(e,t(e))
            \le (6/5)\sum_{e\in M}\mathbb E_{t\in[N]^b}\phi(e,t)
                       +o(n^2)                                    \tag{2}
$$
uniformly. The same choice works for all the requested projections.

In particular in each new column the four names on **every** original four-set on at most seven points are distinct. All such witnesses survive on the original projection. There are no Pasches in any of the other projections. We do not exclude new four-record systems of deficit five.

For $b=1$ the result gives an equivalent BES problem on a four-partite linear family. Demand that four records always span at least eleven vertices and that the three projections containing the last column satisfy (1). Must the original projection contain a four-set on seven vertices at positive density? It suffices to answer this question affirmatively. Indeed any free sequence gives these hypotheses at density at least its original density divided by $128^2$. The converse follows by applying BES on the original projection, where a Pasch would leave span at most ten in the four parts. For $b=3$ there are **nineteen** controlled projections and the lower bound on the four-record span for a free input is 19.

## 2. Bad events

Start with independent uniform vectors $t(e)$. The variables of an event are indexed by original entries. Include a bad event for each pair which would violate linearity. For a fixed $e$ the sum of their probabilities is bounded by
$$
                       3z+z^2/2,\qquad z=bn/N=1/128.              \tag{3}
$$
There are at most $3n$ other entries sharing a vertex and at most $n^2$ disjoint ones. The first kind requires one equality among $b$ fresh coordinates, the second at least two.

Once linearity holds, four records have total deficit at most six as in [crossing seventeen §3](crossing-seventeen.md), with equality just for six distinct pairwise intersections. The old intersections must already be distinct. For each unordered quadruple with distinct old intersections, let $G$ on its four entries have the $t$ pairs that meet in an old vertex as edges. Exclude only the case $t=6$ from further tests. In that case the four entries already form a Pasch, and linearity prevents any extra coincidence.

For $t<6$ forbid completion of the other $6-t$ edges by fresh equalities in a way that uses distinct intersections. Each fixed assignment of fresh coordinates to these edges is either impossible or prescribes disjoint pairs of equalities within each coordinate. Its probability is bounded by $N^{-(6-t)}$. The probability of the event on this quadruple is therefore at most $(b/N)^{6-t}$. The event may be defined as the union over proper edge colourings of the missing graph by fresh coordinates of the specified equalities. Accidental further equalities do not matter.

## 3. Counting through a specified entry

On four labelled positions specify the graph $G$ and colour each of its edges by the old coordinate of intersection. The colouring must be proper. With the entry at position 1 fixed, the number of placements is at most
$$
                               n^{6-t}.                            \tag{4}
$$
Indeed in a noncomplete graph on four vertices some vertex other than 1 has degree at most two, by using a missing pair. Remove such a vertex, then continue removing vertices of degree at most two other than 1. Reinsert in reverse order. A vertex inserted with $i$ neighbours already placed has at most $n^{2-i}$ choices, since its prescribed coordinates are distinct by properness and $M$ is partial Latin. Every edge is charged once. This is the reason for excepting the complete graph.

The counts of labelled properly three-edge-coloured subgraphs of $K_4$ at $t=0,\ldots,5$ are
$$
                          1,\ 18,\ 99,\ 192,\ 126,\ 36 .
$$
For two edges there are twelve adjacent and three disjoint choices. At three edges there are four stars, four triangles and twelve paths. At four edges there are three cycles and twelve triangles with a pendant edge, with respectively 18 and 6 colourings. At five edges each deleted edge allows six colourings, by first colouring the triangle. Divide by $3!$ in counting unordered quadruples through the given entry. Thus the sum of probabilities of **all** bad events involving one variable is at most
$$
        s=3z+z^2/2+
          (z^6+18z^5+99z^4+192z^3+126z^2+36z)/6<.072 .             \tag{5}
$$

## 4. Conditioning without losing the comparison

Give each bad event $A$ price $x_A=2\Pr(A)$. The sum of prices through any variable is at most $2s$. Events are neighbours if their variable sets meet. The product of $1-x$ over the neighbours of any event is at least $(1-2s)^4>1/2$, by grouping through its at most four variables and bounding each product by one minus the sum. Thus the local lemma applies.

For completeness, conditional on avoiding any sublist of other bad events, the probability of $A$ is at most $x_A$. Induct on the sublist length, first conditioning on avoidance of nonneighbours, which leaves $\Pr(A)$ unchanged. Forbidding the remaining neighbours costs the reciprocal product of their $1-x$ bounds by the chain rule and the induction hypothesis. This also proves positivity of the conditioning events. Write $\mathcal G$ for avoidance of the entire list.

For any nonnegative function $H$ of a set $U$ of variables the same argument gives
$$
              \mathbb E(H\mid\mathcal G)
                  \le (1-2s)^{-|U|}\mathbb E H
                  \le (6/5)^{|U|}\mathbb E H .                    \tag{6}
$$
Indeed first condition on all events disjoint from $U$ being avoided, and then discard the remaining avoidance indicators in the numerator. The bound in the denominator is a product over at most $|U|$ lists of events. No independence of the variables after conditioning is claimed.

For $0\le\phi\le1$ let $T$ be the sum on the left of (2) and $m$ the unconditioned mean. For $\theta>0$ expand $\prod_e(1+(\exp(\theta\phi_e)-1))$ with $\phi_e=\phi(e,t(e))$. Every term is nonnegative. By (6), independence before conditioning and convexity on $[0,1]$,
$$
            \mathbb E(\exp(\theta T)\mid\mathcal G)
                     \le \exp\big((6/5)(e^\theta-1)m\big).
$$
Since $m\le n^2$, at every fixed $\eta>0$ a sufficiently small fixed $\theta$ gives failure probability $\exp(-c_\eta n^2)$ for (2) with tolerance $\eta n^2$. This gives the simultaneous claim by a union bound and a slow diagonal.

## 5. The visible types and recovery

For a fixed triple on a projection with $i=1,2,3$ fresh coordinates, the number of compatible old entries is at most $n^{i-1}$ by linearity. Thus the unconditioned expected multiplicity is at most $n^{i-1}/N^i\le1/N$. Pull its nonnegative tests back to (2) and normalize by $N^2$. Obtain one-sided comparison with the constant $6/5$, hence (1) by [crossing seventeen §5](crossing-seventeen.md). A Pasch on a visible projection would force six pairwise intersections on four records including some in a fresh coordinate, contrary to §§2–4.

If four original entries span at most seven vertices they already have deficit at least five. A repeated name in any appended column raises the deficit by at least one, contrary to §1. If all six old intersections are present, every pair already meets, so linearity gives this conclusion directly.

At $b=3$ call the old coordinates $x,y,c$ and the new ones $a,b',z$. Group them into the pairs $(x,a),(y,b'),(z,c)$ as in [crossing seventeen §6](crossing-seventeen.md). The four even triples form a partial table satisfying (1) with constant $(12/5)^4$ at order $2N$, by pulling back the tests of the combined board. Every entry lies in a unique Pasch since a second Pasch would have to be across four records on visible triples. Switch every Pasch and keep just the type $xyc$. This recovers the **entire** original table, with isolated points allowed. In contrast with the three-copy construction one must specify this one type. Both of the other one-upper types now themselves satisfy (1).

## 6. A smaller one-column extension by counting

For one added column there is an alternative proof with substantially smaller parts. Let $D$ be the maximum vertex degree of $M$. Make a graph on the entries by joining any two that meet, and also the **disjoint pair** in every four-set of span seven. Call its maximum degree $d_0$. Write $h$ for the maximum, through a given entry, of the number of unordered quadruples with four distinct old intersections forming an induced four-cycle on their four entries. For these quadruples forbid equal new names on both pairs of opposite entries.

These conditions (proper graph colouring and avoiding the two opposite equalities) suffice for §1. Indeed a four-record completion of the six distinct intersections can have at most two new intersections, which must be disjoint as edges of $K_4$. If just one is new, the missing pair is precisely the disjoint pair of a seven-point witness. At two, the old intersection graph must be the indicated four-cycle.

For any number $J$ of names and real $L>0$ with
$$
                        J\ge d_0+L+h/L,                           \tag{7}
$$
let $C(S)$ count legal assignments on a subset $S$ of entries, restricting the fixed graph and the fixed quadruple list. We have
$$
                    C(S)\ge L C(S\setminus\{e\})\quad(e\in S).     \tag{8}
$$
Use induction on size. Of the $J$ extensions per colouring with $e$ removed, graph conflicts take at most $d_0$. For a quadruple through $e$, the two neighbours of $e$ on the old four-cycle must already agree to cause a prohibition. The number of such colourings is at most $C(S\setminus\{e,u\})$ by erasing one of those neighbours $u$, since the other determines its colour. By induction this is at most $C(S\setminus\{e\})/L$. Each such colouring forbids just one choice at $e$. This proves (8).

Under the uniform law on legal assignments the probability of any prescribed values on $k$ entries is at most $L^{-k}$ by deleting those entries. Thus the product expansion in §4 applies with $J/L$ in place of $6/5$. For $J=\Theta(n)$, $J\ge n$ and $J/L=O(1)$ this proves (1) with cap $J/L$ on parts padded to $J$. The comparison applies to arbitrary tests of the original entry and its new name as in (2).

### Degree estimates

Always $d_0\le 6D$ and $h\le 9D^2$. The meeting neighbours cost at most $3(D-1)$. A disjoint partner in a seven-point witness is the opposite cross in some orientation. Indeed the four entries are the rectangle on the two axes of size two, with the repeated name on the third axis at one diagonal. Given the orientation, a cross and the repeated name determine the other cross. There are at most $D$ options per orientation, by using the degree of one endpoint of the cross.

For the four-cycle, choose the two positions of $e$ used by its neighbours, in three ways. Take the two neighbouring entries at these positions, at most $D$ options each. On the two neighbours choose positions for the remaining entry to meet. Each neighbour has two available positions, and the two choices must be on different axes, giving three options since the first two positions at $e$ were distinct. The required pair determines the last entry. This proves the bound, so $J=12n$, $L=3n$ work for **every** $M$, keeping every original entry. For a free input $d_0\le3D$, hence $9n$ suffices before any trimming.

### A one-sided cut improvement

If $N(M)=o(n^3)$, then
$$
                              h\le (9/2)D^2+o(n^2).               \tag{9}
$$
For each of the nine position choices just used, the two vertices to be met by the remaining entry range injectively over sets of size at most $D$ as the neighbouring entries vary. The two neighbours are chosen independently for this upper bound. The remaining entry requires occupation of the corresponding pair in its two-axis shadow. Apply [half cap §1](half-cap.md) to that rectangle. Its additive error is uniform over the chosen initial entry and all nine choices. This proves (9).

In particular for a dense free sequence one may first delete the entries incident to vertices of degree above $(1/2+o(1))n$, choosing the tolerance to tend to zero slowly. The loss is $o(n^2)$ by the half cap, and freeness persists. Now use $d_0\le(3/2+o(1))n$, $h\le(9/8+o(1))n^2$. With $L=3n/(2\sqrt2)$ one may take
$$
        J=(3/2+3/\sqrt2+o(1))n,\qquad J/L=2+\sqrt2+o(1).          \tag{10}
$$
This strengthens the equivalent four-part problem at the cost of the initial deletion. In that case the hidden projection is supported on parts of size $(1/(3/2+3/\sqrt2)+o(1))J$ within the padded parts. The existence question remains open.

## 7. Keeping the high-degree entries as well

For the **free** case (10) holds without deleting any entries. Use (10) with the $o(n)$ slack chosen large enough to absorb the errors below. Let $A$ be the set of high-degree vertices from §6, $|A|=o(n)$, and $E_1$ the $o(n^2)$ entries meeting $A$. The remaining entries form $E_0$. Each vertex outside $A$ meets at most $|A|$ entries of $E_1$, by linearity.

First colour $E_1$. Its graph has maximum degree at most $3n$. In any old four-cycle, fixing an entry and the opposite entry gives at most a constant number of completions. Each neighbour must contain a pair made of one vertex from each fixed entry. Thus $h$ within $E_1$ is $O(|E_1|)=o(n^2)$. We may fix any legal assignment there using (7) with $L=n/4$.

Count extensions on subsets of $E_0$, keeping these colours fixed. On adding $e\in E_0$ all graph restrictions together cost at most $(3/2+o(1))n$ by its actual vertex degrees and freeness. For four-cycle prohibitions there are two cases.

* If at least one of the neighbours on the old cycle is in $E_0$, erase such a neighbour in the proof of (8). Its colour is determined by the other neighbour, which may have a fixed colour. The number of these cycles is at most $(9/8+o(1))n^2$. Indeed each of the two neighbour lists at $e$ has length at most $(1/2+o(1))n$, so the proof by nine rectangles in (9) applies without bounding the maximum degree elsewhere.
* If both neighbours are in $E_1$, only pairs of equal colour matter. On the list at each vertex of $e$ the high entries have distinct colours, and their number is at most $|A|$. Thus there are at most $3|A|$ candidate equal-colour pairs across its three positions. Each has only a bounded number of possible opposite entries by linearity. This costs $o(n)$ prohibited colours even by the direct union bound, regardless of the location of the opposite entry.

Consequently the same induction with $L=3n/(2\sqrt2)$ works on $E_0$. Conditional comparison (2) for these entries follows as before, and the total contribution from the fixed assignments on $E_1$ is $o(n^2)$. This proves (10) with the entire original table. The finite colour count before the limiting argument depends on the uniform cut error. No effective order threshold is asserted.

## 8. Failure of composition on every dense subtable, with no Pasches

There is a quantitative obstruction even when the four-record span condition is imposed. Take $M$ to be addition modulo an odd $n$ on the unpadded parts, so $z=x+y$. There is no Pasch since a rectangle with both opposite diagonals equal would require a nonzero difference killed by two. Apply §6 with $J=12n$ and $L=3n$. On the four parts every four records have span at least eleven. At a fixed old label $z$, let $U_z$ send $x$ to its tag, and $V_z$ send $y$ to its tag. These matchings have identical ranges. The two tables of these matchings and the table of tags on $(x,y)$ all have the linear estimate (1) with cap four, at all pivots. In fact (2) permits the same original-entry tests for the three readings of the tag. Yet
$$
                              V_z^{-1}U_z=M_z                     \tag{11}
$$
fails (H) on every positive-density subtable.

Indeed pad to $J$ and put $f(x,y)=\exp(2\pi i xy/n)$ on the old parts and zero elsewhere. Its alternating box product on the old parts equals $\exp(2\pi i(x-x')(y-y')/n)$, so $b_\square(f)=(n/J)^4/n$. The matching move sends $(x,y)$ to $(z-y,z-x)$. Hence the box product is unchanged wherever the move is defined. For any partial subtable $A$ of the product with degrees $d_z$, the inner product of that box product with its moved average is
$$
                   \mathbb E_z(d_z/J)^4\ \ge\ (|A|/J^2)^4.
$$
Since its $L^2$ norm is at most one, the moved norm is bounded away from zero at positive density. The other pivots follow by relabelling. The same test applies to the recovered type in §5 at any fixed $b=3$ enlargement. The odd addition table has many seven-point witnesses, so this obstruction concerns (H) transfer alone.

## 9. The cubic strengthening fails even at the constants of (10)

Use one interval mark of [circle stars §§2–6](circle-stars.md), at the direct orders or after the odd cyclic multiplication, before prolongation. Pad the latter with isolated points to the desired old order $n$. For every fixed $\delta<1/2$ positive, choose the fixed interval fraction strictly between $\delta$ and $1/2$, leaving the slack required in that construction. The old table $M$ has density at least $\delta$, has no Pasch and satisfies
$$
          0<N(M)\le n^3\exp(-c_\delta\log n/\log\log n)             \tag{12}
$$
for large $n$. The decisive additional properties are the degree upper bound $D\le n/2$ (the readings are uniform along every axis) and localization of all witnesses to single base cells with base order $m\to\infty$.

The opposite-pair contribution to $d_0$ in §6 is at most $3n/m$. Indeed for each possible pivot the repeated value lies within the corresponding single base fibre of the given cross, and each value specifies at most one opposite cross. Hence $d_0\le 3n/2+o(n)$ **although witnesses are present**. Equation (9) gives $h\le 9n^2/8+o(n^2)$. The counting argument therefore gives exactly the constants of (10), keeping all these entries. The old projection has no Pasch, so all four-record spans are at least eleven. Its seven-point count remains (12), and every such witness has four distinct tags. By [the partial-host counting implication](crossing-results.md) no positive-density subtable of that projection can satisfy (H) at even one pivot.

Thus even on the class of the [one-projection equivalence](crossing-guide.md), with the upper limit on the fraction of used old vertices and the power-one bound on the other projections, one cannot force cubic counts or a dense (H) restriction of the old table. One can also let the pre-padding density approach $1/2$ by a slow diagonal, retaining $o(n^3)$ count but without a uniform $c_\delta$.

The same old input in [crossing seventeen §6](crossing-seventeen.md) gives the single-board obstruction there **with** the 19-vertex condition on the six-partite records and with all retained witnesses on exactly seven points. The bound is $3N(M)$, without a lower estimate on that retained count. This uses the absence of all original Pasches in the circle construction.

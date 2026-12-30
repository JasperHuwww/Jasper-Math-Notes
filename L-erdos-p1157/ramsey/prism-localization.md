# Localizing the two negative angles of a prism

[PROOF, provisional hand proof] This strengthens the sufficient conditions in [prism containers](prism-containers.md). The graph input is the ordinary [triangle removal lemma](https://arxiv.org/abs/1006.1300). All relations below can be chosen after seeing the table and the retained incidences. No independence of marks, regularity or assumption on cuts is used.

## 1. Statement

In a partial Latin table on $X,Y,Z$ of order $n$, take any set of triangles
$$
      (a,j,t),\quad (i,b,t),\quad(i,j,c)
$$
at tips $\omega=(a,b,c)$ with all three pairs $ab,ac,bc$ missing in the host. Write $h=(i,j,t)$ for the internal coordinates, $m=m(\omega)$ for the number kept there, and
$$
 P=n^{-3}\sum m\le 1,\qquad M=n^{-3}\sum m^2\longrightarrow\infty,
 \qquad W=n^3M.
$$
The three internal coordinates specify all three cells and the tip. Within a tip each internal coordinate specifies the incidence. A record is an ordered pair of distinct incidences at a tip. There are $W-n^3P=(1-o(1))W$ records.

Let $A_q$ count unordered sets of $q$ cells on exactly $q+3$ vertices containing the six cells of a record. We may additionally require that every cell belongs to a loose triangle inside the set. We seek $\Omega(W)$ for both $q=7,8$.

At any pivot of the table, a pair of different incident cells is negative if **both** opposite pairs of the other two parts are missing. Use the following six arrays.

* For distinct $x,x'\in U$ let $d_V(x,x')$ count pivots in $V$ giving a negative pair on these two points. Put $L_U(x,x')=d_V(x,x')d_T(x,x')$ for $\{U,V,T\}=\{X,Y,Z\}$, with zero diagonal. Sum this array over **ordered** pairs.
* For $x\in U,y\in V$ from different parts, let $H_{UV}(x,y)=D(e,x)D(e,y)$ if $x,y$ specify a cell $e$, and zero otherwise. Here $D(e,x)$ counts the other cells at $x$ making a negative pair with $e$. Use each pair of parts once.

Choose a symmetric relation on the disjoint union of the three parts, of size $O(nM)$, with any mix of within-part and between-part edges. Write $\ell_U$ for the sum of $L_U$ outside the relation divided by $W$, and $h_{UV}$ likewise for $H_{UV}$. Put $\ell=\sum\ell_U$, $h_*=\sum h_{UV}$. For example take the union of the largest $\lfloor KnM\rfloor$ entries in each array, symmetrized, for any fixed $K$.

**Necessary costs of failure.** On any subsequence with $A_8=o(W)$,
$$
  \ell+2h_* \ge 1-o(1),\qquad
  \tfrac12\ell+2h_* \ge \tfrac13-o(1).                         \tag{1}
$$
In the second test $\ell/2$ can also be replaced by $\ell_U+\ell_V$ for any two distinct parts. On any subsequence with $A_7=o(W)$,
$$
       \ell\ge 2-o(1),\qquad \ell_U+\ell_V\ge 1-o(1)
                  \quad (U\ne V).                              \tag{2}
$$
These are necessary conditions for small counts. A uniform strict violation of either test in (1) gives **both** sizes with counts $\Omega(W)$, as the proof finds a positive fraction of records with the two successive extensions. A violation of (2) alone gives seven.

## 2. Two types of charges

Use primes for the second incidence. A plane is active if at least one of its two opposite pairs is occupied, e.g. $ij'$ or $i'j$ in $XY$. Each such cell has its third point fresh by Latin uniqueness. At $ij'$ the symbols $t,t',c$ are excluded by $it,j't',ic$. Two active planes give an exact eight-set because the new points are in different parts. Each cross cell lies in a loose triangle with the two old cells through the opposite outer pivot.

If the two planes incident to $U$ are inactive, charge the ordered record to $L_U(x,x')$ at its two internal $U$ points. For $U=X$ these are $i,i'$. The two pivots $b,c$ are counted by the two factors, and they recover $t,t'$ and $j,j'$, then $a$. Thus there are at most $L_U(x,x')$ such records, even allowing activity in the remaining plane.

Suppose only $XY$ is active. For **each** cross, use the order making it $ij'$ and write $e=(i,j',z)$. Test $bz$ and $az$.

* If $bz$ is occupied its row is fresh since $ab$ is missing and $ib,i'b$ already have other symbols. It gives an eighth cell in a triangle with $e,(i,b,t)$.
* If $az$ is occupied its label is fresh since $ab$ is missing and $aj,aj'$ already have other symbols. This time use $e,(a,j',t')$.
* Otherwise $(i,b,t)$ and $(a,j',t')$ are negative partners of the **same** $e$ at its two endpoints, since $j't,it'$ are missing as well. Given the two partners and $e$, recover $i'$ from $b,t'$, $j$ from $a,t$ and $c$ from $i,j$. So the number of records in this orientation with these two failures at $e$ is at most $H_{XY}(i,j')$.

In counting both orders, a chosen cross therefore costs at most $2H_{XY}(i,j')$. This upper bound needs no assumption that the other cross in $XY$ is absent. Permute parts for the other planes. Call a record successful if it has two active planes or one active plane and at least one successful secondary test. Each set of eight obtained this way describes only boundedly many records, by assigning the six old cells and their roles. The same holds for the intermediate sets of seven.

## 3. Simultaneous concentration in two coordinates

Suppose that only $o(W)$ records have two active planes. Let $\mathcal R$ be the symmetric relation in §1, with neighbourhoods $N(u)$, and fix $0<\delta<1$. A coordinate $x$ of an incidence is rich if at least $\delta m$ other incidences of this tip have some internal vertex in $N(x)$. Then
$$
 \sum_\omega m\,\#\{\text{incidences at }\omega
                  \text{ with at least two rich coordinates}\}=o(W). \tag{3}
$$

Suppose otherwise. Fix a pair of rich parts, say $X,Y$, accounting for at least $\beta W$ along a subsequence, for fixed $\beta>0$. Trim the **anchors** as follows. An incidence at a tip is unavailable for anchoring if some internal vertex $u$ has $|N(u)|>Cm$. Its total cost, giving an incidence weight $m$, is at most
$$
                    C^{-1}n^2\sum_u |N(u)|=O(W/C),
$$
since a fixed internal vertex occurs at most $n^2$ times. Choose $C$ sufficiently large. Discard tips with more than $\delta m/2$ unavailable incidences. Also discard tips with $m<\epsilon M$, at a cost at most $\epsilon W$ since $\sum m\le n^3$, and tips with fewer than $\epsilon m$ doubly rich incidences of the given type, at cost at most $\epsilon W$ in that statistic. Finally discard tips with more than $o(m^2)$ records having two active planes, using a uniform slowly vanishing tolerance and Markov. For small fixed $\epsilon>0$ the remaining tips have $\sum m^2\ge\beta W/2$.

At each remaining tip every doubly rich incidence of the given type has at least $\delta m/2$ distinct available internal vertices $u$ with $i\in N_X(u):=N(u)\cap X$ and independently at least $\delta m/2$ vertices $v$ with $j\in N_Y(v)$. Distinct witnessing incidences give distinct vertices by injectivity at the tip. The anchors may be in any parts. For each ordered choice $u,v$ take **all** incidences of this tip with $(i,j)$ in $N_X(u)\times N_Y(v)$. They give a matching. Total length over the anchor choices at this tip is at least $\epsilon\delta^2 m^3/4$. There are at most $9m^2$ choices. Drop matchings of length below $\gamma m$ for $\gamma=\epsilon\delta^2/72$, losing at most half the displayed lower bound.

Group these matchings in boxes indexed by $(a,u,v)$. At fixed $a$, the pair $i,j$ specifies an incidence. Indeed $a,j$ give $t_j=t$, then $i,t$ give $b$ and $i,j$ give $c$. Thus in one box the matchings for distinct tips are edge-disjoint. Total retained length is $\Omega(\sum_{\rm kept}m^3)=\Omega(n^3M^2)$ using $m\ge\epsilon M$. Total box area is at most
$$
                 n\sum_u|N_X(u)|\sum_v|N_Y(v)|=O(n^3 M^2).
$$
One box has a positive fraction of its area charged. Its larger side $s$ satisfies $\gamma m\le\min(|N_X(u)|,|N_Y(v)|)\le s\le Cm$ for every charging tip, so $s\to\infty$. Both sides and each matching have order $s$. There are $O(s)$ charging tips.

Use a graph on the two sides of the box and its charging tips. Join each tip to its matched vertices. Between the two sides put the graph
$$
          (i,j)\longmapsto 1_{\{ij\ \mathrm{occupied}\}}
                              1_{\{it_j\ \mathrm{occupied}\}},
$$
with an undefined $t_j$ giving zero. Each matched pair gives a graph triangle, and these $\Omega(s^2)$ triangles are edge-disjoint. Yet any off-diagonal triangle at a charging tip uses both $ij'$ and $it'$ occupied. By the last discard there are only $o(m^2)$ such pairs there, uniformly. Adding $O(m)$ diagonals, the graph has $o(s^3)$ triangles on $O(s)$ vertices. This contradicts graph triangle removal and proves (3). The argument uses the two-plane graph of [prism containers §7.1](prism-containers.md) inside the boxes. Testing the shadow $ij$ alone would require a stronger failure assumption.

## 4. Counting the remaining records

Work along a subsequence with $o(W)$ successful records. Assign each incidence a type in $\{X,Y,Z\}$, using the unique rich part if there is one, and any type otherwise. Except for at most $6\delta W+o(W)$ records, **every** relation edge between the two internal triples joins their assigned coordinates. Indeed discard both orders at incidences with two rich coordinates using (3). For a nonrich coordinate there are fewer than $\delta m$ partner incidences with any hit. Sum over the three coordinates and two orders.

For any remaining unsuccessful record the following charges are available.

* With no active plane there are three available $L$ charges. At most one is inside the relation, and none is inside for different types.
* With only $XY$ active use $L_Z$. If this is inside the relation both types must be $Z$. In that case every active cross in $XY$ is outside, giving an $H$ charge. The same holds for the other two choices of active plane.

This gives $1\le\ell+2h_*+6\delta+o(1)$. There are at least $\sum (m^2/3-m)=W/3-o(W)$ same-type records by Cauchy at each tip. For such a record every active cross is outside the relation, so an unsuccessful one with activity pays an $H$ charge. With no activity it pays at least two outside $L$ charges, at least one of which belongs to any prescribed two parts. This proves (1) by taking $\delta$ arbitrarily small. For (2) all but $o(W)$ records have no activity, so use the first bullet on all of them. The type assignment may depend on $\delta$. The bounds on the outside sums do not.

In fact if $b$ is the fraction of $W$ accounted for by blocked records, the same count gives $\ell+2h_*\ge 1+b-o(1)$. Also for any subset $I$ of parts, the fraction of same-type records with type in $I$ is at least the square of the weighted fraction of incidences of types in $I$ divided by $|I|$ for $I\ne\varnothing$, up to $o(1)$. Here incidence weights are $m/W$. These refinements use the original law before discarding records.

## 5. Relation to the old first-moment test

Write $B$ for the ordered negative-pair count over the three pivots. For a fixed $A>0$ the pairs where any of the factors $d$ or $D$ exceeds $An$ form a relation of size $O(B/(An))$, including both orientations. This follows by summing the factors. If $B\le Cn^2M$ this is $O_{A,C}(nM)$. Off this relation the sum of the six products is $O(AnB)$, so take $A$ sufficiently small in terms of $C$. This recovers both conclusions of prism containers. More generally it suffices to have the sum of the squares of all factors outside a relation of size $O(nM)$ be $o(W)$. For instance a uniform bound $o(\sqrt{nM})$ on the factors there suffices. This last test allows a first moment much larger than $n^2M$ when $M=o(n)$.

Here is an explicit separation for the **full list**. Use the six-point template of [prism obstruction §2](prism-obstruction.md) with its eighteen old triples only, each filled by the same addition law on a group $G$ of order $l$. Take
$$
      G=\mathbb F_2^{2j}\times(\mathbb Z/q\mathbb Z),\qquad
      r=4^j,\quad l=rq,\quad n=6l,
$$
where $q$ is odd and $j,q\to\infty$. The doubling kernel has order $r$. Delete $s=\lfloor l q^{-3/4}\rfloor$ disjoint transversals from just the old table with template triple $(2,2,2)$. These exist by partitioning by $La+b$ for $L$ multiplication by a primitive element of $\mathbb F_4$ on the first factor and by $2$ on the odd factor. Both $L$ and $L-I$ are invertible. Write $p=s/l$. The resulting density is $1/2-o(1)$.

For any fixed tip and any choice of three template cells, $2t=a+b+c$ in fibre coordinates, so the multiplicity is $O(r)$. For the template triangle at $(x,x+2,x+5)$ with $x=1$ the three old tables are untouched and all its outer pairs are absent. It gives $l^3$ incidences, each at a tip having exactly $r$ incidences of this template choice, since each solution for $t$ gives $i=t-b,j=t-a$. Hence $P=\Omega(1)$ and $M=\Theta(r)$.

Before deletion $B=0$. Each new negative pair uses at least one lost cross. A fixed vertex loses at most $s$ neighbours in any other part. For fixed $x,x'$ the opposite endpoint of each cross varies injectively as the pivot varies, so $d_V(x,x')\le 2s$. For fixed $e$ and its pivot, each of the two opposite endpoints from the partner varies injectively as well, so $D\le 2s$. Conversely the template cells $(0,3,2),(2,3,5)$ at the label $3$ have only the row-symbol cross $(2,2)$ occupied. Every lost row-symbol pair in that table gives $l$ negative pairs, one at each point over $3$. Thus
$$
       B=\Theta(pn^3),\quad B/(n^2M)=\Theta(q^{1/4})\to\infty,
       \qquad s^2/(nM)=O(q^{-1/2}).
$$
All six product sums are $o(W)$ even with an empty relation. This example separates the scalar hypotheses. It has cubic four-cell count and is not an example in the subcubic half regime.

## 6. Finite tests

[DATA] [Checker](check_prism_localization.py) passed 174 boards with 25,054 records including 234 blocked and 102 failures with a single active plane. It tested 1,592 ordered $L$ charges, 66 oriented $H$ charges, 522 masks, 226,518 nonempty captured matchings and 49,784 off-diagonal implications. All four secondary occupancy patterns occurred. Three additional examples of §5 gave 7,920 occupied tips in the chosen template class and 32,768 ordered negative pairs. These tests concern the finite injections, capacities, matching boxes, type accounting and examples. They do not prove the removal step.


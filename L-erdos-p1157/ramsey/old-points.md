# An outside-point bound uniform in the number of blocks at arbitrary strength

[PROOF, provisional, priority independent challenge] Use the all-neighbour lists of [all-anchor projection](all-anchor-projection.md). The component definition follows [changing roots §3](wp-transfer.md), which used Wu–Peng on triples. The gluing step follows [many.tex](many.tex). The main extra argument is §3, which bounds the number of angles per projection component for **all** strengths without a bound on the number of blocks. No typical-host or removal hypothesis is used.

## 1. Statement

Let $r>t\ge2$, $\ell=r-t$, $s=\ell+1$, $B=\binom r{t-1}$, $M=|H|$ and $d=M\binom rt/\binom nt$ for a partial $S(t,r,n)$ on $n\ge r$ points. Let $N_k$ count unordered sets of $k$ distinct blocks spanning at most $\ell k+t+1$ points. Put
$$
     L=t(3+2ts),\qquad b_k=\min\{k-2,L\}.
$$
For each integer $k\ge3$,
$$
  \boxed{\quad k(k-1)N_k\ge M\left[
    B\left(\frac{(n-t+1)d}{s}-1\right)
       -(k-2)-\frac{n-r}{\ell+1/b_k}\right].\quad}                  \tag{1}
$$
This strengthens the asymptotic threshold from the elementary projection for $k>L+2$. At small $k$ keep its better finite bound. In particular with $d\ge d_0$ and
$$
         1<\lambda< d_0\,\frac B s\left(\ell+\frac1L\right),
$$
there are constants $\delta>0,n_0$ such that for $n\ge n_0$,
$$
              N_k\ge\delta n^{t+1}\lambda^k
              \qquad (3\le k\le\delta n^t).                          \tag{2}
$$
This permits $p=\lceil B(\ell+1/L)/s\rceil-1$ colours in a near-complete host, using one largest class throughout. It includes $p=B\ell/s$ whenever the latter is integral. For example $S(4,5,n)$ admits five colours in (2), and $S(3,4,n)$ admits three. No common-intersection restriction is imposed. The special linear estimates in [flag density](flag-density.md) remain stronger at $t=2$.

## 2. The components and the discarded angles

An angle is an unordered pair of blocks meeting in $t-1$ points. Join two angles $\{E,D\},\{E,F\}$ when $(D\setminus E)\cap(F\setminus E)\ne\varnothing$. Use the connected components of this graph, including singletons. Write $m$ for the number of distinct blocks represented in a component, and $A$ for its number of angles.

Starting at **any** of its angles, explore the component, listing a block when it first appears. Each new block after the first two has at least $t$ old points, since it meets a previous root in $t-1$ and another previous block outside that root. For any prefix of $a\ge2$ blocks with union of size $v$, put $h=\ell a+t+1-v$. The first two have $h=0$ and the later increments of $h$ are the numbers of old points in excess of $t$. Any $j\ge2$ blocks of this prefix span at least $\ell j+t+1-h$ points. Indeed retain their inherited order. The first pair spans at least $2\ell+t+1$ points by packing. The remaining positive excesses do not increase in the suborder.

Retain components with $m<k$ and final $h=0$. Every angle in a component with $m\ge k$ lies in a witness by taking a prefix. Angles lying in a witness cost at most $\binom k2 N_k$ in all. Among angles in smaller components with $h>0$ which do not lie in a witness, at most $k-2$ can use a given root $E$. Otherwise start with the whole component of any such angle. As long as fewer than $k$ blocks have been used, take a fresh partner of $E$ among the $k-1$ alternatives and explore its component from that pair. For a whole component of size $a$ sharing $j\ge2$ blocks with the current collection, the suborder bound shows that the increment of span is at most $\ell(a-j)$. For $j=1$ the same holds by $h\ge1$ and $|E|=r$. If the whole component would overshoot, truncate at the first prefix reaching $k$ distinct blocks in total. The same calculation with $h\ge0$ costs at most one extra point. The starting collection saved at least one, so this produces a witness containing the initial angle. This proves that the total number of discarded angles is at most
$$
                \binom k2 N_k+(k-2)M/2.                             \tag{3}
$$

For a retained component, let $C$ be the sum over its $m$ roots of the numbers of nonempty connected components of the projected lists of neighbours **in its angles**. A list uses entries $D\setminus E$ for $\{E,D\}$ in the component. We have $C\ge m$. A connected group of $a$ entries uses exactly $\ell a+1$ outside points. The upper bound follows by connected growth and the lower bound by the suborder bound with the root adjoined. At a root, different projected components have disjoint support, also across different angle components by definition. Thus this angle component uses exactly $2\ell A+C$ distinct pairs $(E,z)$ with $z\notin E$. Also $2A\le(m-1) C$.

## 3. Counting the changes between groups

Fix one exploration of a retained component. Mark a $t$-set $T_E\subset E$ in every block. For the first two choose any $t$-sets including their common $(t-1)$-set. For each later block take its old points, exactly $t$ of them. Every $t$-set is contained in at most one block.

Call an angle ordinary if its intersection is contained in **both** marked sets, exceptional otherwise. Write $A_0,A_1$ for their counts. In any angle the later block has its intersection marked. For any given $(t-1)$-set $P$, only the first block of the order containing $P$ can have $P$ unmarked, since all its points are old thereafter (with the given convention for the first two). Hence
$$
                       A_1\le t(m-2).                              \tag{4}
$$
Indeed each block after the first two has only $t$ possible marked $(t-1)$-subsets, and each can give an exceptional angle to at most one earlier block.

At root $E$ first keep only ordinary entries. An entry from $D$ meets $E$ in $P_D=D\cap E$, one of the $t$ faces of $T_E$. Give this entry the label $z_D$ defined by $T_D=P_D\cup\{z_D\}$. Entries of a single label form a connected group, each containing that outside point. A group has size at most $t$, since $P_D$ together with the label determines $D$. Over all roots there are at least $2A_0/t$ groups.

Consider a pair of meeting projected entries $D,F$ of different labels at $E$, still both ordinary. The sets $P_D,P_F$ are distinct, since equal ones would give intersection of size at least $t$ between $D,F$. They meet in a $(t-2)$-set $K$. Write
$$
 P_D=K\cup\{x\},\qquad P_F=K\cup\{y\},\qquad
                  T_E=K\cup\{x,y\}.
$$
There is exactly one shared outside point $z$ by packing, and $Q=D\cap F=K\cup\{z\}$. The pair $\{D,F\}$ is an angle in the same component, by using root $D$ and the shared point $y$ outside $D$. Assume $D$ precedes $F$. Then $Q\subset T_F$, so $z_F=z$. The labels differ, so $z\notin T_D$ and $\{D,F\}$ is exceptional.

**A given exceptional angle can pay for at most two such pairs over all roots.** Given $D,F$ in this order, $Q\setminus T_D$ must consist of the unique point $z$ above, recovering $K$. The unique member of $T_F\setminus Q$ must be $y$. There are at most two choices for $x$ in $T_D\setminus K$. Each specifies $T_E=K\cup\{x,y\}$, hence specifies the root by packing. This proves the claimed bound with unordered pairs of projected entries.

Consequently, joining the groups at all ordinary intersections leaves at least $2A_0/t-2A_1$ connected components in total. Insert the $2A_1$ exceptional projected entries. Each has $s$ points and can decrease the number of components by at most $s-1$, since distinct previous components have disjoint supports. Therefore
$$
       C\ge 2A_0/t-2s A_1,\qquad
       2A\le tC+2(1+ts)A_1\le L C-4t(1+ts).                       \tag{5}
$$
In particular $2A\le b_k C$. This argument concerns only the angles in the given component. It does not declare every adjacent pair of its blocks to belong to the component.

## 4. Summation and uniformity

The total number of ordered angles is at least $BM((n-t+1)d/s-1)$ by the degree computation in all-anchor projection. For retained components the sum of $(\ell+1/b_k)2A$ is at most that of $2\ell A+C$, at most $(n-r)M$. Subtract twice (3) and rearrange to get (1).

For (2) choose $\lambda'>\lambda$ still satisfying the strict upper bound. Retain each block independently with probability $1/\lambda'$. With probability tending to one the retained density is above $s/(B(\ell+1/L))$ by a fixed margin. For $k\le c n$ with $c>0$ small enough, (1) gives at least a constant times $n^{t+1}/k^2$ witnesses in that event. Taking expectations gives the extra factor $(\lambda')^k$ in the original host. Use the positive infimum of $(\lambda'/\lambda)^k/k^2$. For $k>cn$ some set of $\lfloor cn/2\rfloor$ points contains at least $\gamma n^t$ blocks by averaging, with $\gamma>0$ fixed. All its $k$-subsets of blocks fit the span budget. Up to $k\le\gamma n^t/(2\lambda)$ there are at least $(2\lambda)^k$ of them, which suffices for large $n$. Decrease $\delta$ for both ranges.

[DATA] [check_old_points.py](check_old_points.py) tests the projection identity, the two-charge bound, the omitted angles in (3) and (1) by direct enumeration for the smaller inputs. Seed 1470. The run covered 613 hosts, 5,536 tight components, 9,060 orders, 23,098 exceptional angles across orders and 7,165 charges including 768 twice-charged angles. The finite comparison used 1,246 choices of host and block count. The orders include alternative eligible explorations, and a pencil and transversal test. This is diagnostic only.

## 5. A strict improvement from proper simplices

[PROOF modulo the cited removal lemma, provisional] Fix $t\ge3$ and $k\ge t+3$. There are $\varepsilon,\delta>0$ depending only on $t,r,k$ such that
$$
      d\ \ge\ \frac{s}{B(\ell+1/(k-2))}-\varepsilon
          \quad\Longrightarrow\quad N_k\ge\delta n^{t+1}             \tag{6}
$$
for all sufficiently large $n$. In particular **equality** in the palette test $p\le B(\ell+1/(k-2))/s$ is allowed in a sufficiently near-complete system. For example six colours suffice in $S(4,5,n)$ at $k=7$ and seven colours suffice in $S(3,5,n)$ at $k=12$. This proof supplies no effective large constants beyond the simplex input.

A proper simplex is a $(t+1)$-set $W$ whose faces have distinct owners $D_i$, one per $i\in W$ with $W\setminus\{i\}\subset D_i$. The sets $D_i\setminus W$ are pairwise disjoint. All pairs of owners are angles, and these angles lie in a single component. Indeed at root $D_i$ the other projections all contain $i$. An angle $\{D_i,D_j\}$ determines at most $s^2$ possible $W$, by adjoining one point from each difference to its intersection.

Suppose this component is retained. The union $U$ of the owners has size $\ell(t+1)+t+1$. Every other block $D$ of the component meets $U$ in at most $t$ points, by the suborder bound of §2 on the owners and $D$. Put $a=|W\cap D|\le t-1$ by packing. Then
$$
        \sum_{i\in W}|D_i\cap D|\le ta+(t-a)\le (t-1)^2+t
                           < (t+1)(t-1).
$$
The strict inequality uses $t>2$. Thus the component misses an angle between $D$ and the owners. In fact $D$ is adjacent to at most three owners. If $a=t-1$ at most two meet $D$ in $t-1$ base points and at most one more can use the remaining point. If $a<t-1$, each adjacent owner needs at least $t-1-a$ outside points from a budget of $t-a$.

Consequently any retained component carrying a proper simplex has
$$
                       (k-2)C-2A\ge1.                              \tag{7}
$$
For $m<k-1$ this follows from $2A\le(m-1)C$. For $m=k-1$ we have $m>t+1$, so there is an extra block and $2A\le m(m-1)-2$, $C\ge m$. The case $m=t+1=k-1$ would fail and is excluded in (6).

To see the uniform gap, otherwise take $n\to\infty$ with $d\ge s/[B(\ell+1/(k-2))]-o(1)$ and $N_k=o(n^{t+1})$. By [shadow simplex §1](shadow-simplex.md) there are $\Omega(n^{t+1})$ proper simplices. By (3) and the $s^2$ multiplicity, only $o(n^{t+1})$ use discarded angles. Each retained component contains at most $s^2\binom{k-1}{2}$ proper simplices. Thus (7) gains $\Omega(n^{t+1})$ on summing. The total used outside pairs are at least
$$
   (\ell+1/(k-2))BM\left(\frac{(n-t+1)d}{s}-1\right)
                    +\Omega(n^{t+1})-o(n^{t+1}),
$$
strictly more than $(n-r)M$ for large orders. This proves (6).

## 6. Nonmerger and a general collision test

[PROOF, provisional] The nonmerger step of [cross trees §1](cross-trees.md) and the tight intersection lemma of [short flags §2](short-flags.md) apply to the angle graph of §2 here without a restriction on strength or uniformity.

Suppose that one insertion $D$ has exactly $t$ old points $T$, with the other $\ell$ fresh. A new angle $\{D,E\}$ uses a face $P_E=T\setminus\{x_E\}$ of $T$. Links to old angles can occur at root $E$ only, and all old neighbours linked there have $x_E$ in their projection. Thus they already belong to a single old angle component. A link between two new angles must use root $D$. If the old blocks $E,F$ share a point outside $D$, the faces $P_E,P_F$ are distinct by packing. They share $t-2$ points, so $E,F$ form an old angle. It links to each of the two new angles by $x_E$ and $x_F$, respectively. Consequently no two old components merge. An old component acquiring new angles acquires no previously unrepresented old block, since the old endpoint of each attached new angle was represented already. Every new component is an isolated angle.

Any tight subfamily $B$ of at least two blocks in a retained component admits an order starting from an angle with each further block having exactly $t$ old points. Restrict an exploration and use the exact span of $B$ as in §2. There is at most one angle component on $B$ representing all its blocks, by induction and nonmerger. Moreover, if any member angle of the ambient component has both ends in $B$, it must be in such a spanning component on $B$. To see this start with the whole of $B$ and explore from the indicated angle. Every addition uses at least $t$ old points, hence exactly $t$ by tightness of the whole family and $B$. Nonmerger forces the ancestor on $B$ to represent every block of $B$. In particular two distinct components sharing a tight subfamily cannot both have a member angle internal to it.

For clarity, let $K_1,K_2$ be two distinct retained components with no member angle in a witness. Suppose each uses a common pair $(E,z)$ as a request. This means $z$ is external to $E$ and absent from the projection at $E$ in that component. A tight subfamily of size $a_i$ containing a member angle at $E$ includes $z$ in its support. Assume $a_1+a_2\le k+1$ and $m_1+m_2\ge k+1$. As in short flags, gluing and growing shows that their block families have union size $u\le k-1$. Write $j=m_1+m_2-u\ge2$ for the size of the intersection $B$ and $h=|V(B)\cup\{z\}|-\ell j-t-1\ge0$. At each root the $d_i$ incident member angles use at least $\ell d_i+1$ distinct outside points and the two used sets are disjoint. The support union is at most $\ell u+t+1-h$. Subtract $E$ and $z$ to obtain
$$
          \ell(d_1+d_2+1)+2+h\ \le\ \ell u\ \le\ \ell(k-1).           \tag{8}
$$
In case of equality throughout, $B$ is tight. Thus at least one of $d_1\le k-1-m_2$ or $d_2\le k-1-m_1$ holds. Otherwise both components would have an internal member angle at $E$. The collision criterion needs only projection absence. For donor accounting as in nine-five §3, retain the stronger absence from every geometric neighbour in the source.

[DATA] [check_old_nonmerger.py](check_old_nonmerger.py), seed 1477, tests 180 random families for $2\le t\le6,\ 1\le\ell\le3$ with 1,260 insertions. The run including the 15 planted examples checked 6,123 tight restrictions with internal angles, 101 without and 92 tight intersections of at least two blocks. The planted examples start from $012,034,135,456,078,179,896$ and append common and private points. They give 15 shared requests at $(012,6)$ up to these extensions. Here $j=1$ and the scalar left inequality in (8) holds with $h=0$ directly since $V(B)\cup\{z\}=E\cup\{z\}$. This tests the counting step separately from the source size assumptions. These examples do not test equality for $j\ge2$.

## 7. All member projections are connected

[PROOF, provisional] In **every tight angle component** the stronger identity $C=m$ holds, at arbitrary strength and uniformity. This gives another proof of the projection identity of [cross trees §1](cross-trees.md) at strength two.

Fix any represented block $E$ and start the exploration at a member angle incident with it. When a new block $D$ appears, its $\ell$ fresh points and $t$ old points are forced by tightness. By §6 an angle between $D$ and an old root can join an old component only via a direct link to an old angle at that root. In fact any possible detour between two new angles at $D$ already gives direct links at both old roots to the same old angle. Nonmerger also prevents a previously absent old angle from entering this component later. Consequently every new member projection at $E$ meets the previous projection there. The list starts with one entry, proving connectedness at $E$. Repeat the argument with **each** root as the initial root. The full component and its projected lists do not depend on these choices.

Thus at every root the number of used outside points is $\ell d_E+1$, even when other geometric neighbours lie outside the component. This holds at every spanning prefix of a tight exploration. It also simplifies the choice of maximum degree in the searches for [eleven](eleven-five.md) and [thirteen](thirteen-five.md) blocks. The earlier treatment allowing split rows gave upper bounds without using this identity.

[DATA] [Old points checker](check_old_points.py) now checks the identity by direct connectivity on all 5,536 tight components in the run of §4.

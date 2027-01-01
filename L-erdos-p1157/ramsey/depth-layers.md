# The exact uniform angle coefficient for tight components at block size t + 1

[PROOF, provisional, high priority independent review] This is a local extremal statement for every $t\ge2$. The new step is §5. It uses a different order of the preceding depth for each tested subset. The angular density of the component and the density of a packing have different normalizations. Only the former is optimized here.

## 1. Statement

In a partial $S(t,t+1,n)$ an angle is an unordered pair of blocks meeting in $t-1$ points. Link two angles sharing a root block if their other ends have a common point off that root. For a connected component of angles let $m$ be its number of represented blocks and $A$ its number of angles. It is tight if the union of those blocks has size $m+t+1$. Then
$$
     2A \ \le\ 2+L_t(m-2),\qquad
     L_t=t+1+\sqrt{(t+1)^2+\frac{2t(t+1)}{t-1}}.                     \tag{1}
$$
This coefficient is best possible even asymptotically. The construction in §6 has $m\to\infty$ and $2A/m\to L_t$. In particular $L_2=3+\sqrt{21}$ and $L_3=4+\sqrt{28}$. This improves on $2t+2+t/(t-1)$ from [the single-time bound](tree-charges.md), which can be approached at one mark time by [the path example](path-layer.md).

Define rational numbers
$$
   D_1=t+1,\qquad
   D_{h+1}=t+1+\frac{tD_h}{t+2(t-1)D_h}.                            \tag{2}
$$
The stronger hereditary assertion is as follows. In the depth order defined below, take any subset $S$ of the blocks at depth $h\ge1$. Write $a_h(S)$ for the number of member angles inside $S$ plus those from $S$ to strictly shallower blocks. Then
$$
                         a_h(S)\le D_h |S|.                         \tag{3}
$$
For each $h$ equality is possible on a full layer. The recurrence increases to the positive fixed point $L_t/2$, as follows by monotonicity of the map and its fixed point equation
$2(t-1)D(D-t-1)=t(t+1)$. Summing (3) and adding the seed angle gives (1).

## 2. Reordering and eligibility

Explore the component from a seed angle. Each subsequent block has at least $t$ points in the existing union. Tightness implies exactly $t$, called its mark, and one fresh point. Both seed blocks and all their points have depth zero. For each additional block set its depth, and that of its fresh point, to one more than the maximum depth on its mark. Each nonseed point has a unique introducing block.

We use the following elementary facts about this order.

* **Nonmerger.** When a block with old set $T$ of size $t$ is added, a new angle at an old block $H$ can link directly to an old angle only through the point in $T\setminus H$. If two new angles link at the new block, their old ends meet in a point outside $T$ and use distinct $(t-1)$-faces of $T$ by packing. They already form an old angle linking to both new angles. Consequently distinct old components cannot merge, and a growing old component cannot acquire a previously unrepresented old block. A new component not attached to any old one is an isolated angle. See [old points §§6–7](old-points.md).
* **Order freedom.** Any order keeping the seed first and the introducers of all points of a mark before its block has the same marks and fresh points. Indeed a later use of the fresh point of a block requires that block to precede it. In this order every prefix of at least two blocks still has a spanning angle component descended from the seed. Otherwise nonmerger would prevent the final spanning component. Its member angles are precisely the member angles on those blocks in the full component. In particular we may use arbitrary permutations within each depth, and may restrict the last depth to any subset by taking it first there.
* **Projections.** At any root in a spanning prefix the pairs of outside points of its member neighbours form a tree. For connectedness one can start the exploration of the prefix at this root. Each added neighbour links directly at the root by nonmerger. Each adds its one fresh point and joins a point already in the projection. Thus in any exploration no later neighbour adds a previously omitted old point to the projection of an existing root. This is the projection identity of [old points §7](old-points.md).

Say an uncovered $t$-set is eligible in a spanning prefix if adjoining it with a private fresh point gives a new block in the spanning component. Equivalently it consists of $t-1$ points of a root and a point of its member projection. For a set already in the support of a shorter spanning prefix and still uncovered in the longer one, eligibility in the longer prefix implies eligibility in the shorter. Adjoin the new block to the longer prefix and move it immediately after the shorter one. The order freedom just proved applies since the appended point is private. Conversely eligibility persists while the mark is uncovered.

A useful clique rule concerns a $(t+1)$-set $W$ and blocks owning $t$-faces of $W$. Two such blocks must own distinct faces and meet in exactly $t-1$ points. At each owner all other owners project to pairs containing its missing point, so one member angle among the owners puts every pair in the component. Furthermore some owner must have appeared by the time all points of $W$ were introduced. Otherwise the first owner's old set is its face. Its omitted point already existed at insertion and occurs in its final projection from another owner. It must have been supplied at insertion by an earlier owner, a contradiction.

## 3. The possible marks at a fixed time

Use a depth order. Call the latest introduction time in a mark its mark time, with the two seeds a single time. For a target layer of depth $h+1$, $h\ge1$, each mark time is a block $G=X\cup\{z\}$ of depth $h$ with old $t$-set $X$ and fresh point $z$. At the insertion of $G$ its projection is a tree $R_G$. Each edge $uv$ has an earlier neighbour
$$
                 H_{uv}=(X\setminus\{p\})\cup\{u,v\}
$$
of letter $p\in X$. Incident edges have different letters by packing. Write $d_G$ for the number of edges. All point labels of this tree existed before $G$.

By §2 a target mark of time $G$ was already eligible immediately after $G$. In that prefix its only possible types are
$$
\begin{array}{ll}
 N(y;ab)=(X\setminus\{a,b\})\cup\{z,y\},&
       y\in V(R_G),\quad \{a,b\}\in\binom X2,\\
 F(uv;bc)=(X\setminus\{p,b,c\})\cup\{z,u,v\},&
       uv\in R_G\text{ of letter }p,\quad \{b,c\}\in\binom{X\setminus\{p\}}2 .
\end{array}                                                        \tag{4}
$$
Indeed eligibility at $G$ gives the near type $N$. A root preceding $G$ must supply $t-1$ points and have acquired $z$ in its projection through $G$. It is therefore an $H_{uv}$. The mark must use at least one of $u,v$ or it would be covered by $G$. Using one gives the near type and using both the far type $F$. Conversely every mark displayed is uncovered immediately after $G$ and eligible there. The far indices are empty at $t=2$.

Assign each counted angle two units, charging the target endpoint of later mark time, with ties to be split. For an angle to an earlier depth the target endpoint always receives both units. Here are all possibilities for charges to time $G$.

1. A near mark $N(y;ab)$ has at most three partners of lower mark time, including earlier depths. They are $G$ and the possible owners of $(X\setminus\{a\})\cup\{y\}$ and $(X\setminus\{b\})\cup\{y\}$. A far mark has just the possible partner $H_{uv}$ of lower mark time.
2. Within the near marks at the same $y$, pairs are possible only for intersecting index pairs. At the same edge $uv$, two far marks likewise require intersecting index pairs.
3. For each $uv$ of letter $p$, and $b\in X\setminus\{p\}$, there is a possible near pair $N(u;pb),N(v;pb)$. Each of these has at most $t-2$ far partners from this edge, the $F(uv;bc)$ for $c\notin\{p,b\}$. These exhaust the other equal-time contacts.

Here is a verification. A partner at or before $G$ must be a supplying root of (4). For an earlier root containing $t-1$ points of the mark, the projection must already contain $z$ just after $G$ if the angle belongs to the component. The tree form of $H_{uv}$ then gives exactly the candidates in item 1. If both blocks were inserted after $G$ and their mark times are at most $G$, their shared points lie in both marks. The union $W$ of the two marks has size $t+1$ and some owner by time $G$, by §2. For $|W\setminus G|=1$ the owner can be $G$, and the face missing $z$ accounts for a possible lower-time partner of a near mark. The other target faces give the near pairs at that point. For $|W\setminus G|\ge2$ an earlier owner must omit $z$ and thus must be $H_{uv}$, since it is a member neighbour of an endpoint containing $z$ and using its face off $z$. This forces precisely two outside points and excludes any other lower-time owner. In that case
$$
                 W=(X\setminus\{p,b\})\cup\{z,u,v\}
$$
for some $b\ne p$. The faces other than the one owned by $H_{uv}$ are exactly those in item 3, including the far pairs sharing the letter $b$. There are no additional contacts. Whenever all these marks are present the equal-time pairs are actual member angles by the clique rule, using $G$ or $H_{uv}$.

For the first depth use the two seeds in place of (4). All marks are eligible in the seed union. The bound $a_1(S)\le(t+1)|S|$ follows from [initial faces §§1–3](initial-faces.md) with $s=2$. Briefly, in the full family a mark meeting both seeds in $t-1$ points receives $3t+2$ units, and a mark meeting just one receives $2t$, when same-depth pairs split equally. The former have $2(t-2)$ partners of the latter type and the latter have four partners of the former type. Transfer $1/2$ per such pair from the former to the latter. This gives $2t+2$ at every mark, also at $t=2$ when only the first type occurs. Deleting any marks can only lower the remaining loads.

## 4. A local estimate with flexible weights

Assume (3) at depth $h$. Fix a subset $S$ of the target depth $h+1$ and ignore all other blocks of that depth and later depths. Put
$$
 D=D_h,\quad \beta=\frac{D}{D+1},\quad
 \epsilon=\frac{t-2\beta}{t+(t-2)\beta},\quad w=2+(t-2)\epsilon .
$$
Then $0\le\epsilon\le1$ and
$$
        \frac{\beta w}t=1-\epsilon,\qquad
        R=2D_{h+1}=2t+4-2\epsilon=2(t+1)+2\beta w/t.                  \tag{5}
$$
In each tree $R_G$ choose weights $f(y,y')\in[0,1]$ summing to one on the two orientations of each edge. Write $q_y=\sum_{y'\sim y} f(y,y')$.

Keep the lower-time charges of §3. Split equal-time pairs equally except for item 3 there. Give $2f(y,y')$ to the near endpoint at $y$ in an external near pair across $yy'$. In a mixed pair give $\epsilon f(y,y')$ to the near endpoint at $y$ and the complement to the far one. A far mark receives at most
$$
               2+2(t-3)+2(4-\epsilon)=R .
$$
Indeed it has at most $2(t-3)$ same-type partners. The potential mixed pairs come in two groups of two, each costing at most $4-\epsilon$ even with partners missing.

For a fixed $G,y$ take the set of present near indices $\mathcal I_y\subseteq\binom X2$ of the marks in $S$. Write $n_y=|\mathcal I_y|$, and let $M_y$ be the maximum number containing any one letter, using zero for the empty set. Let $c_y$ count ordered pairs with the first index present and the second absent sharing one letter. Then
$$
                       c_y\ge tM_y-2n_y.                             \tag{6}
$$
Indeed among the $M_y$ indices containing a maximizing letter each has $t-2$ adjacent indices avoiding that letter, with each present index avoiding it accounting for at most two of these incidences. The early and internal costs at $y$ are at most $(6+2(t-2))n_y-c_y$. Across an edge of letter $p$, only near indices containing $p$ can receive external charges, at most $w f(y,y')$ apiece. Using the fraction $\beta w/t\le1$ of (6), the near group therefore receives at most
$$
                     R n_y+w M_y(q_y-\beta).                        \tag{7}
$$
In particular the sign of the last term is relevant. The estimate does not bound every group by $R n_y$ in isolation.

## 5. Using a different order for each tested subset

For each depth-$h$ block $G$, consider its **base tree** $B_G$, the projection using only neighbours at depths below $h$. It is a nonempty tree by placing $G$ first in its depth. Write $b_G=|E(B_G)|$. Every vertex of $B_G$ has depth below $h$.

Putting a same-depth member neighbour $H$ before $G$ appends a leaf to this tree. Indeed its projected pair is its own fresh point $z_H$ and one point $y$ of depth below $h$. The point $y$ belongs to $B_G$, as is seen by placing $H$ first and $G$ second at their depth. The projection at $G$ is connected and $z_H$ did not occur at an earlier depth. These new leaves are distinct. Consequently, in any chosen order,
$$
            d_G=b_G+\#\{H\text{ before }G\text{ in depth }h:
                                     \{G,H\}\text{ is a member angle}\}.
$$

For $y$ in $B_G$, all the candidate near marks at $y$ contain exactly one point of depth $h$, namely $z_G$. Thus $\mathcal I_y$ and $M_y$ in (7) for this base vertex are independent of the order at depth $h$. Define $M_G=\max_{y\in B_G} M_y$. Order depth $h$ by nonincreasing $M_G$. All prefixes $U$ satisfy
$$
                  \sum_{G\in U}d_G=a_h(U)\le D|U|.
$$
Taking nonnegative combinations of these prefix inequalities gives
$$
                        \sum_G M_G(d_G-D)\le0.                       \tag{8}
$$

Now root $B_G$ at a vertex of weight $M_G$. On its edges put weight one at the child and zero at the parent. On the appended edges put weight $\beta$ at the new leaf and $1-\beta$ at the old endpoint. At every appended leaf the error term of (7) vanishes, independently of which indices the order assigned there. On the base vertices,
$$
\begin{aligned}
 \sum_{y\in B_G}M_y(q_y-\beta)
 &\le (1-\beta)\sum_{y\in B_G}M_y-M_G
                              +(1-\beta)(d_G-b_G)M_G\\
 &\le \big((1-\beta)(d_G+1)-1\big)M_G
  =\frac{d_G-D}{D+1} M_G .
\end{aligned}
$$
Summing (7) with the far estimate and (8) proves the sharpened inequality
$$
         2a_{h+1}(S)\le R|S|+\frac{w}{D+1}\sum_G M_G(d_G-D)
                      \le R|S|.                                    \tag{9}
$$
The induction is hereditary because $S$ was arbitrary. Neither the order nor the induced orientation needs to work for all $S$ simultaneously.

## 6. Sharpness by filling successive depths

Start with the seed pair. At each round take **every** uncovered eligible $t$-set on the support before the round, adjoining each with a separate fresh point. They are compatible since no two old sets coincide and every added point is private to its insertion at this round. The resulting component is spanning and tight. Every eligible set in a new round uses at least one point from the previous round. Otherwise §2 would have made it eligible one round earlier and it would have been covered then. Thus rounds coincide with depths.

Let $n_h$ and $a_h$ now denote the new blocks and new member angles at depth $h$. The first depth has $n_1=2t(t-1)$ and $a_1=(t+1)n_1$ by the full initial layer. At each later depth all the marks in (4) are present. Indeed a mark containing $z$ first exists at the insertion of $G$. No block of that round other than $G$ contains $z$. The mark stays eligible to the end of the round. Distinct times have distinct latest points, and the tree and its edge letters distinguish indices within a time.

All lower-time partners in item 1 of §3 exist as well. In particular for $N(y;ab)$ the face $(X\setminus\{a\})\cup\{y\}$, if uncovered just after $G$ is inserted, is eligible then using $G$ and the point $y$. It is covered by the end of the next round, and its mark time if added later is below $G$. The same holds for $b$. An earlier owner of such a face is linked through $G$ at $y$. In either case the clique rule supplies the angle to the near mark. The two owners are distinct by packing and distinct from $G$. The far contact uses $H_{uv}$ through $z$. Thus the entire local model of §3 is realized, including the equal-time pairs.

There are $N_G=\binom t2(d_G+1)$ near and $F_G=\binom{t-1}2d_G$ far marks. Write $a(G)$ for the number of angles charged at time $G$. The counts of §3, or the equalities in §4 with full groups, give
$$
      2a(G)=(2t+2)N_G+(2t+4)F_G+2(t-1)d_G .                         \tag{10}
$$
For example this follows by assigning all mixed charges to the far end. Summing using $\sum_Gd_G=a_h$ gives
$$
 \begin{aligned}
      n_{h+1}&=\binom t2 n_h+(t-1)^2a_h,\\
      a_{h+1}&=(t+1)n_{h+1}+\frac{t(t-1)}2a_h .
 \end{aligned}                                                      \tag{11}
$$
In particular $a_{h+1}/n_{h+1}=D_{h+1}$ by (2). The weighted average including earlier rounds tends to the same limit. This proves sharpness of (1). No construction with large packing density or few prescribed witnesses follows from these examples.

## 7. Ramsey transfer and finite checks

For [mark times §5](mark-times.md) in the case $r=t+1$ use $L_t$ from (1), with $b_k=\min\{k-2,L_t-2(L_t-1)/(k-1)\}$. In particular the growing-range palette threshold in a host of coverage at least $1-\eta$ is
$$
          c<(1-\eta)\frac{t(t+1)}4(1+1/L_t).
$$
The improvement is local to this angle argument. The separate short-count bounds with donor and closure hypotheses do not follow from the sharpness examples. At $t=2$ the asymptotic threshold on block count divided by $n^2$ in the uniform argument is $L_2/(9(L_2+1))$, to be compared with the stronger fixed-size estimates using extra information.

[DATA] [Full growth](check_depth_layers.py) generates eligible marks from actual flags, without the recurrence, and recomputes the member graph. It checked the counts at each time as well as (11). The fifth triple layer gives 2,206 blocks and 8,353 angles in total. The second layer at strength six gives 11,462 blocks and 86,521 angles. An initial diagnostic assigned the time of a pre-existing endpoint by its insertion instead of its mark. It was corrected before the reported runs. [Weight audit](check_depth_weights.py) used exact fractions in (5)–(9) on 83 families including the path examples, partial growth and full layers. It checked 848 tested subsets above the first layer including 39,554 charged angles and 240 direct reorders across all layers. In 788 base groups the actual load exceeded $R n_y$, and in 96 cases a whole parent had positive excess before summation. The final summed inequality passed, with five equalities. These are local diagnostics only. The hand argument has no formal certification or priority claim.

# Sharp angle coefficients at every strength and block size

[PROOF, provisional, high priority independent review] This extends [depth layers](depth-layers.md). We optimize a tight-component inequality at all fixed $r>t\ge2$. The construction establishes sharpness for this local inequality only. The Ramsey consequence below uses it as an input.

## 1. Parameters and result

Use a partial $S(t,r,n)$ and the angle graph with intersection size $t-1$, linking at common roots via common outside points. A component with $m$ represented blocks and $A$ member angles is tight if it spans $(r-t)m+t+1$ points. Set
$$
 \ell=r-t,\quad s=\ell+1,\quad B=\binom r{t-1},\quad
 N=B-t,\quad P=\ell(t-1),\quad F=N-P,\quad b=2+s(t-1).
$$
Use the functions
$$
 \beta(D)=\frac{\ell D}{1+\ell D},\qquad
 c(\beta)=\frac{P[t+\beta s(t-1)]}{N+\beta F},\qquad
 \Phi(D)=\frac{b+c(\beta(D))}{2}.                                   \tag{1}
$$
There is a unique positive fixed point $D_*$ of $\Phi$. Our result is
$$
                  \boxed{2A\le 2+2D_*(m-2)} .                       \tag{2}
$$
The supremum of $2A/m$ as $m$ tends to infinity is $2D_*$. More precisely assign depths by the rule of §2. For every subset $S$ of the blocks at depth $h\ge1$ let $a_h(S)$ count member angles inside $S$ plus those from $S$ to lower depths. Then
$$
 a_h(S)\le D_h |S|,\quad
 2D_1=b+\frac{(P+1)s^2(t-1)}{2s(B-1)-s^2(t-1)},\qquad
 D_{h+1}=\Phi(D_h).                                                  \tag{3}
$$
There is equality at every full depth in the construction of §7. At $s=2$ these are exactly [depth layers (1)–(3)](depth-layers.md). The proof below treats $s\ge3$. At $t=2$ all formulas apply with $F=0$ and no far indices.

To check the limit, $\Phi$ is increasing since $s(t-1)N>t F$. Clearing its positive linear denominator gives a quadratic fixed point equation with negative constant term and positive leading coefficient. Also $D_2>D_1$. Indeed with $X=N/P$ and $a=2D_1-b=s(P+1)/(2\ell X+1-\ell)$, the sign of $2D_2-2D_1$ is that of
$$
               t-aX+D_1(\ell t-s+a).
$$
Multiplying by $2\ell$ gives
$$
 2\ell t-s+2\ell(\ell t-s)+s\ell(t-1)(\ell t-s-1)
   +(\ell b+\ell(\ell t-s)-\ell+1)a+\ell a^2>0,
$$
as $\ell t-s\ge1$. Thus (3) implies (2).

## 2. Depths, projections and possible indices

Start at a seed angle and explore by links. Every further block adds exactly $\ell$ fresh points and uses a mark of $t$ old points by tightness. Seeds and their points have depth zero. Each later block and all its fresh points have depth one more than the maximum depth on its mark. All blocks producing a point of a mark must come before the marked block. Subject to this condition all orders after the seed are valid.

Here and below we use the elementary order argument of [depth layers §2](depth-layers.md). It works for $\ell$ fresh points without any change to the $t$ old points. In particular no old angle components merge at an insertion, an existing component cannot acquire a previously missing old block, and every such prefix has the induced spanning component. Its projection at any root is a tree in the incidence graph of its outside $s$-sets, using $1+\ell d$ points for $d$ sets. These facts are proved at arbitrary uniformity in [old points §§6–7](old-points.md). An uncovered eligible mark uses $t-1$ points of a root plus a point in its member projection. It can be moved to immediately after all points of the mark exist by appending it with private fresh points and then reordering. Conversely eligibility persists until coverage. If a $(t+1)$-set has a member angle between two owners of its $t$-faces, all pairs of owners are member angles. Some owner exists by the last birth in that set, since a previously omitted old point cannot enter a projection later. These statements also hold for the two seed blocks treated as one initial time.

For (3) at $h=1$ use [initial faces §§1–3](initial-faces.md). For the induction step consider a depth order up to an arbitrary tested subset $S$ at depth $h+1$. The last introduction time of each target mark is a block $G=X\cup Z$ at depth $h$, with old set $X$ of size $t$ and fresh set $Z$ of size $\ell$. At insertion $G$ has a projection tree $R_G$ whose edges are the $s$-sets $e=H_e\setminus G$ from earlier member neighbours
$$
             H_e=(X\setminus\{p\})\cup e,\qquad p=p_e\in X.
$$
Write $d_G$ for the number of these edges. Edges through a common point have distinct letters $p_e$ by packing.

Exactly the following marks of last time $G$ are eligible immediately after it.

* At each projected point $y$, take the **near** marks $U\cup\{y\}$ for $U\subset G$, $|U|=t-1$, $i=|U\cap Z|\ge1$. There are $n_i=\binom\ell i\binom t{i+1}$ at level $i$ and $\sum n_i=N$.
* For every edge $e$ and $z\in Z$, take the **far** marks $V\cup\{z\}$ for $V\subset H_e$, $|V|=t-1$, $j=|V\cap e|\ge2$. There are $f_j=\binom sj\binom{t-1}j$ at level $j$ and $\sum_{j\ge2} f_j=F$.

Eligibility at $G$ gives the near type. At an earlier root it requires exactly one point $z$ of $Z$ and that root must have received $z$ through $G$. Its face must use at least one point of $e$ to avoid coverage by $G$. One gives a near mark and two or more identify the edge uniquely by the incidence tree. Conversely all these marks are eligible and uncovered at the stated time. The enumeration follows by choosing subsets and subtracting the excluded levels.

## 3. Contacts and their costs

Give each counted angle two units, all to the target of later mark time, splitting ties as described below. An endpoint of earlier depth always has lower mark time than a target. Inside each group at a fixed $y$ or fixed $(e,z)$, the possible equal-time contacts are the one-letter swaps of the indices just described, with one unit at either end.

Here are the remaining rules. For each pair of distinct points $y,y'$ of a projected edge use nonnegative $g(y,y'),g(y',y)$ summing to one. Write $q_y=\sum_{y'}g(y,y')$ over all projected neighbours of $y$. Use $0\le\epsilon\le2$ as specified in §4.

* A near index with $i=1$ has at most three lower-time partners. They are $G$ and the two possible owners of $(X\setminus\{a\})\cup\{y\}$ for the two letters $a\in X\setminus U$. For $i>1$ there is only $G$. A far index has just $H_e$.
* Across distinct $y,y'$ of a common edge $e$, the only possible near contacts use the same $U$ on both sides, with $i=1$ and $p_e\notin U$. Give $2g(y,y')$ to the end at $y$. In addition, for each such $y'$ this near index can meet at most $t-2$ far indices, with $j=2$ and outside pair $\{y,y'\}$. Give the near end $\epsilon g(y,y')$ on each mixed pair and its complement to the far end. Each far index with $j=2$ has four possible mixed partners, two on either side. Its total mixed load is at most $8-2\epsilon$.

For verification, an earlier partner at or before $G$ must be a supplying root just after $G$. An earlier root missing the fresh point $z$ can only enter through a projection receiving $z$ at $G$. For two endpoints inserted after $G$ with mark times at most $G$, the intersection is in both marks. The union $W$ of the marks has size $t+1$ and an owner by time $G$. When $|W\setminus G|=1$ it yields the near swap graph and the possible face omitting the unique latest point. When $|W\setminus G|\ge2$, an owner before $G$ must omit the sole element $z$ of $Z$ in $W$. This owner $H_e$ received $z$ from $G$ in its projection, and $W\setminus G$ determines $e$. No other lower-time owner is possible. The marks left are a one-letter swap on the $H_e$ side at fixed $z$. If $|W\setminus G|=2$, omitting one of those two points gives a near mark, and omitting any of the $t-2$ letters in $W\cap X$ gives a far mark. If the outside size exceeds two, all remaining indices are far. These arguments give the stated list and imply all equal-time contacts when the appropriate marks are present, by the owner clique rule.

For each near group use the graph on its $U$ indices, and similarly for each far group use the graph on $V$. Put $\partial I$ for the set of edges from a present subset $I$ to absent indices in that group. A full swap graph on all $(t-1)$-sets of a block has degree $s(t-1)$. Near indices with $i=1$ lose two swaps to level zero, others none. Far indices with $j=2$ lose four swaps to level one, others none. It follows that total load for a near group is at most
$$
           b|I|+2|I_1|-|\partial I|+w M_y q_y,\qquad
                 w=2+(t-2)\epsilon ,                                \tag{4}
$$
where $I_1$ is its present first level and $M_y$ is the maximum over $p\in X$ of the number of $I_1$ omitting $p$. For a far group the bound is
$$
             b|I|+(4-2\epsilon)|I_2|-|\partial I|.                   \tag{5}
$$
The loss of a cut edge is one, with full-load terms included even if a lower-time partner is absent.

## 4. Balancing on each swap graph

Take $D=D_h$, $\beta=\beta(D)$ and $c=c(\beta)$. For $t\ge3$ define $\epsilon$ by $(4-2\epsilon)f_2=cF$. For $t=2$ take $\epsilon=0$. With $w$ from (4) put $k=\beta s w/(2t)$. Then
$$
                cN=Pt(1+k),\qquad (4-2\epsilon)f_2=cF.             \tag{6}
$$
This follows by substitution in (1). We will show the two load bounds
$$
 \begin{aligned}
 \text{near at }y&\le (b+c)|I|+w M_y(q_y-\beta s/2),\\
 \text{far at }(e,z)&\le (b+c)|I| .
 \end{aligned}                                                      \tag{7}
$$
Equivalently, on the full far graph give every level-two vertex a surplus $4-2\epsilon$. On the near graph choose any maximizing $p$ for $M_y$ and give every first-level vertex surplus two plus another $tk$ if it omits $p$. Equations (6) say the two means are both $c$ whenever the respective graphs are nonempty. It is enough to equalize each surplus at $c$ by antisymmetric transfers of absolute value at most one per edge. Indeed the surplus on any present subset can then exceed its mean share by at most the size of its cut. This argument works even if the maximizing letter changes with the subset.

For $t=2$ the near surplus is constant and the far graph is empty. Suppose $t\ge3$.

**Vertical transfers.** From each near level $i$ to $i+1$ send
$$
                u_i=\frac{c\sum_{a>i}n_a}{n_i(\ell-i)(t-1-i)}
$$
along each upward edge, provided the next level exists. For the far graph use
$$
                v_j=\frac{c\sum_{a>j}f_a}{f_j(s-j)(t-1-j)} .
$$
Use zero for missing transfers. These quantities equalize the levels by conservation and symmetry, leaving the variation in the first near level. They are nonincreasing within each graph. Indeed the fractions can be written as $c$ times the upper tail divided by the first size in that tail and then by the downward degree, $(i+1)(i+2)$ and $(j+1)^2$, respectively. The consecutive ratios of sizes decrease, so the normalized tails decrease by expanding as sums of products. Downward degrees increase.

**Within the first near level.** For each fixed $z$ in a first-level index, identify it with its omitted pair in $X$. An index omitting $p$ has $t-2$ adjacent indices including $p$ at this same $z$. Each including $p$ has two such neighbours omitting $p$. Sending $k$ from each omitting index $I$ to each of these including neighbours $J$ equalizes their difference $tk$. Send $\min(k,1)$ directly. For the rest, $I,J$ differ by the exchange of one old letter for $p$. Use the paths
$$
                   I,\quad (I\cap J)\cup\{z'\},\quad J
                   \qquad (z'\in Z\setminus\{z\}).
$$
Each path carries $q=(k-1)_+/(s-2)$. At a fixed upward edge from an omitting vertex there is one such path, and at an edge from an including vertex there are two returning paths. For the latter, either of the two missing old letters could have been exchanged for $p$. Thus the net upward amounts at the bottom are $u_1+q$ and $u_1-2q$. No higher vertical edge is used. This realizes all surpluses at $c$ subject to the capacity checks next.

## 5. Scalar checks on the full parameter range

For $s,t\ge3$, $c$ is increasing on $0\le\beta\le1$, and so is $k=cN/(Pt)-1$. Use $c_*=c(1)$ and $k_*=c_*N/(Pt)-1$. With $p_0=t+s(t-1)$,
$$
  c_*=\frac{Pp_0}{2N-P},\qquad
  c_*F=P(p_0-c_*)/2,\qquad
  2t k_*=s(t-1)-t+c_* .
$$
The inequality $0\le\epsilon\le2$ follows from $c_*F\le4f_2$, or equivalently
$$
                           s(t-3)-t+c_*\ge0.                         \tag{8}
$$
This is immediate for $s(t-3)\ge t$. For $t=3$, $c_*=4-2/(s+2)$. For $t=4,s=3$ it is three. This covers all exceptions. Also $N\ge Pt/2$ gives $c_*\le s+t/(t-1)\le s+t$, hence $k_*\le s/2$ and $2q\le1$.

It remains to check $u_1+q\le1$ and $v_2\le1$. All quantities here are largest at $\beta=1$.

* If $k_*\ge1$, use $u_1=(2(1+k_*)-c_*)/((s-2)(t-2))$ at that endpoint. Substitution gives $1-u_1-q=(s(t-3)-t+c_*)/(2(s-2)(t-2))\ge0$.
* For $k_*<1$ the same formula for $u_1$ suffices when $(s-2)(t-2)\ge4$. For products below four, the pairs $(t,s)=(3,3),(3,4),(3,5),(4,3),(5,3)$ give $u_1=3/5,11/18,13/21,1/2,17/39$ at $\beta=1$.
* At $t=3$ there is no upward far transfer. Otherwise $v_2=(4-2\epsilon-c)/((s-2)(t-3))$ suffices for $(s-2)(t-3)\ge4$. The other cases $(4,3),(4,4),(4,5),(5,3),(6,3)$ give $1/3,16/53,19/69,34/117,7/27$ at $\beta=1$.

Consequently $|u_1-2q|\le1$ as well, proving the capacities used in §4 and hence (7).

## 6. Cross-depth charging

Fix the tested subset at depth $h+1$. As in [depth layers §5](depth-layers.md), each depth-$h$ block $G$ has a base projection tree using its lower-depth neighbours, seen by putting it first in its depth. Write $b_G$ for the number of its edges. A preceding same-depth member neighbour adds a leaf edge consisting of one old projected point and all $\ell$ fresh points of that neighbour. The old point must be in the base tree by placing that neighbour first and $G$ second at their depth. Its fresh points occur in no other such edge. At a base vertex $y$ all its near candidates have $G$ as their only depth-$h$ introducer, even when they use multiple fresh points. Thus $M_y$ is independent of the order at depth $h$.

Write $M_G=\max M_y$ over base vertices and order this depth by nonincreasing $M_G$. All prefixes have $\sum d_G\le D$ times their size by (3), so $\sum M_G(d_G-D)\le0$.

Root the incidence tree of each base at a vertex of weight $M_G$. In a base edge give the parent zero against each child and the child one against the parent. Pairs of children split equally. Thus the root receives zero in the sums $q_y$, and each other base vertex receives $s/2$ from the base. In each appended edge use weight
$$
                      1-\frac{s}{2}(1-\beta)
$$
to each fresh point against the old point, with complementary reverse weight. Split equally between fresh points. These are valid weights since $D\ge1$ and $1-\beta=1/(1+\ell D)$. Each fresh point now has exactly $q_y=\beta s/2$. Each appended edge adds $\ell s(1-\beta)/2$ to its old point. Consequently
$$
 \sum_{y\in R_G} M_y(q_y-\beta s/2)
  \le \frac{s}{2}M_G\big((1-\beta)(1+\ell b_G)-1
                         +\ell(1-\beta)(d_G-b_G)\big)
  =\frac{s\ell(1-\beta)}2M_G(d_G-D).
$$
Summing (7) now proves (3). There is no assumption of pointwise or parent-by-parent domination.

## 7. Sharpness

Fill every eligible uncovered $t$-set with its own $\ell$ fresh points at each round, using eligibility before the round. The construction is tight and spans a single member component. By §2 any uncovered mark using only points available one round earlier would already have been covered. Thus rounds are depths, and all marks in §2 at time $G$ occur. They are uncovered immediately after $G$ and cannot be covered by another block of its depth, since each uses at least one of its fresh points.

The lower-time slots of §3 are all attained. For a first-level near mark at $y$, the faces $(X\setminus\{a\})\cup\{y\}$ for either of its omitted letters are eligible through $G$ if still uncovered when $G$ appears. They are covered by the end of the next round and their owners have lower mark times. The links use $G$ through $y$. Other near marks use $G$ alone as the early partner, and far marks use their $H_e$ through $z$. The equal-time contacts are attained by the clique argument of §3.

Let $n_h$ count all blocks at depth $h$ and $a_h$ their incoming and internal angles. At depth one $n_1=2s(B-1)-s^2(t-1)$ and $a_1=D_1 n_1$. Here the subscript denotes depth, separate from the level sizes in §2. For every $G$ there are $1+\ell d_G$ near groups and $\ell d_G$ far groups. At full occupancy the baseline load is $b$ per block, plus $2\ell\binom t2=Pt$ per near group, $4\binom s2\binom{t-1}2=Ps(t-2)$ per far group when no charge is shifted from far to near, and $2\binom s2\ell(t-1)=Ps\ell$ for external near pairs per edge. Summing with $\sum_G d_G=a_h$ gives
$$
 \begin{aligned}
 n_{h+1}&=N n_h+\ell(N+F)a_h,\\
 2a_{h+1}&=b n_{h+1}+P\big(t n_h+\ell[t+s(t-1)]a_h\big).
 \end{aligned}                                                      \tag{9}
$$
This gives $a_{h+1}/n_{h+1}=\Phi(a_h/n_h)$. The number of blocks diverges and the overall ratio $2A/m$ tends to $2D_*$. These sparse constructions do not assert optimal host density or optimal colour count.

## 8. Transfer and verification

In [mark times §5](mark-times.md) use $L=2D_*$ and $b_k=\min\{k-2,L-2(L-1)/(k-1)\}$. Thus for a partial $S(t,r,n)$ of coverage at least $1-\eta$ and an integer palette of size
$$
                  c_{\rm pal}<(1-\eta)\frac{B}{s}(\ell+1/L),
$$
one largest colour class contains at least $\delta n^{t+1}\lambda^k$ unordered $k$-block sets on at most $\ell k+t+1$ points simultaneously for $3\le k\le\delta n^t$. One can take any fixed $\lambda>1$ below the right side divided by $c_{\rm pal}$, and then some $\delta>0$ for all sufficiently large $n$. The threshold follows from the uniform outside-pair count and sampling of [old points §§2,4](old-points.md).

Using just $L<b+c(1)$ gives the following rational sufficient tests, with entries in the fourth column multiplied by $1-\eta$ for a partial host.

| $(t,r)$ | Previous coefficient in tree charges | $b+c(1)$ | Full coverage test | Guaranteed colours |
|---:|---:|---:|---:|---:|
| $(5,7)$ | $334/19$ | $216/13$ | $15575/648$ | 24 |
| $(4,11)$ | $34$ | $1202/43$ | $1395405/9616$ | 145 |
| $(8,11)$ | $168/5$ | $2778/89$ | $463265/1852$ | 250 |
| $(3,7)$ | $18$ | $110/7$ | $9387/550$ | 17 |

For example at $(5,7)$, $24$ colours work with fixed $\eta<23/15575$, and at $(3,7)$, $17$ colours work with fixed $\eta<37/9387$. No new six-colour growing-range guarantee for $(4,5)$ is inferred.

[DATA] [Full growth and scalars](check_general_depth.py) uses a $t$-face index to compute the angle component directly, cross-checking the earlier graph routine up to 600 blocks. It verified the per-time and round counts, including 31,188 new blocks and 217,272 new angles at depth two of $(4,6)$, and checked vertical capacities and monotonicity on 2,401 parameter pairs. [Transfer and partial-layer audit](check_general_weights.py) used explicit paths on 18,525 near and 17,265 far indices over multiple parameter choices. It checked the direct angle charges on 604 selected subsets with 83,469 target angles. There were 396 positive near-group excesses, 30 positive parent excesses and three overall equalities. These tests are diagnostic. The claims are provisional hand arguments with no independent formal certification or priority claim.

## 9. Scope of the literature check

[EXTERNAL COMPARISON, restricted to the indicated statements] [Keevash–Long, §§2.2–2.3](https://arxiv.org/pdf/2007.14824) use components in the bow-tie graph for linear systems and extract a witness from a sufficiently large component. [Gishboliner–Solymosi, Theorem 1.1 and §§2–3](https://arxiv.org/pdf/2606.25931) give a finite local-averaging existence threshold in linear uniform systems. Its leading coefficient on $|H|/n^2$ is $1/(r^2(r-2+1/(k-2)))$. At $t=2$ the present projection sum keeps this leading coefficient for $k-2\le L-2(L-1)/(k-1)$ and decreases it when the other branch is smaller. It also has witness and finite error terms. This comparison does not imply a uniformly stronger finite existence theorem. See [the Wu–Peng audit](wp-audit.md) for separate simple and linear estimates on triples. At triples the available special charging arguments for fixed sizes can beat the density deduction in §8.

[Chao–Huang–Liu](https://arxiv.org/abs/2609.38115) study the integer-exponent span $(r-t)k+t$. The span here is one higher. The limited search has not established priority for the component extremum, its construction, or the palette tests.

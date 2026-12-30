# Changing roots with subcubic error and reusing isolated flags

[PROOF, local research handoff, provisional, not formally verified] This integrates §§4–5 of [Wu and Peng, v3.0.0](https://doi.org/10.5281/zenodo.25067086) (WP) with [angle exploration](many.tex) and [flag density](flag-density.md). All densities here are **number of triples divided by the square of the total vertex count**. No assertion of priority. The arithmetic and small finite inputs are in [check_wp_templates.py](check_wp_templates.py) and [check_wp_flags.py](check_wp_flags.py).

## 1. Statements

Let $H$ be a simple triple system on $n$ vertices. Write $M=|H|$ and $N_k$ for the number of unordered sets of $k$ distinct triples with union of size at most $k+3$. For fixed $k$ assume $N_k=o(n^3)$. Each table entry bounds $M/n^2$ up to $o(1)$.

| $k$ | Simple | Additional linearity |
|---|---:|---:|
| 4 | $1/18$ | $1/18$ |
| 5 | $1/12-\epsilon_5/6$ | same |
| 6 | $6/71$ | same |
| 7 | $973/10800$ | $19/225$ |
| 8 | $2936501/31605000$ | $25/288$ |
| 9 | $23/243$ | $4/45$ |
| 10 | $20/207$ | $14/153$ |
| 11 | $37/378$ | $8/87$ |

Here $\epsilon_5$ is from WP (12). For tripartite $k=5$ the WP $5/63$ works too. For tripartite $k=6$ the [specialized proof](wp-tripartite.md) gives $11/144$ and for linear tripartite $k=7$ it gives $5/63$. For every $k\ge7$, with $r=k-1$, a search-free simple-system bound is
$$
          \frac{M}{n^2}\le\frac{r^2-3r+8}{9(r^2-2r+8)}+o(1).     \tag{1}
$$
This reproduces $13/144$ and $4/43$ for $k=7,8$ before weighting. It improves WP (1) for $r\ge8$, since the two deficits from one in the rates multiplied by nine are $r/(r^2-2r+8)$ and $r/(r^2-r+2)$ respectively. The former is larger already for $r>6$, and at $r=7$ WP has the extra finite refinement. Section 4.1 sharpens (1) using finite starting cases. For every $r\ge10$ the simple bound becomes
$$
          \frac{M}{n^2}\le\frac{r^2-3r+4}{9(r^2-2r+4)}+o(1).
$$
For larger $k$ in the linear case also take the minimum with [flag density](flag-density.md). Every bound under the subcubic hypothesis gives $\Omega_{k,\epsilon}(n^3)$ witnesses at fixed positive excess $\epsilon$ over that bound by the contrary subsequence principle. This does not give a lower bound at equality.

## 2. Linearization for $k=4,5,6$

A diamond consists of two triples sharing a pair. Choose a maximal family of diamonds disjoint as sets of constituent triples. Removing their constituent triples makes the system linear. If there are $\Omega(n^2)$ diamonds in the family along a subsequence, we derive $\Omega(n^3)$ witnesses.

For $k=4$, pairs of diamonds meeting in a vertex suffice. Count intersecting pairs by the sum of the binomials of support degrees at vertices, with multiplicity at most four, and use Cauchy–Schwarz. For $k=5,6$, first take a maximal matching of conflicts, where two diamonds conflict if their four-point supports share at least two vertices. If this matching has $\Omega(n^2)$ edges, consider these pairs of diamonds as groups. Two groups meeting in a vertex occur in $\Omega(n^3)$ ways by the same calculation with supports of size at most six. Use the four triples of the first group and a diamond in the second meeting it. For six triples this uses at most $6+3=9$ vertices. For five triples use just one constituent meeting the first group, giving at most eight. Each witness arises only boundedly often, since each chosen constituent determines its diamond and its matched group.

Otherwise delete the endpoints of the conflict matching at cost $o(n^2)$ diamonds. Choose one constituent from each remaining diamond. These triples are linear, and there are $\Omega(n^3)$ loose triangles among them by [graph triangle removal](https://arxiv.org/abs/1006.1300): the selected triples are edge-disjoint triangles in the shadow, and each additional shadow triangle determines a loose triangle. Their three diamond supports span at most nine points. For $k=6$ use all six triples. For $k=5$ omit an unselected constituent. In the nine-point case the extra point of its support outside the selected triple is private to the support and lies only in the omitted constituent. In either case all three diamonds are recoverable from the witness up to bounded multiplicity. This is the quantitative version of the argument of WP §§4.1 and 5.1. It does not claim WP Proposition 2's exact deletion cost with errors.

For larger $k$ the three-diamond step does not suffice. Six triples on nine points can become seven on eleven by adjoining a triple meeting just one old point. For example take $012,013,245,246,057,058$ and add $\{0,9,10\}$. This seven-triple system spans eleven points and the first six triples form the required three diamonds. In general the failure of this step is a limitation of the proof and no asymptotic counterexample is asserted.

## 3. Root components for arbitrary simple systems

For general fixed $k\ge5$ first remove all triples containing a pair of codegree at least $k$. There are $o(n^2)$ such triples. Indeed every pair of them meeting in a vertex extends to a witness: keep the first triple, add others on its high pair to reach $k-1$ on that pair and include the second triple if it is not already on the pair. If it is on the pair take $k$ on the pair. The span is at most $k+3$, and each witness covers at most $\binom k2$ pairs. Cauchy–Schwarz on the degrees of the removed family proves the claim. The remaining system has $M=O_k(n^2)$ and only $O_k(n^2)$ pairs of triples meeting twice. We use $M$ for the remaining size.

Use only **single-intersection** angles $\{e,f\}$. In the WP projection $P_e$, one edge $f\setminus e$ per such $f$, link two angles at $e$ when their projected edges meet. Use both choices of the common root when constructing the undirected graph on angles. Parallel projected edges count as meeting. In the linear case these are exactly the bow-tie components. The definition also works when neighbours intersect twice.

Starting at any angle of a component, each subsequent new triple in an exploration contains at least two old vertices, one on the common root and one outside it on the preceding projected edge. Hence a component with at least $k$ triples has every angle in a witness. There are at most $\binom k2 N_k$ angles in witnesses. Discard these large components and all smaller components containing such an angle, at total cost $o(n^3)$ angles since a small component has at most $\binom{k-1}2$ angles.

We can also discard components containing cyclic projected components at cost $o(n^3)$ angles. Here are details independent of any tightness assumption. At each root, in a connected projection with at least $r=k-1$ edges, every edge starts a connected set of $r$ edges. All those angles are already in witnesses. Among smaller cyclic components at the root, group whole ones until reaching at least $r$ edges. The group has fewer than $2r$ edges. Trim its last component to a connected piece to get exactly $r$. The whole cyclic components use at most one vertex per edge in total, the final piece at most one extra. This gives a witness with the root. The groups are edge-disjoint at that root and each witness has at most $k$ choices of root. Leftovers have fewer than $r$ edges per root. Thus cyclic components account for $O_k(M+N_k)$ projected edges, and we discard the entire small angle components touching them. Projection components are never split between two angle components by definition.

For each remaining component $K$ write $m$ for its triple count, $A$ for its angle count and $C$ for the sum over its roots of the numbers of nonempty projection trees belonging to it. Then $m\le r$, $C\ge m$. The used flags $(e,x)$ with $x\notin e$ are disjoint between components and number exactly
$$
                              2A+C .                             \tag{2}
$$
Indeed $x$ is a vertex of one nonempty projection component at $e$, and incident projected edges all belong to the same $K$. Sum the numbers of vertices in trees, counting each angle twice among the edges. This recovers the first flag identity without the linearity or tightness needed for the more detailed fan identities. In particular a uniform bound $\lambda$ on $2A/(2A+C)$ gives
$$
      9M^2/n\le\sum_v \deg(v)^2=2\sum_K A+o(n^3)
                    \le \lambda(n-3)M+o(n^3),                   \tag{3}
$$
where the omitted pairs meeting twice and diagonal terms cost $O_k(n^2)$. This gives the bound $\lambda/9$ by a subsequence argument, including when $M=o(n^2)$.

## 4. A leaf deletion bound without a template search

A tree of $s$ vertices in $P_e$ lifts to $s$ triples including $e$. Colour each projected edge by the vertex of $e$ used by its triple. Two lifted nonroot triples fail to meet exactly once precisely when their tree edges are adjacent of the same colour or disjoint of different colours. Call such pairs defects.

Any tree with at least four edges has a leaf edge in a defect. Otherwise for a star all its edges have different colours, impossible with three colours. In a nonstar there are leaf edges with different internal endpoints. Any two such edges must have the same colour. Two leaf edges with the same internal endpoint would then share this colour by comparison with a third, impossible. Thus all leaf edges have distinct internal endpoints and the same colour. An edge adjacent to one leaf edge has a different colour, hence must be adjacent to every leaf edge. Its two endpoints can meet at most two of them, so the tree is a path. A path with at least four edges has no edge adjacent to both leaf edges. This contradiction proves the assertion. Successively delete such a leaf edge. A distinct defect is lost at each deletion down to three edges. Therefore there are at least $s-4$ defects.

Now assume $m\ge4$. If all the trees have size at most $m-2$, then $2A/C\le m-3$ by summing their edge counts. Otherwise take a largest tree of size $s=m$ or $m-1$. In the latter case the omitted triple makes no angle of $K$ with that root **unless** there is a second projection tree at the root. When $C=m$ each root has just one tree, so in either case at least $m-4$ of the $\binom m2$ pairs are missing from $K$. When $C>m$ and $s=m-1$ we can instead use just $m-5$ missing pairs from the tree. Thus for $m\ge5$
$$
   \frac{2A}{C}\le m-3+\frac8m.
$$
For the last case this uses $(m^2-3m+10)/(m+1)\le m-3+8/m$, since $m^2-5m+8>0$. At $m=4$ the same assertion follows from $A\le6$. For $m=2,3$ use $2A/C\le m-1$. The upper bound for $m\ge4$ increases with $m$. Applying (2)–(3) proves (1).

### 4.1. Better finite starting cases

[check_wp_defects.py](check_wp_defects.py) uses the tree generator of §7, without excluding nonlinear projections. In sizes $s=7,8,9$ it finds minimum defects $3,5,7$ among respectively $8019,50301,308367$ presentations, with $96,642,1695$ attaining the minima. In particular removing a defective leaf down to size nine gives at least $s-2$ defects for **all** $s\ge9$.

Put $B_m=m-3+c_m/m$ with $c_8=c_9=6$ and $c_m=4$ for $m\ge10$. We prove $2A/C\le B_m$ for $m\ge8$. The bounds increase and $B_8=23/4>4+8/7$, so the smaller sizes are covered. When $C>m$ and the largest tree has size $m$ or $m-1$, even the old estimate $(m^2-3m+10)/(m+1)$ suffices for $m\ge9$ since $m-9+4/m\ge0$. At $m=8$ this gives $50/9<23/4$. For largest size at most $m-2$ the bound $m-3$ still suffices.

Thus assume $C=m$ and largest tree size $s=m$ or $m-1$. There are at least the defects in that tree plus $m-s$ missing angles at its root. This gives at least $m-2$ missing pairs when $m\ge10$, at least six for $m=9$, and at least five for $m=s=8$. Inserting these in $2A\le m(m-1)-2\,\#\{\text{missing pairs}\}$ proves the desired estimates in these cases.

Only $m=8,s=7,A=24$ could violate the bound. Each root then has exactly six neighbours since none has more than six. The four missing pairs form a perfect matching. At any root $e$, the six neighbours form a coloured tree presentation with exactly three defects, all of which are missing pairs among the neighbours. The eighth triple $g$ must meet each of those six neighbours exactly once. By the exploration in §3 the whole support has at most eleven points, and the rooted tree already uses ten. Try every triple $g$ on eleven points for each of the 96 presentations with three defects. Only six extensions pass the six-intersection test. In all six, some prescribed projection fails to be a tree on seven points. The check omits the angle $eg$ even when $|e\cap g|=1$, so imposes no extra adjacency. This excludes the last case, proving the stronger bounds by (2)–(3). It also explains why the full-root calculation alone at $r=8$ would not suffice. The unassigned rate $6/7$ exceeds $23/27$.

## 5. Isolated flags when the source has fewer than $k-1$ triples

Work first in a **linear** system. For every retained angle require in addition that its two-point closure has fewer than $k$ triples and is tight, meaning each insertion after the starting angle uses exactly two old vertices. This discards $o(n^3)$ angles by [the tight closure lemma](many.tex), even after discarding entire small components touched by an exception. To recall the argument, the excess $h$ of a growth prefix of size $l$ is $l+3$ minus its span. Any subfamily of $j\ge2$ of its triples spans at least $j+3-h$ by keeping their order, since the first two span at least five and all later excesses can only decrease. If one triple belongs to $k-1$ distinct nonextendible angles with positive-excess closures, begin with one such closure. While below $k$ choose another with a new partner. Adjoining a whole such closure adds at most one vertex per new triple, by the subfamily estimate or the positive excess if only one triple was shared. A final truncated prefix adds at most one further vertex. This makes a witness through the initial angle. Thus only $O_k(M)$ nonextendible angles can have positive-excess closures. This is the one use of ambient linearity in this closure argument.

Take a source $K$ of size $\max(5,k-3)\le m\le k-1$. For a triple $f$ of $K$ write $R_f$ for the rows of its outside projection contributed by $K$, i.e. all outside points of neighbours in its member angles. Request a flag $(f,x)$ only when the following conditions hold, checking them in the family of $K$.

1. All other triples meeting $f$ are its neighbours in $K$, and $x$ is in the support outside $f\cup R_f$. Thus $x$ is isolated in the projection within this family.
2. Every member triple containing $x$ meets $R_f$.
3. There is a loose triangle of member triples other than $f$ with three outer tips $P\cup\{x\}$ for a pair $P\subset f$ and three inner vertices all in $R_f$. The triangle together with $f$ generates all member triples by two-point insertions.

Choose one such triangle per request. A request may be for a flag which is **not** isolated in the ambient projection.

### 5.1. Collision of requests

At a fixed flag $(f,x)$, different sources have disjoint $R_f$ by (2). In the triangle of one source the two triples through its tips on $f$ do not belong to any other requesting source there. Otherwise they would be neighbours of $f$ in both sources by condition 1. Its third triple consists of $x$ and two inner vertices, so it cannot belong to another source by condition 2. Hence all three triples lie outside the other family.

For $k=6$ consider requests with the **same** pair $P$. The two triangles are a prism of six triples on nine points, as in WP §4.1. At $k\ge7$ the pair need not be the same. Take **both triangles and $f$**. They give seven distinct triples on at most ten vertices, namely the six inner points, $x$, and the vertices of $f$. Grow one of the source families from its triangle and $f$ by condition 3. There are $m-4\ge k-7$ further triples outside the initial seven, each adding at most one vertex. This gives a witness of size $k$.

Each witness arises from only $O_k(1)$ collisions: at $k\ge7$ choose the two triangles, $f$ and the tips among its bounded data. At $k=6$ the pair $P$ determines $f$ by linearity. In either case a member angle of $f$ with a triangle triple identifies the source uniquely. Thus the number of colliding pairs is $O_k(N_k)$. Discard all requests participating in a collision, costing $o(n^3)$ requests. We may spend the entire requested flag once for $k\ge7$, or a third per request for $k=6$.

### 5.2. The outside flag may already be in use

If $(f,x)$ is globally isolated its value as a donor has zero edge cost. Otherwise choose a neighbouring triple $g$ of $f$ at $x$. Its angle belongs to a different component $J$. Explore $K$ first, then insert $g$, then explore $J$ from that angle. All this growth lies in the tight closure of the initial angle of $K$. In particular $g$ has exactly two old points, the point on $f$ and $x$. All subsequently inserted triples in the exploration of $J$ can use old points of $V(K)$ only from $f\cup\{x\}$: their two required old points come from the already explored part of $J$ and a third old point is impossible. No previously listed member of $K$ other than $f$ can be encountered in that exploration. The first such triple would have to meet $f\cup\{x\}$ twice, contrary to linearity and condition 1. Consequently $m+|{\cal H}_J|-1<k$, so
$$
                         |{\cal H}_J|\le k-m.                    \tag{4}
$$
This argument does not require $J$ to be retained. At most $o(n^3)$ requested flags in total belong to discarded components: a discarded angle uses at most four flags, and we have already imposed the multiplicity bound. Discard these requests as well.

Suppose $\lambda_d$ is an upper bound on the unadjusted rate $2A/(2A+C)$ of components of size at most $d$, with $\lambda_1=0$. In the computations below $d\le3$ for all sources, so $\lambda_2=1/2,\lambda_3=2/3$ suffice. Donors are never sources. For a component with $R$ requests let $w=R/3$ at $k=6$ and $w=R$ otherwise. For a nonsource put $w=0$. It suffices to bound the maximum of
$$
                  \frac{2A+w\lambda_{k-m}}{2A+C+w}.              \tag{5}
$$
Indeed allocate each donor's own constant rate to every one of its used flags and transfer requested mass **with that rate** to the source. It costs at most $\lambda_{k-m}$ per transferred unit by (4). The remaining donor mass still has its original rate. Unused flags have rate zero. The $o(n^3)$ request losses cost $o(n^3)$ in (3). This proves the claimed accounting without subtracting the same deficit twice.


## 6. The small linear computation

[check_wp_flags.py](check_wp_flags.py) constructs triple families from $012,034$ by inserting one fresh point with two old points forming an uncovered pair with a common neighbour in the shadow. This includes every possible growth of a tight linear angle component: in a loose triangle the new pair has the old angle centre as a common neighbour. Relabellings in [check_triples.py](check_triples.py) replace a family only by an explicitly permuted copy. Equality of output lists is therefore safe for merging, regardless of efficiency of canonical labelling. The checker recomputes all angle components and considers only those using the whole family. A component in the full system is still its own component in its induced triple family since all its links are witnessed internally. Other angles need not be members.

For each family the search examines all eligible $f,x$ and pairs of neighbours of $f$. A triangle witnessing condition 3 must have these two neighbours intersecting off $f$ and its remaining triple is forced by $x$ and their two remaining points. We verify its incidence counts, apply closure, and count the flag at most once. The entire computation through ten triples takes only the standard library and does not use a previous enumeration.

| $m$ | Generated representatives | Components using all triples | Largest raw rate |
|---|---:|---:|---:|
| 2 | 1 | 1 | $1/2$ |
| 3 | 1 | 1 | $2/3$ |
| 4 | 2 | 2 | $3/4$ |
| 5 | 3 | 3 | $18/23$ |
| 6 | 14 | 12 | $13/16$ |
| 7 | 72 | 42 | $32/39$ |
| 8 | 564 | 217 | $5/6$ |
| 9 | 5633 | 1222 | $16/19$ |
| 10 | 66698 | 7691 | $27/32$ |

The maximum after (5), with a binding $(m,A,C,R)$, is as follows.

| $k$ | Binding profile | Maximum rate | Rate divided by nine |
|---|---|---:|---:|
| 6 | $(5,9,5,2)$ | $54/71$ | $6/71$ |
| 7 | $(5,9,5,2)$ | $19/25$ | $19/225$ |
| 8 | $(6,12,6,2)$ | $25/32$ | $25/288$ |
| 9 | $(8,16,8,0)$ | $4/5$ | $4/45$ |
| 10 | $(9,21,9,0)$ | $14/17$ | $14/153$ |
| 11 | $(10,24,10,0)$ | $24/29$ | $8/87$ |

For the ten-triple layer call the function linear(11) in [check_wp_flags.py](check_wp_flags.py). A second computation [check_wp_cross.py](check_wp_cross.py) with argument 11 read the earlier layers of [cores.py](cores.py) generated by allowing **any** uncovered pair at an insertion. The layers have 1, 1, 2, 4, 19, 115, 1095, 13695 and 209420 families. It grouped angles by shared flags, searched all three-subsets for loose triangles and took vertex closure. It agreed on all spanning component counts, raw maxima and final maxima. The two routes share the old vertex relabelling routine in their generation history.

The zero in a binding profile means the stated test requests nothing there. It does not certify local optimality. The estimates at $k=7,8,9,10,11$ depend on this finite computation. The first is not a typo: a stronger *upper bound* for seven triples than the displayed one for six is consistent with both true limiting densities being unknown.

## 7. A weighted refinement without linearization at seven and eight

Use §3 in a general simple system. Give every incidence $v\in e$ weight one except when $e$ contains exactly one repeated pair. In that case give weight $1-t$ at its two endpoints and $1+2t$ at the remaining point. Repetition refers to the current trimmed system. The sum per triple stays three. Squaring the weighted vertex degrees and summing gives
$$
          9M^2/n\le\sum_K 2\sum_{\{e,f\}\in K}
                    w_e(e\cap f) w_f(e\cap f)+o(n^3),            \tag{6}
$$
where the notation evaluates the weight at the single intersection vertex. The omitted terms have bounded weights and the same count control as in (3).

For $r=6,7$ all retained groups except the profiles $(m,A,C)=(6,13,6)$ and $(7,18,7)$ respectively have raw rate at most $(r-2)/(r-1)$. Indeed apply §4 for smaller $m$, or if all trees have size at most $r-1$ use their sizes directly. Otherwise a full root exists and the defect bound gives $A\le\binom r2-(r-4)$. If $C>r$ use $C\ge r+1$, and otherwise the next smaller $A$ suffices. The resulting weighted rate is at most $(1+2t)^2(r-2)/(r-1)$.

For an exceptional profile $2A>m(m-2)$, so there is a triple having $m-1$ member neighbours. Since $C=m$ their projection is connected, a full tree. It lifts to the entire family on $m+3$ points. The family is sealed: another triple meeting its support twice would create a witness containing its angles. Every repeated pair within its triples can therefore be identified from the template alone.

Enumerate unlabelled trees by starting with the one-vertex tree and attaching a leaf at every possible vertex in each successive size. Compare rooted trees by their sorted lists of rooted child codes and use the minimum over roots. Such a code determines the unrooted tree by recursion. Try all three colours at every edge. [check_wp_flags.py](check_wp_flags.py) recovers the following exceptional presentations, not quotiented by permutations of the three root points. All projections are connected on their nonisolated vertices in these cases. The counts sum to 126 of 1,458 and 90 of 8,019 respectively.

| $r$ | Triples with a repeated pair | Presentations |
|---|---:|---:|
| 6 | 0 | 12 |
| 6 | 2 | 18 |
| 6 | 4 | 96 |
| 7 | 6 | 90 |

In every nonlinear case each such triple has just one repeated pair, and its remaining vertex is private in the family. Hence every incidence counted in (6) on that triple has weight $1-t$. For the linear presentations at $r=6$ there are at least two requests satisfying §5. Their flags are **globally isolated** by sealing. Collision counting for $k=7$ uses the seven actual triples including $f$, so works even in this simple host: the witness determines $f$ and each source via an angle, and distinct sources have disjoint used flags. Thus in those presentations we may use the denominator $2A+C+2$, with only $o(n^3)$ total error. No other group spends those isolated flags.

For $r=6$ set $t=1/300$. The largest exceptional rate divided by nine is $973/10800$, occurring with two weighted triples, each of degree four and not adjacent to the other. The ordinary-group upper bound divided by nine is $22801/253125$, smaller. For $r=7$ take $t=1/1400$. In each exceptional presentation six angles have one weighted endpoint and twelve have two. The exceptional rate divided by nine is
$$
              \frac{2(6(1-t)+12(1-t)^2)}{43\cdot9}
                         =\frac{2936501}{31605000}.
$$
The ordinary bound divided by nine is $491401/5292000$, smaller. This proves the two simple refinements. They are strict compared with WP, independently of whether simple hosts can be linearized for these $k$.

## 8. Four and five triples

After §2 all asymptotic statements here may be proved in linear systems. At $k=4$ the bound and the equality kernel are WP Lemma 1 and Proposition 1 with $o(n^3)$ errors. Their reciprocal counts and angles with more than one cross have bounded multiplicity per witness. The argument and its Ramsey use are in [half cap](../half-cap.md).

At $k=5$ use §3. Every full tree of four vertices at a retained root yields a sealed four-triple family on seven points. The $o(n^3)$ discarded angles have at most four times as many outside flags, so WP (6)–(7) hold to $o(n^3)$ with isolated vertices included. All full families with only pairwise intersections are sails, with one star and three path projections. Non-sail full families contain a disjoint pair, so the two-triples flag charge in WP (9) works on the retained trees. In WP (10) a reciprocal outside the retained components must touch a discarded angle: its two additional triples join the two original arms in opposite positions. Each angle in a linear system has at most four joins and boundedly many orientations, so there are $o(n^3)$ such reciprocals. The shadow triangle identity (11) is exact without freeness, and each summand is at most three. Consequently all of WP (9)–(11) hold with $o(n^3)$ error and the same constants. Their §§5.2–5.3 apply to the limits without changing $\epsilon_5$. In a tripartite system no sail is possible, and the WP §4 argument at $r=4$ on sealed retained trees gives the same $5/63$. These are transfers of the published arguments, not new numerical coefficients.

## 9. What this does not prove

The simple estimates for $k\ge7$ use bounded codegree after trimming and a separate accounting of adjacent projections. They do not prove $b_k=b_k^{\rm lin}$, and do not claim a counterexample to that equality. A proof only for linear hosts would not have justified the simple estimates. Conversely the asymptotic upper bounds on exactly free systems alone do not automatically imply a cubic number of witnesses. The error estimates above are needed at each transfer. None of the displayed one-colour coefficients is a solution of BES at arbitrary positive density.

# A uniform gap in the Pasch criterion for partial triple systems

[PROOF, provisional hand proof for independent audit] This rules out the equality sequence of [missing incidences](missing-incidences.md), including arbitrary marks. The last step uses components of an ordinary dense graph built out of actual matchings. The proof does not need the quantitative intersection bound, a design completion theorem or an exact group action.

## 1. Statement

There is an **absolute** $\xi>0$ with the following property. In any linear triple system on $n$ points, mark any set of blocks and let $P_j$ count Pasches with exactly $j$ marks. Put
$$
                 W=23P_1+25P_2+26P_3+26P_4 .
$$
If
$$
                         24W/n^3 \ge 16/3-\xi,                     \tag{1}
$$
then every fixed finite $q$-colouring of the marks gives $\Omega_q(n^3)$ monochromatic sets of four distinct marked blocks spanning at most seven points. In particular with all blocks coloured it suffices to have
$$
                        24P/n^3 \ge 8/39-\xi/26.                  \tag{2}
$$
Here $P$ counts all Pasches. The thresholds refer to the ambient Pasch count. We obtain no explicit value of the improvement and no improvement of the uniform full-system threshold $5/26$ by this argument.

We prove the stronger colour-free assertion that for some absolute $\xi,c>0$ and all sufficiently large $n$, (1) gives at least $cn^3$ hit six-line copies or ordered marked local triangle density at least $c$. Here and below a hit means a copy with at least one mark. A six-line copy is a Fano plane minus one line, possibly with the last line also present. The local graphs $G_t$ have an edge $ab$ when the matchings of $a,b$ make an alternating square at $t$. A marked triangle requires at least one marked matching edge at $t$ among its three letters. Use the full denominator $n^4$. The implication to (1)–(2) then uses [Fano roots §§1–3,7,12](fano-roots.md) and [local triangles §6](../local-triangles.md), with partite removal there. The gap below is independent of the constants in that palette transfer.

Suppose this stronger assertion fails. By choosing both proposed constants tending to zero, take a sequence of orders tending to infinity with $24W/n^3\ge16/3-o(1)$ and both exceptional densities tending to zero. Select **all good hit Pasches** in the original host. Good means contained in no six-line copy. Keep this same selection even when restricting. All subsequent passages to subsequences preserve the hypotheses.

## 2. Equality forces marked swaps at holes

Write $H$ for the symmetric zero-diagonal adjacency matrix of uncovered pairs, $S_w=N_H(w)$, and $P_a(t)=a*t$ for the third point when this pair is covered. The same symbol with a numerical subscript in the statement counts Pasches. Each translation is a partial involution. The marked three-square flags $C_{\mathcal M}$ of [missing incidences §5](missing-incidences.md) are $o(n^3)$, by the edge-disjoint triangles argument of [Fano roots §7](fano-roots.md). Indeed for each $t$ use three copies of the letters with the first restricted to marked matching edges at $t$, and apply triangle removal to the resulting graphs.

Retain the full deficits $D_1,D_2$ of [Pasch inheritance §1](pasch-inheritance.md), and the unmarked-corner cost $b_u$ on uncovered opposite pairs. With $V,\alpha$ of missing incidences §§3,6, the precise inequality needed is
$$
 \frac{24W+6D_1+4D_2+(4/3)b_u}{n^3}+\frac{27}{49}V
 \le \frac{16}{3}+32\sqrt{\alpha/3}
                +\frac{36C_{\mathcal M}+1872F_{-,\mathcal M}}{n^3}.
                                                                  \tag{3}
$$
To check the substitution, twice (1) of Pasch inheritance gives
$624p+6D_1+4D_2=30M+36n_3+128r-10L$.
Use $36n_3\le36C_{\mathcal M}+12b_c$, subtract $12(b_c+b_u)$ to obtain $24W_g$ in place of $624p$, and use $128r=16n^3 x+(32/3)b_u$. The remaining steps are exactly [missing incidences (9)–(11)](missing-incidences.md). In particular the weights on the unmarked corners of uncovered opposite pairs are $2/3$, so $\alpha=o(1)$ by the marked local triangle hypothesis. No assumption that $n_3=o(n^3)$ is used for this marked statement.

It follows that $V=o(1)$ and $D_1+D_2+b_u=o(n^3)$. Also $Z'\le D_2$ for the flags with just one or two missing letters off selected triangles. The derivation of [missing incidences (12)](missing-incidences.md) applies with the weighted $R_t$. Explicitly the nearly constant normalized degrees $1/9+o(1)$ and equality in the graph comparison give $T-e=o(1)$. On typical triangles the sum of the three edge deficits is at least $2/3-o(1)$ minus the conditional violation. Integrating gives $(1/3+o(1))e\ge(2/3-o(1))T-o(1)$ since each typical edge has codegree at most $1/9+o(1)$ and the mean violation is small. Thus $T+e=o(1)$. We obtain the following properties.

* Almost all vertices have $|S_w|=(1/9+o(1))n$, and $H$ has $o(n^3)$ triangles.
* Apart from $o(n^3)$ triples $(a,b,t)$ with $ab$ a hole and both translations at $t$ defined, $P_aP_b t=P_bP_a t$ on an actual selected square, with at least one of the two matching edges at $t$ marked. Indeed any other such triple loses at least $1/3$ in the edge deficit.
* For almost every $w$, the system on $S_w$ is nearly complete, meaning all but $o(n^2)$ of its pairs are covered there. A missing pair there costs either a triangle of $H$ or a block with two missing letters at $w$, counted in $Z'$.
* For almost every $w$ there are only $o(n^3)$ triples $(a,b,t)$ with $a,b\in S_w$, $t\notin S_w$ and **any** alternating square of $a,b$ at $t$. Indeed omit $t=w$. Except on $o(n^4)$ quadruples both $aw$ and $bw$ give the marked swaps just obtained, because $at,bt,wt$ are covered. An $ab$ square would now give a marked triangle at $t$. This argument works even for an unselected $ab$ square.

All assertions with almost every index can be made simultaneous with uniform vanishing tolerances on the retained indices, by averaging.

## 3. A point bound inside every typical neighbourhood

Put $U=S_w$ for a typical $w$, $m=|U|$. Use only the selected Pasches lying wholly in $U$. The two nonnegative deficits computed internally satisfy $D_i(U)=o(n^3)$ by [Pasch inheritance (2)](pasch-inheritance.md), since there are $o(n^2)$ ordered products leaving $U$. Write $p$ for the size of this restricted family in this section and $p_t$ for its point counts. We claim
$$
                   p_t\ge m^2/24-o(n^2)
      \quad\text{for all but }o(n)\text{ points }t\in U.            \tag{4}
$$
We give the incomplete-system verification to avoid any assumptions on colours after editing.

Use free triples and arrows from [Pasch orientations §§2–3](pasch-orientations.md), retaining only triples with all three pairs covered internally. At most $o(n^3)$ triples are discarded by the latter test. The freeness test at each flag and the prohibition on reverse arrows use only the displayed blocks and hold on these triples. For the internal counts $n_i$ of flags off selected triangles with $i$ selected squares, the number $F$ of retained free triples and the number $J$ of their arrows satisfy
$$
           3F=3n_0+2n_1+n_2+o(n^3),\qquad
           J=2n_1+2n_2+o(n^3).
$$
Indeed each absent square pair at a flag off triangles supplies one free triple with the given outside point and outdegree $i$, except for the discarded triples. Each discarded triple accounts for at most three such flags. Hence $3F-J=3n_0-n_2+o(n^3)=D_1(U)+o(n^3)$, since the total missing incidence count is $o(n^3)$. So almost every $t$ is in only $o(n^2)$ retained free triples with no arrow between the other two points.

At such a typical $t$, at least $m^2/2-8p_t-o(n^2)$ retained free triples contain $t$, using the eight non-block triples per point in a Pasch and averaging the discarded triples. At most $4p_t$ have the arrow between the other two points. This arrow uses a square with $t$ as a leaf letter, and such a flag determines the arrow by the absent pair involving $t$. There are at most four such square incidences per Pasch using $t$ by its unique opposite pair involving $t$. This proves (4). All errors are in full point and triple denominators. In particular (4) fails at only $o(n^2)$ incidences $(t,w)$ with $t\in S_w$.

## 4. Finitely many types for the holes

For uniform ordered pairs $(a,b)$ of points, use the normalized real $L^2$ inner product. Define
$$
 f_t(a,b)=1_{\{ab\in G_t\}},\qquad g_w(a,b)=H(a,w)H(b,w),
       \qquad K(t,w)=\langle f_t,g_w\rangle.
$$
Both vector families have norm at most one. For all but $o(n^2)$ pairs,
$$
  H(t,w)=1\ \Longrightarrow\ K(t,w)\ge1/486-o(1),
  \qquad
  H(t,w)=0\ \Longrightarrow\ K(t,w)=o(1).                         \tag{5}
$$
In the first case each Pasch of (4) supplies the two opposite pairs avoiding $t$ in both orders. These records are distinct, since the two opposite letters and square vertex recover the whole Pasch. Thus $n^2 K(t,w)\ge4p_t$. In the second case use the last property of §2. This gives a positive separation on the original denominator even if the labels of the individual witnesses vary.

Keep $n-o(n)$ typical vertices $t$ for which (5) holds except on $o(n)$ choices of $w$ and all the neighbourhood assertions of §2 hold uniformly. For **every** pair $i,j$ of retained vertices the distance
$$
                   d(i,j)=|S_i\triangle S_j|/n
$$
is either $o(1)$ or at least $1/9-o(1)$, with uniform errors. To see this, set $R=S_i\cap S_j$. If $|S_i\setminus R|$ is linear, some point $v$ there has almost every product with $R$ in $S_i\setminus R$. Indeed nearly all pairs of $S_i$ are covered internally, and a product in $R$ with an input in $R$ would give an internal pair of $S_j$ with product outside $S_j$. There are only $o(n^2)$ such pairs. Injection by $P_v$ gives $|R|\le|S_i\setminus R|+o(n)$. This proves the alternative, uniformly by taking any violating sequence of pairs. For example $d(i,j)<1/20$ now defines an equivalence relation for large orders by the triangle inequality.

There are boundedly many equivalence classes. Here are details of the dimension bound. For representatives of different classes,
$$
    \|K(i,\cdot)-K(j,\cdot)\|_{L^2(w)}\ge c_0,\qquad c_0=1/2500
$$
for large $n$, by (5) and the distance bound. Define $Tf(w)=\langle f,g_w\rangle$ on the normalized spaces. The sum of squared singular values is $\mathbb E_w\|g_w\|^2\le1$. Project onto the right singular vectors with singular values at least $c_0/4$. The dimension is at most $16/c_0^2$, and the discarded operator has norm at most $c_0/4$. Thus projected representatives $f_i$ are in the unit ball with pairwise distances at least $c_0/2$, using $\|T\|\le1$. The disjoint balls of radius $c_0/4$ give an absolute bound on their number. No regularity or independent-neighbourhood model has been assumed.

Pass to a subsequence with a fixed number of classes and convergent class proportions, dropping classes of limiting proportion zero. They and the previously exceptional vertices cost $o(n)$ points. On any two remaining classes, including a class paired with itself, $H$ is within $o(n^2)$ entries of a constant bit. Indeed two independent entries on that product differ with probability $o(1)$ by first changing the row and then the column, using the within-class distance and symmetry. Pass to fixed bits. Degrees and triangle counts give a finite simple triangle-free graph on the classes with positive vertex masses summing to one and total neighbour mass $1/9$ at every vertex. In particular there is an edge. A diagonal bit one would itself give cubic triangles.

## 5. Two adjacent classes

Fix adjacent classes $X,Y$. For a class $X$ write $N_X$ for the union of its neighbouring classes. Every member $a\in X$ satisfies $|S_a\triangle N_X|=o(n)$ uniformly, since the mean error is small and within-class distances vanish. The same holds in every class. Distinct classes have neighbourhoods with symmetric difference at least $(1/9-o(1))n$, and their sizes are all $(1/9+o(1))n$.

The following two consequences concern the **single class** $X$.

1. Almost all pairs $a,b$ of $X$ have their product in $X$. They are almost all covered by the diagonal bit. A covered pair with product $z$ in a different retained class has $\Omega(n)$ witnesses $w\in S_a\cap S_b\setminus S_z$, by the uniform distance separation and equal neighbourhood sizes. Each gives a pair in $S_w$ whose product is outside. Summing contradicts §2 if there are $\Omega(n^2)$ such pairs. Products at a discarded point cost only $o(n^2)$ pairs by linearity.
2. There are only $o(n^3)$ alternating squares specified by $a,b\in X$ and an input $t$ outside $X$. For a retained exterior class the same $\Omega(n)$ witnesses in $S_a\cap S_b\setminus S_t$ now contradict the last property of §2 in aggregate. Discarded inputs cost $o(n^3)$.

Put $E$ equal to the union of the retained classes outside $N_X\cup N_Y$. As the two neighbour sets are disjoint, $|E|=(7/9+o(1))n$. Also $X,Y$ lie outside $E$. Almost all $(a,y,t)\in X\times Y\times E$ satisfy
$$
             P_aP_y t=P_yP_a t                                   \tag{6}
$$
on actual paths by §2 and the limiting bits. In addition $P_a t\in E$ for all but $o(n^2)$ pairs $(a,t)$, and likewise for $P_y$. For clarity, in a successful triple the point $u=P_a t$ has covered pairs to **both** $a$ and $y$. If $u\in N_X$, the exceptional covered pairs $(a,u)$ determine $t$ and cost $o(n^3)$ triples. If $u\in N_Y$, use $(y,u)$ and the choice of $a$ to determine $t$, with the same bound. Discarded $u$ have negligible load as well. This proves the claim without discarding a positive fraction of any matching on average.

On $E$ retain the edges of each of these partial involutions lying wholly in $E$, fixing the remaining points to get genuine involutions $\sigma_a,\sigma_y$. Only $o(n^2)$ positions are filled on each family in total. Equation (6) persists apart from $o(n^3)$ triples since each intermediate point has a unique inverse under the first step. In what follows the filled positions are used only for the permutation argument. For typical labels all have $o(n)$ such positions, so any fixed bounded word in typical labels differs from the actual path on at most $o(n)$ starts by the union bound and injectivity.

## 6. Components of the $Y$-matchings

Use the simple graph on $E$ joining $t$ to $\sigma_y t$ for every $y\in Y$ when the endpoints are distinct. These edges have unique labels by linearity, and the graph has degree $|Y|-o(n)$ at all but $o(n)$ vertices. A subset has negligible boundary if its edge cut is $o(n^2)$, equivalently if its indicator changes on $o(n^2)$ pairs $(y,t)$.

After passage to a subsequence there is a partition of $E$ into a fixed number of linear-size parts $K_1,\ldots,K_k$ of negligible boundary such that **every** subset of negligible boundary, also on any further subsequence, differs from a union of parts in $o(n)$ points. To construct it, take the largest attainable number of linear-size parts of negligible boundary on a subsequence. This number is finite. Each part must have size at least $|Y|-o(n)$ by the typical degree bound and averaging its cut over its vertices. If a subset violates the conclusion on a further subsequence, it splits some part into two linear pieces after another extraction. Both new cuts are negligible, contradicting maximality.

Retain all but $o(n)$ typical letters $a\in X$ for which (6) fails at $o(n^2)$ pairs $(y,t)$ for the filled permutations, and with $o(n)$ filled positions. The image of each part under $\sigma_a$ has negligible boundary. Indeed compare its indicator at $t,\sigma_y t$ by applying $\sigma_a$ to both inputs, using commutation except on the exceptional pairs and changing variables to $\sigma_a t$. So $\sigma_a$ permutes the parts up to $o(n)$ points. To see the permutation assertion, the images are disjoint, linear in size and exhaust $E$, so their approximating unions must be disjoint nonempty unions covering all $k$ parts. Write the resulting involution on indices as $\pi_a$.

For any two bounded words $U,V$ in typical $X$ letters the agreement set
$$
                          \{t\in E:Ut=Vt\}
$$
also has negligible boundary. Each word commutes with $\sigma_y$ except on $o(n^2)$ pairs by moving the latter past each letter and using bijectivity at every intermediate step. Where both tests succeed, membership is unchanged by $\sigma_y$ since it is injective. Thus on each part agreement holds on $o(n)$ points or on all but $o(n)$ points. All these estimates are uniform for a fixed length bound. Otherwise one could choose a violating sequence of letters or words on a subsequence, contradicting the partition property. Neither an exact commutation relation for all letters nor a uniform estimate for growing words is required.

## 7. The triangle test contradicts the component action

Consider a typical ordered pair $a,b\in X$ and its block $B=\{a,b,c\}$, $c=a*b\in X$. The following properties hold simultaneously for all but $o(n^2)$ such pairs.

* All three letters are typical in §6, since any letter occurs in $O(n)$ pairs in any role.
* On $E$, $\sigma_a\sigma_b t=\sigma_b\sigma_a t$ at only $o(n)$ points. Indeed a genuine equality through distinct letters at such a point gives a square, excluded in mean by §5 part 2. A degenerate two-step return would force equal letters by linearity. Filled positions cost $o(n)$ points.
* Let $T_B$ denote the vertices on selected triangles in the graph outside $B$ of [Fano roots §6](fano-roots.md). For all but $o(n)$ points $t\in E$,
$$
                       t\in T_B\quad\text{or}\quad
                       \sigma_a t\in T_B.                         \tag{7}
$$

To prove (7), sum over these blocks and $t\in E$. Flags with a missing letter have negligible count by the limiting bits. Flags with any alternating square have negligible count by §5 part 2, since a pair specifies its block. Off the selected triangles all three letters are then present and isolated in the selected square graph. Except at $o(n^3)$ flags, $D_1=o(n^3)$ ensures a group of incoming leaves at each letter, in particular at $a$. The source square on $a,a*t$ through another member of $B$ is a selected Pasch giving a triangle through $a*t$ in the graph outside $B$. Explicitly if its vertex is $b$, write $c=a*b$ and $z=(a*t)*b$. The other two edges besides $B$ and $\{a*t,b,z\}$ are $\{a,z,u\}$ and $\{a*t,c,u\}$ for one $u$, giving triangle $a*t,z,u$ with edge colours $b,a,c$. Interchange $b,c$ if needed. This is the leaf map of Fano roots §9 read backwards. Average and discard the negligible filled positions to obtain (7).

We first show that for every part $K_i$ only $o(n)$ letters of $X$ fix its index. Otherwise take a typical pair $a,b$ both fixing it. By (7), $T_B$ contains at least $|K_i|/2-o(n)$ points of $K_i$, since $\sigma_a$ preserves it up to $o(n)$ points. At each triangle vertex some order $d,e,f$ of $a,b,c$ has
$$
                         \sigma_d\sigma_e t=\sigma_f t.           \tag{8}
$$
All three triangle edges are actual, and except at $o(n)$ starts the steps stay in $E$. Hence for some fixed order (8) holds on a positive proportion of $K_i$ and by §6 on almost all of it. It follows that $\pi_c$ fixes $i$ as well, by comparing the two endpoint indices in (8) when $\pi_a,\pi_b$ fix $i$. All three letters thus preserve this part up to negligible error. On that part their restrictions are involutions up to negligible error. Taking inverses in (8) and using these involutions gives $\sigma_e\sigma_d=\sigma_f$ there up to $o(n)$ exceptions. Thus **all three pairs commute** there, since the third letter is the product of the other two. Formally one may fix the $o(n)$ points leaving $K_i$ in each restricted matching, compare the resulting involutions in Hamming distance, and use invariance under inversion and composition. This contradicts the second property of the typical pair.

There are only finitely many parts. Consequently almost every letter of $X$ has **no** fixed component index. Choose a linear-size subfamily on which $\pi_a$ is a common involution $\pi$ without fixed indices. Choose a typical pair $a,b$ in this subfamily with $c=a*b$ also having no fixed index. The last condition removes only $o(n^2)$ pairs. By (7) there is a positive proportion of triangle vertices in $E$. Thus some order in (8) holds at least once with all component transitions correct. If the single letter on the right is $c$, then $\pi_c$ fixes the input index by $\pi^2=1$. Otherwise the equation is $\pi\pi_c(i)=\pi(i)$ or $\pi_c\pi(i)=\pi(i)$, also forcing a fixed index for $\pi_c$. This is a contradiction.

This proves the colour-free assertion and hence (1)–(2). The forcing in (7) only requires the leaf deficit. The other deficit was needed to make the mixed missing incidences negligible in §2. The argument does not assert that a partial permutation at a hole can be completed while preserving all of its commutation relations.

## 8. Checks and a further consequence

[DATA] [Finite checker](check_hole_components.py) checked 6,078 flags in 30 selections, including 138 triangle conclusions of the incoming-leaf test. In 5,160 kernel entries there were 162 positive restricted point counts for testing $n^2K\ge4p_t$. Isolated points were added to include tests where the whole original system is a hole neighbourhood. For one or two perfect matchings on four or six vertices it enumerated commuting involutions and checked 411,408 component tests. In 2,880 repeated-permutation tests the fixed index was the **other** index, so the distinction in §7 is needed. The exact test does not certify the cut argument for approximate actions.

[Lean 4.36](PaschOrientations.lean) checks eleven reductions across this note, [Pasch orientations](pasch-orientations.md) and [Pasch intersections](pasch-intersections.md), including two exact involution implications using no axioms. The other axiom lists contain only the permitted ones. These checks do not formalize the combinatorial comparisons, the dimension bound, the asymptotic partition or the removal theorems.

Both branches of the colour-free alternative now give the stronger [simultaneous grid consequence](pasch-grids.md) via the BES session's three-bracket transfer.

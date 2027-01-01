# Alternating matching partitions give polylogarithmic comparison length

[PROOF, provisional, priority independent review] We strengthen the length at arbitrary fixed positive density in [owner words](../owner-words.md). The argument is finite. After the initial packing, the main inputs are a weighted graph partition and a one-sided regularity argument proved here. The cost exponent can be extremely large. Nothing below makes a fourth entry at the tips.

## 1. A metric statement

Let $E\subset X\times Y\times Z$ be a partial Latin table, each part of size at most $n$, with at least $\delta n^2$ entries, $0<\delta\le1$. Use extended pseudometrics on the three axes satisfying, for any two entries,
$$
            d_Z(z,z')\le 2+d_X(x,x')+d_Y(y,y')                     \tag{1}
$$
and its rotations. Suppose $X,Y$ have partitions into at most $m$ classes each of diameter at most $D$, where $m\ge1$. There is no initial condition on the $Z$ partition. Use only the vertices of the table.

There are constants $c_\delta>0,C_\delta<\infty$ with the following conclusions. Put
$$
          h=n/m,\qquad L=C_\delta(D+2)(1+\log m)^{C_\delta}.
$$
If $h$ is sufficiently large in terms of $\delta$, there are at least $c_\delta n^2 h$ distinct missing triples $(s,t,z)$ with owners
$$
                  (a,t,z),\qquad(s,b,z),\qquad(s,t,u)
$$
in $E$ and $d_X(s,a),d_Y(t,b),d_Z(z,u)\le L$. All such triples are missing in any partial Latin extension on the same vertices. The three pairs of tip vertices can each be required to occur as tip pairs in at least $c_\delta h$ of the resulting loose triangles. A weighted version below supplies a family of $\Omega_\delta(n^2)$ with disjoint sets of three owners, including $\Omega_\delta(n)$ with disjoint vertex sets.

The order of the matching partitions matters. We will use nested row classes $i\subset I$ and column classes $j$. For an entry in $i\times j$ a further row class can use $i,j$, but its column class must use just $I,j$. The proof constructs such a column partition.

## 2. A coarsening with few separated arms

Fix a row partition $\mathcal X$ and a current column partition $\mathcal Y$, each of size at most $m$. Use $i(x)$ for the row class containing $x$. Given $\epsilon>0$, there is a coarsening $\mathcal Y'$ such that
$$
 \sum_{z,i}\frac1{|i|}
 \sum_{\substack{(x,y,z),(x',y',z)\in E\\x,x'\in i}}
         1_{\mathcal Y'(y)\ne\mathcal Y'(y')}\le\epsilon n^2 .     \tag{2}
$$
If the current diameters are at most $D'$, the new diameters are at most $(D'+2)O_\epsilon(1+\log m)$. The same assertion holds with the two axes interchanged.

Form a symmetric weighted graph on the current column classes by putting in all the ordered contributions in (2), without its last indicator. The total directed weight is at most $n^2$, since for each first entry there are at most $|i|$ partners. Loops are allowed. In the remaining induced graph choose a vertex of largest remaining weighted degree, and take successive balls in the positive-edge graph. With volume defined by the remaining degrees, some ball $B$ of radius at most $\lceil\log(m)/\log(1+\epsilon/2)\rceil$ satisfies
$$
          \operatorname{vol}(B^+)\le(1+\epsilon/2)\operatorname{vol}(B).
$$
Here $B^+$ increases the radius by one. This follows by growth from a vertex of volume at least the total divided by $m$. If the total vanishes, use singleton balls. The weight crossing the cut, in both directions together, is at most $2\operatorname{vol}(B^+\setminus B)\le\epsilon\operatorname{vol}(B)$. Remove $B$ as one new class and iterate. Removed volumes sum to at most the initial total. Each adjacency joins representatives at distance at most $2+D'$ by (1), and connecting two representatives in any old class costs at most $D'$. The ball diameter bound follows along the two paths to its center.

Here is a consequence valid simultaneously for any subsequent choice of local partitions. Write $j$ for the new column classes. For each $(i,z)$ select a preferred $j$ maximizing the number of these arms, breaking ties arbitrarily. Apart from at most $(v+\epsilon/v)n^2$ entries, each entry has the preferred $j$ for its $i,z$. Indeed discard groups with fewer than $v|i|$ arms, at cost at most $vn^2$. If a group has $b\ge v|i|$ arms and largest class size $b_*$, its contribution to (2) is at least $b(b-b_*)/|i|$.

For each $i,j$ now partition $i$ into arbitrary classes $A$. At all but $(v+\epsilon/v+\tau)n^2$ entries $(x,y,z)$,
$$
      |\{s\in A(x): (s,b,z)\in E\text{ for some } b\in j\}|
                             \ge\tau |A(x)| .                     \tag{3}
$$
For each $i,z$ charge only the partition for the preferred $j$. All its deficient classes together cost at most $\tau|i|$ arms. There is no factor for the number of classes. Applying the transposed assertion when coarsening the row partition to $\mathcal I$ using these $j$ gives, except at the same numerical allowance,
$$
      |\{t\in B(y): (a,t,z)\in E\text{ for some } a\in I\}|
                             \ge\tau |B(y)| .                     \tag{4}
$$
Here the partition of $j$ into $B$ may depend on $I,j$. It cannot additionally depend on the finer row class $i$. No independence between the two exceptional sets is needed.

## 3. Regularity with one common column partition

Use the Boolean $XY$ projection $F$ of $E$. Fix a column set $j$ and row sets $i$ partitioning a larger set $I$. Throughout this section averages on any one set are uniform. For $S=i$ or $I$ define
$$
      K_S(y,t)=\mathbb E_{x\in S}F(x,y)F(x,t)\qquad(y,t\in j).
$$
The kernel acts with normalized average on $j$, with Hilbert-Schmidt norm $\|K\|_2^2=\mathbb E_{y,t\in j}|K(y,t)|^2$ in squared form. In particular $K_I$ is the $|i|/|I|$ mixture of the $K_i$.

For any $0<\alpha<1/2$ there are $\xi>0$ and $N<\infty$ depending only on $\alpha$ with this property. There is a partition of $j$ into at most $N$ sets $B$, common to all $i$. For **each** $i$ with $\|K_i-K_I\|_2\le\xi$ there is a partition of $i$ into at most $N$ sets $A$ such that all but $\alpha |i||j|$ area is in $\alpha$-regular pairs $(A,B)$. Regular means that densities of all subrectangles on at least fraction $\alpha$ on both sides differ from the pair density by at most $\alpha$.

To prove this, for a column partition $\mathcal B$ of size $b$ write $P_{\mathcal B}$ for conditional expectation on its sets and define
$$
    \mathcal E_S(\mathcal B)
       =\mathbb E_{x\in S}\|P_{\mathcal B} F(x,\cdot)\|_2^2
       =\operatorname{tr}(P_{\mathcal B} K_S)\in[0,1].
$$
Set $g=\alpha^5/2$. Group the rows of any $i$ by their densities on all $b$ column cells quantized into intervals of width at most $\sqrt g$. This makes at most $a(b)=\lceil1/\sqrt g\rceil^b$ row cells. The squared norm of the step projection on this row partition and $\mathcal B$ is at least $\mathcal E_i(\mathcal B)-g$ by variance within these intervals.

If pairs failing regularity cover more than $\alpha$ of the area, choose one pair of witnessing subsets in each failing pair. Refine both partitions by all witnesses. The step energy rises by more than $\alpha^5$: on each bad pair the squared difference from its old mean contributes at least fraction $\alpha^2$ times $\alpha^2$ of the pair area, by Jensen on the witness rectangle. The refined column partition $\mathcal B'$ has size at most $b 2^{a(b)}$. Dropping all row averaging only increases its energy, so
$$
          \mathcal E_i(\mathcal B')-\mathcal E_i(\mathcal B)>g.
$$

Start from one column cell and, while possible, choose any such refinement of size at most $b 2^{a(b)}$ raising $\mathcal E_I$ by more than $g/2$. The size bound here applies to **any** refinement, with no row partition prescribed. There are at most $\lceil 2/g\rceil$ rounds since energy is at most one. Let $N$ bound the sizes encountered, the row counts above and one further allowed refinement, by iterating the same finite recursion. Take $\xi=g/(2\sqrt N)$. At stopping, any contrary $i$ would give
$$
  \left|\operatorname{tr}\big((P_{\mathcal B'}-P_{\mathcal B})(K_i-K_I)\big)\right|
              \le\sqrt N\,\xi\le g/2,
$$
since the projection difference is an orthogonal projection of rank at most $N$. The resulting increase for $I$ would contradict stopping. This proves the common-column assertion. Only Gram proximity is needed across the subblocks. No assumption on their relative sizes is used.

## 4. Paying for the Gram approximation

For any partitions of rows and columns write
$$
       \mathcal C(\mathcal X,\mathcal Y)
          =n^{-2}\sum_{i,j}|i||j|\,\mathbb E_{y,t\in j}
                           \left(\mathbb E_{x\in i} F(x,y)F(x,t)\right)^2 .
$$
This is between zero and one and equals the expression with rows and columns interchanged by counting four corners with repetitions. Thus it is nonincreasing under coarsening either partition by Jensen. In particular when coarsening the rows $i$ into $I$ while holding $j$ fixed, its decrease is exactly
$$
              n^{-2}\sum_{i,j}|i||j|\,\|K_i-K_{I(i)}\|_2^2,       \tag{5}
$$
where each kernel is calculated on that $j$.

Take $\tau=v=\delta/100$, $\epsilon=v^2$, $\alpha=\tau/2$, and use $N,\xi$ from §3. Starting at the two given partitions, run rounds of §2. First coarsen the columns using the current rows, then coarsen the rows using the new columns. Within $\lceil100/(\delta\xi^2)\rceil+1$ rounds there is a round with row decrease at most $\delta\xi^2/100$. Keep its old rows $i$, intermediate columns $j$ and new rows $I$. The diameter bound from §2 iterated this many times is at most $(D+2) C_\delta(1+\log m)^{C_\delta}$. By (5) all but $\delta n^2/100$ area satisfies the hypothesis of §3. Use its partitions for each $I,j$, giving arbitrary row partitions on exceptional $i,j$.

## 5. Counting targets with bounded owner loads

Apply (3) and (4) simultaneously to the partitions just chosen. Also drop entries of exceptional $i,j$, entries in irregular pairs, and entries in pairs of density less than $2\alpha$. The total cost in units of $n^2$ is at most
$$
                2(v+\epsilon/v+\tau)+\delta/100+\alpha+2\alpha.
$$
Drop entries with $|A|<c h$ or $|B|<c h$, for $c=\delta/(100N)$. For the row loss, in one $i,j$ the area discarded is at most $Nch|j|$. Sum over at most $m$ different $i$ and use $\sum_j|j|\le n$. For the column loss sum $Nch|I|$ over $I,j$. Thus at least $\delta n^2/2$ entries remain.

For each remaining base $(x,y,z)$ take the two sets of $s\in A$ and $t\in B$ in (3) and (4). They have relative sizes at least $\tau$ in $A,B$. By regularity at least $\alpha\tau^2 |A||B|$ pairs there have $F(s,t)=1$. Together with $(s,b,z)$ and $(a,t,z)$ these give the three owners of $(s,t,z)$. All three owners lie over $I\times j$. Hence both same-part comparison distances in $X,Y$ are bounded by the chosen diameters, and the $Z$ comparison by (1). Discard actual targets at cost at most $\min(|A|,|B|)$ per base, since the pairs at fixed $z$ form a matching. This is at most half the supply for sufficiently large $h$. A missing target cannot occur in an extension as its pairs are already owned.

Give every contribution weight $1/(|A||B|)$. The total retained weight is at least $\delta\alpha\tau^2 n^2/4$. For a target $(s,t,z)$, $s,t$ determine $i,I,j,A,B$. At most $\min(|A|,|B|)$ bases in $A\times B$ use $z$, so its weight is at most $1/(ch)$. The total weight at a fixed owner in any one of its three roles is at most one:
 
* At $(s,b,z)$ we know $i,j,A$. There are at most $|A|$ bases since $x,z$ determine $y$, and the available $t$ choices for each base cancel its own $|B|$ denominator.
* At $(a,t,z)$ we know $I,j,B$ even before knowing $i$. There are at most $|B|$ bases by $y,z$, and their respective $s$ choices cancel the separate $|A|$ denominators.
* At $(s,t,u)$ there are at most $|A||B|$ bases by their $x,y$.

This proves the target lower bound. Dropping every triangle with any tip pair occurring on fewer than $c' h$ of the original retained targets costs at most $3c'n^2/c$ weight. To guarantee frequency in the final list, peel one deficient pair at a time instead, charging it only once. Choose $c'>0$ sufficiently small. Greedy packing using the three entry bounds gives the owner-disjoint assertion. Each vertex occurs in at most $n$ entries, giving the vertex-disjoint assertion as well.


## 6. Comparisons avoiding the other four vertices

For a fixed ordered pair on one axis a selected comparison of cost $l$ in the word metric uses at most $l$ entries. If the pair is $s,a$ in §1, each of $t,b,z,u$ separately determines the entire triangle by the two matchings at $s,a$. Consequently at most $4l$ of these targets use a vertex on the other axes occurring in a selected comparison entry. The same holds on the other two axes. Conjugators can be retracted off forbidden letters.

In §§1–5 this gives the separate avoidance conclusion of [owner words §1](../owner-words.md) whenever $L/h\to0$: the loss in weight across the three axes is at most $12 n^2 L/(ch)$. Make this exclusion before peeling. When $h$ grows more slowly than a power of $\log m$, we need the following two-scale argument.

Suppose now that all **three** axes have packing number at most $m$ at separation strictly larger than a fixed $r_0/2$, $r_0\ge2$, and $h=n/m\to\infty$. Use the actual word metric, measured in an ambient mark containing $E$. Fix $\eta=\delta/8$ and let $h_0=\eta n/(12m)$. Use balls on the original three vertex sets. At a vertex $v$ call index $k\ge0$ large when
$$
             |B_{2^k r_0}(v)|\ge h_0\,2^{2k}.
$$
Fix an integer $b\ge1$ to be chosen, and let $k_0$ be the smallest nonnegative integer with $2^{k_0}\ge(1+\log m)^b$. Write $W=2^{k_0}$. Mark as high each vertex with a large index in $[k_0,k_0+3]$.

**Case 1.** At least $\eta n^2$ entries meet high vertices. Retain at least $\eta n^2/3$ meeting such vertices on one chosen part. On that part the packing number at separation greater than $16Wr_0$ is at most $n/(h_0 W^2)$, since the witnessing balls have radii at most $8Wr_0$ and are disjoint. Prune vertices on the other two parts iteratively at degree below $\eta n/12$, leaving at least $\eta n^2/6$ entries. On either other part a set separated by more than $16Wr_0+2$ has at most $n/(h_0 W^2)$ members incident to each fixed vertex of the third part by (1). Summing at the degree floor bounds its size by $12n/(\eta h_0 W^2)$.

Maximal separated sets now give partitions on all parts with diameters at most $32Wr_0+4$ and class counts at most $m'=12n/(\eta h_0 W^2)$. In this case $m'\ge1$. Apply §§1–5 with density parameter $\eta/6$ and these bounds. Its comparison lengths are at most
$$
                   O_\delta\big(r_0 W(1+\log m)^{C_{\eta/6}}\big),
$$
since $m'\le O_\delta(m)$. Fix $b>C_{\eta/6}+1$ once and for all. The new scale $n/m'=\eta h_0 W^2/12$ then grows faster than this length, including for bounded $m$ since $h_0\to\infty$. The avoidance argument applies. The target count and the tip-pair frequency are at least the claimed orders in $h$.

**Case 2.** Fewer than $\eta n^2$ entries meet high vertices. Drop them and all entries meeting points where index 0 is not large, at additional cost at most $3m h_0 n=\eta n^2/4$ by the initial packing. For the remaining vertices take the last large index strictly below $k_0$. If $k_0=0$ there would be no such vertices, contrary to the remaining density. For chosen radius $R_v$ and every dyadic $R$ with $R_v\le R<Wr_0$ we have
$$
             |B_{16R}(v)|<16^2 h_0(R/r_0)^2 .
$$
This is where the three extra indices after $k_0$ are used.

Here are the needed covering details, following [owner balls §§2–3](../owner-balls.md) with exponent two. Choose disjoint balls of the selected radii greedily from largest to smallest on each part. Every retained point is assigned to a selected center of radius at least its own within twice the center radius. Assign an entry to the center of the vertex of largest chosen radius in the entry. Write $R$ for a center radius and $H=h_0(R/r_0)^2$. Over all centers $\sum H\le3n$. In the group assigned to a center on the first part, the first vertices are within $2R$ of it, and all other vertices have chosen radii at most $R$. In the graph on the two other parts, any two vertices with a common neighbor are within $4R+2$ by (1).

Discard edges at second-part vertices of group degree below $\tau H$, $\tau=\eta/12$, losing at most $\tau n\sum H\le\eta n^2/4$. Choose a maximal set of second-part vertices with disjoint neighborhoods in the third part. Assign each remaining second-part vertex to one of this set sharing a neighbor, including itself if selected. This yields at most $n/(\tau H)$ pieces at the center. In each piece the second part lies within $4R+2$ of the selected vertex and the third within $8R+4$ of any one of its neighbors. Hence all parts have size at most $256H$ and diameter at most $24R$. The same proof applies to the other orientations. Over pieces $\sum H^2\le3 n^2/\tau$. Dropping those with fewer than $(\eta\tau/6) H^2$ entries costs at most $\eta n^2/2$. We still have $\gg_\delta n^2$ entries in the pieces.

Each surviving piece has fixed positive density on sides padded to $\lceil256H\rceil$. Apply §§1–5 with one class on each side and diameter bound $24R$, giving $\gg_\delta H^3$ targets in the piece. Its comparison lengths are $O_\delta(R)$ with $R/H\le r_0/h_0=o(1)$ uniformly, so the avoidance loss within the piece is negligible. The lengths are $O_\delta(r_0 W)$. Pieces are disjoint on entries, so no target appears twice by owner uniqueness, and $\sum H^3\gg_\delta n^2 h$. The tip-pair and greedy packing conclusions can either be used separately within each piece or deduced by summing the weights of §5, which have the same owner bound and an $O_\delta(1/h)$ atom bound. This proves separate avoidance in both cases at length $O_{\delta,r_0}((1+\log m)^{C'_\delta})$ for a fixed finite $C'_\delta$.

## 7. Application with one endpoint moment

Let $E$ be any fixed positive-density mark of an ambient partial Latin table $T$. In the notation of [owner words §§1–2](../owner-words.md) take
$$
         R=1+\min_X n^{-8}\|J_X(T)\|_F^2,\qquad R=o(n).
$$
Their §2 gives a subtable of $E$ of density bounded below on which all three packing bounds of §6 hold with $r_0=36$, $m=O_\delta(R)$, in the unpinned word metric of $E$. To recall the argument, on the minimizing axis each nonzero endpoint comparison at equal key has cost at most eight. In $E$ the row sums are at most $n^4$, the total at least $\delta^8 n^5$ by the rectangle count and Cauchy, and the sum of squares of all matrix entries at most $Rn^8$. Retain rows of sum at least $\delta^8 n^4/2$ and squared row norm at most $8R n^7/\delta^8$. These support at least $3\delta^8 n^2/8$ entries by the row sum bound $n^3\deg(x)$ and the squared norm cutoff. The row supports have size $\gg_\delta n/R$ and are disjoint for points separated by more than 16. Pruning the other two parts at degree $\delta^8 n/16$ gives packing bounds at separation 18 by (1), exactly as in Case 1. All comparisons are in $E$. We may take the upper bound $m=C_\delta R$ even if the actual packing number is smaller.

Thus for some constants depending only on the density floor of the mark,
$$
  \boxed{\quad \#\{q:\text{three owners in }E,\
               L_E(q)\le C_\delta(1+\log R)^{C_\delta}\}
                  \ \gg_\delta n^3/R .\quad}                       \tag{6}
$$
Here $q$ is missing in $T$ and $L_E$ is one plus the maximum of the three separately avoiding comparison costs in owner words §1. The proof of (6) does not give a weighted sum with an inverse power of the length. The earlier weighted lower bound remains a separate statement. The three tip-pair, owner-disjoint and vertex-disjoint conclusions above hold. Each of the eight words on the six vertices has cost at most $1+3(L_E-1)$ by starting at an owner. Reapplying (6) on a smaller mark and greedily deleting all entries in the three comparisons and owners of each selected target gives $\gg_\delta n^2/(1+\log R)^{C_\delta}$ targets with disjoint supports across targets.

If one also uses [clean ladders §§1–4](../clean-ladders.md), the argument in [owner words §5](../owner-words.md) supplies $n^{1-\sigma}$ entry-disjoint proofs per target for each of the eight words, at polylogarithmic cost, for each fixed $0<\sigma<1$. Choose $2/k<\sigma$, take the dense mark of entries with $\gg n^{1-2/k}$ disjoint clean reserves and apply (6) there. The needed number of substitutions per target is $O_{\delta,\sigma}(n^{1-\sigma}(1+\log R)^{C_\delta})=o(n^{1-2/k})$ since $R\le1+n$ by the elementary rectangle multiplicity bound. Each new ladder can avoid the six vertices off its prescribed slot and the previously used off-slot vertices, including all original vertices of the chosen proof supports outside that slot. Each replacement entry meets its slot in at most one vertex. This gives the avoidance of entries meeting two of the six vertices in that application.


## 8. Reproduction

[DATA] [check_matching_partitions.py](check_matching_partitions.py) checks 1,088 experiments on 544 tables, using both the graph partition and independent test partitions. It checks the preferred-arm charges at 8,344 groups including 761 nonpreferred arms, exactly recomputes 436 strict four-corner drops, and verifies all three owner bounds on 4,894 target contributions with 1,213 repeated targets. On 544 additional refinement tests the trace bound uses the actual projection rank difference. In 436 of these tests a witness refinement gives strictly positive gain. Three further path graphs test cuts without dense-table structure. These finite checks test identities and inequalities. They cannot exercise the large asymptotic constants of the proof.


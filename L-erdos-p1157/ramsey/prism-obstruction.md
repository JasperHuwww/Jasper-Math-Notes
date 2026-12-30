# Why the double-negative rate cannot just be dropped

[PROOF, provisional hand proof] This tests [prism containers §§1–3](prism-containers.md), including the use of the full multiplicity in its conclusion. It does **not** give a counterexample under the subcubic four-cell hypothesis.

## 1. Statement

Use $n=6l$ with $l=4^j$ tending to infinity. There are partial Latin tables $E$ with every vertex of degree **exactly** $n/2$, for which the **full list** of triangles at three outer holes satisfies, in the notation of prism containers,
$$
  P=\Omega(1),\quad M\longrightarrow\infty,\quad B=o(n^3),
                 \qquad A_7+A_8=o(n^3 M).                         \tag{1}
$$
In fact let $p=s/l\to0$, $s$ integral and $p^6 l\to\infty$. We can achieve
$$
     M=\Theta(p^6 n),\qquad B=\Theta(p n^3),\qquad
     \frac{A_7+A_8}{n^3 M}=O\big(p+(p^6 n)^{-1}\big).              \tag{2}
$$
Thus the factor $B/(n^2M)$ can tend to infinity arbitrarily slowly and still lose the constant-fraction conclusion.

Here $A_q$ requires the inclusion of two different triangles at one common tip, and span exactly $q+3$. The upper bound works also for span at most $q+3$. It does not bound the number of $q$-sets lacking the prescribed prism. The example has $\Theta(n^3)$ four-cell sets on at most seven vertices. Half density alone and even the rate $B=o(n^3)$ are much weaker than the simultaneous half-regime assumptions.

## 2. A six-point template with one free triple per vertex

Use three separate copies of the residues modulo six. Take the eighteen old triples
$$
            (x,x+d,x+e),\qquad (d,e)=(0,0),(1,3),(3,2).
$$
They give a partial Latin table of degree three. Its $XY,XZ,YZ$ difference sets (second minus first) are $\{0,1,3\},\{0,2,3\},\{0,2,5\}$ respectively. At any vertex each two distinct incident triples have precisely one of their two opposite pairs occupied. This can be checked for the three unordered pairs of offsets on each of the three axes by using the difference sets.

The six added triples
$$
                         (x,x+2,x+5)                              \tag{3}
$$
form a matching, with all their pairs missing in the old table. Each (3) is also the tip of an old triangle with internal coordinates $(x+2,x+3,x+2)$. In particular the repeated residues in this formula are in different parts.

Replace each vertex by a fibre of size $l$ and every old triple by a full Latin table there. Use independent random permutations of the three coordinate sets of the addition table in §5 for each old triple. Before any further change, $B=0$. Indeed different old triples use the preceding opposite-pair rule. Two cells in one old table at the same vertex have both crosses occupied.

For each (3) we will insert an $s$-regular subtable of the binary addition table in §3. Also delete $s$ disjoint transversals in each of the six old tables of offset $(0,0)$. These exist by the colouring of §5 transported under the three coordinate permutations. Each vertex thus gains and loses precisely $s$ incident cells. No pair is used twice. The choice of transversals for deletion does not enter the upper bounds.

There are $O(pn^2)$ cell edits. Each affects $O(n)$ angles directly and via the three shadow changes, since a fixed opposite pair can be tested at at most $n$ pivots in a specified orientation. Thus $B=O(pn^3)$. For the reverse bound compare each added cell to the $l$ cells at its first vertex of old offset $(1,3)$. The $YZ$ differences in the two crosses are $1,4$, still absent since the added difference is $3$. These give $\Omega(pn^3)$ ordered double negatives.

Each lifted template triangle just specified at (3) has $l^3$ choices of the three internal points before the edits, since each internal pair specifies a cell in a full old table. The other three points are in the prescribed fibres and all outer pairs are missing. Changing any cell destroys at most $O(n)$ of these triangles. This holds for removing one of their cells, and also for newly covering an outer pair since given two outer coordinates there is at most one triangle per choice of the common internal coordinate of their arms. Thus $P=\Omega(1)$ remains. Finally in each unchanged full old table there are $\Theta(l^3)$ both-positive angles, each giving a four-cell set with bounded multiplicity. For the upper bound on the number of such sets one may use the fact that any four cells on at most seven vertices contain a loose triangle, which has only boundedly many completions by a cell using two of its vertices.

## 3. Large multiplicity with few active crosses

Identify the fibre with $V=\mathbb F_4^j$ and let $L$ be scalar multiplication by a primitive element of $\mathbb F_4$, so $L^2=1+L$ and $L^3=1$. The table $(a,b,a+b)$ is partitioned into transversals by $La+b$ since $L$ and $1+L$ are invertible. Keep the classes of a uniform $s$-subset $S$ of $V$ in each new table. The same choice can be used for all six.

A triangle with its three cells in one new table has outer coordinates $(a,b,a+b)$ and internal coordinates
$$
                      (a+d,b+d,a+b+d),\qquad d\ne0 .
$$
This follows by solving the three binary addition equations. Put $w=La+b$. It is a triangle of the required list exactly if
$$
      w\notin S,\qquad w+d,\ w+Ld,\ w+L^2d\in S.                  \tag{4}
$$
Indeed the outer pairs all correspond to the same omitted cell. The three shifted indices are distinct. For each fixed $a,b$ the $l-1$ nonzero differences split into triples under $L$, and (4) includes or excludes such a triple together.

Let $T$ count the incidences in (4) in one new table. Then
$$
   \mathbb E T=l^2(l-1)\frac{(s)_3(l-s)}{(l)_4}
                   =(1+o(1))l^3 p^3 ,
$$
using falling factorials. For fixed $w$, the number of differences satisfying (4) has second moment $O(l p^3+l^2p^6)$. Indeed differences in distinct $L$-orbits have disjoint shifted indices, and at most $3(l-1)$ ordered pairs belong to a common orbit. Cauchy over the $l^2$ choices of $(a,b)$ therefore gives $\mathbb E T^2=O(l^6 p^6)$, as $lp^3\to\infty$. In particular $T\ge l^3 p^3/2$ with probability bounded below. The sum of squared new multiplicities has expectation $O(l^3 p^3+l^4p^6)=O(l^4p^6)$ and on this last event is at least $l^4 p^6/4$, by Cauchy over the $l^2$ tips in this table.

Call a pair of distinct incidences active if any opposite cross between their internal vertices is occupied. Consider differences $d,d'$ at the same tip. The six possible cross cells in the full new table have transversal indices of the form
$$
                 w+L^i d+L^h d',\qquad i,h\in\{0,1,2\},\quad i\ne h.
                                                                    \tag{5}
$$
Indeed for a row-label cross the coefficients are $L,1$, for a row-symbol cross $L^2,1$, and for a label-symbol cross $L^2,L$. These are the only possible host cells at the three new pairs of fibres. If $d,d'$ are in distinct $L$-orbits, they are linearly independent over $\mathbb F_4$. Each test (5) then uses a seventh index distinct from the six required in (4) for the two differences. Consequently the expected number of active ordered pairs is $O(l^4 p^7+l^3)$ by a union bound, using the crude $O(l^3)$ for equal orbits. This is $o(l^4p^6)$.

## 4. Bounding all other incidences

Split the multiplicity at each actual tip into the pure new part and the rest. Two new cells in a triangle necessarily belong to the same new table because the added template triples are a matching and the two cells meet. The third cell must be in that same table by the two remaining internal coordinates. Thus the remaining triangles have at least two old cells.

We show that the sum of squares of the remaining multiplicities has expectation $O(l^3)$, even after fixing all new tables. One may ignore the outer holes and restore all deleted cells for this upper bound. Count only triangles with two distinct points in each part. At a fixed tip split into the boundedly many choices of the three template triples used. A square of a sum costs only a constant times the sum of squares. Within a fixed choice, if any two template triples are identical, all three must be identical by partial Latin uniqueness in the template including (3). Otherwise the three template triples are distinct.

For three different old tables and a given tip, there are at most $l^3$ candidate internal triples, and for an ordered pair of different incidences at most $l^6$ choices. Each old table has probability $1/l$ of the required single cell and $1/(l(l-1))$ for two distinct cells at the fixed vertex. The latter follows since the star there is a uniform bijection. Distinct incidences at one tip differ in each internal coordinate, by partial Latin uniqueness. The independent random permutations thus give an expected $O(1)$ square per tip. With just two old tables, first specify the third arm in its new table. This fixes two internal coordinates and has at most $l$ choices. There are at most $l^2$ candidates per incidence. The same estimates with the two independent old tables give $O(1)$ again.

When all three template triples coincide, the bound in §5 is needed. A binary addition table used also for the old triples could have large tip multiplicities when the three outer pairs become missing after deletion.


## 5. The old tables and completion

Use the group $(\mathbb Z/2^j\mathbb Z)^2$ of order $l$ in each old table, with triples $(a,b,a+b)$. The indices $Ja+b$ with
$$
                       J=\begin{pmatrix}0&-1\\1&-1\end{pmatrix}
$$
partition it into transversals. Indeed the determinants of $J$ and $J-I$ are one and three. At a given tip $(a,b,c)$, internal $(i,h,t)$ must satisfy $a+h=t=i+b$, $i+h=c$, whence $2t=a+b+c$. This gives at most four choices for $t$ and each fixes $i,h$. The bound is invariant under the separate permutations, so this last case contributes $O(l^3)$ as well.

Fix choices realizing the lower bound on $T$ of §3 and the three expected upper bounds for the pure new square sum, the pure new active count and the remaining square sum, each up to a sufficiently large constant. This is possible by Markov and the positive lower bound on the probability for $T$. Mixed ordered pairs at tips have total count $O(l^{7/2}p^3)$ by Cauchy. In fact the following sharper expectation is available and gives the stated error in (2). Given the new tables, the expected remaining multiplicity **at each tip** is $O(1)$ by §4 and the four-choice bound above. Thus the expected number of mixed ordered pairs is $O(l^3p^3)$ even without using the hole restriction on old incidences. Use Markov also for this bound. This proves the claimed orders of $M$ and the active-pair upper bound $O(l^4p^7+l^3)$.

For clarity, six cells at a repeated tip cover six of the nine pairs between each two parts of their support. The three unused pairs in each such plane consist of the outer hole and the two opposite crosses. Any additional cell using at least two old vertices must therefore use an active cross. For a seven-set on at most ten vertices this is necessary. For an eight-set on at most eleven points, if neither additional cell has two old vertices then both contain the same two fresh ones, contradicting linearity. After adding one cross cell, the next cell again has at least two vertices on the current support, by freshness of the third point of the cross cell. All these choices have bounded multiplicity by partial Latin uniqueness. Thus $A_7+A_8$ is bounded above by a constant times the active-pair count. This proves (1)–(2).

## 6. Scope

The full list here has positive first moment, yet the diverging second moment comes from a vanishing fraction of its occurrences. The example rules out a theorem based on exact degree regularity, $P=\Omega(1)$, $M\to\infty$ and a qualitative double-negative estimate alone. It leaves open the case of a positive fraction of the list at comparable large multiplicities. It also leaves open the subcubic half setting, which controls both signs of an angle.
## 7. Absolute counts and marking

Taking $p\asymp l^{-1/7}$ in (2) gives $M=\Theta(n^{1/7})$ and $A_7+A_8=O(n^3)$ on the full list. We can lower the count to $o(n^3)$ on a marked list while keeping a positive first moment. Take $p\asymp l^{-\alpha}$ with $1/7<\alpha<1/6$ and mark all pure new triangles. For differences in one orbit, the expected ordered count is $O(l^3 p^3)$, since each $d$ requires the three shifts in (4) and has just two possible distinct partners there. Use this estimate in §3 and Markov as in §5. Thus the active ordered count among the pure new incidences is $O(l^4p^7+l^3p^3)=o(n^3)$.

The old template triangles at (3) still give $\Omega(l^3)$ incidences. By §4 their total squared multiplicity is $O(l^3)$ for the chosen tables. Hence they occupy $\Omega(l^3)$ distinct tips, by Cauchy. Omit the at most $6l^2$ tips supporting pure new triangles, and mark one such old triangle at each remaining tip. This adds no records. We have $P=\Omega(1)$ and $M=\Theta(n^{1-6\alpha})$ on the marked list, with $A_7+A_8=o(n^3)$. This latter assertion counts sets containing a prism of **marked** triangles, with unmarked extra cells permitted. It is not asserted here for the full list.

[DATA] [Checker](check_prism_obstruction.py) tested 54 old template angles and 68,220 independent difference pairs. On seven lifted boards it counted 11,304 pure new incidences, 16,976 with one new cell, 101,939 entirely old and 7,962 mixed ordered records. It verified 405,216 cross tests with 65,808 active and 1,728 blocked ordered pure new pairs. The last board uses a prescribed six-element transversal set to test the blocked case. These checks cover finite identities only.

## 8. Subcubic count on the full list

[PROOF, provisional hand proof] We can obtain the stronger conclusion in §7 **without any marking**. Change the old fillings, retaining the template, the new construction and exact degree $n/2$. For the full list the bounds now are
$$
     P=\Omega(1),\qquad M=\Theta(p^6 n),\qquad
     B=\Theta(pn^3),\qquad A_7+A_8=O(p^7 n^4+p n^3).               \tag{6}
$$
In particular for $1/7<\alpha<1/6$ and $p\asymp l^{-\alpha}$ the two counts are $o(n^3)$ while $M$ has polynomial growth. More generally one can take $M$ of any prescribed divergent order $o(n^{1/7})$ by choosing $s$ up to rounding. These are counts of sets **containing a prism at three holes**. In the same tables the count of four-cell sets on at most seven points is still $\Theta(n^3)$.

### 8.1. Old lifts with one incidence per undeleted tip

The complete list of triples with all three pairs missing in the old six-point template is as follows, up to translating by $x$ in all parts. The right column lists every possible old internal triple.

| Outer triple | Internal triple |
| --- | --- |
| $(0,2,5)$ | $(2,3,2)$ |
| $(0,4,1)$ | $(1,1,3)$ |
| $(0,4,5)$ | $(3,0,0)$ |

To check completeness, the three difference sets in §2 give the left column. For each such triple, try the three possible cells at the first vertex. Their two internal points specify the cells at the other two vertices if present, and the internal row must agree. Exactly the displayed choice works.

On the group of §5 use the matrix $J$ there, satisfying $I+J+J^2=0$. Assign the slopes $A=I,J,J^2$ to the old offsets $(0,0),(1,3),(3,2)$ respectively. In each old table use the law
$$
                         z=Ax+y.
$$
This is Latin, and $JAx+y$ gives a transversal colouring since $(J-I)A$ is invertible. Delete $s$ transversals of each offset-zero table as before.

At a fixed tip let $A_1,A_2,A_3$ be the slopes on the arms through $a,b,c$, respectively, using letters now for the fibre coordinates. The internal equations are
$$
                 t=A_1 a+j=A_2 i+b,\qquad c=A_3 i+j,
       \qquad (A_2+A_3)i=c+A_1 a-b.                              \tag{7}
$$
Distinct template cells on the last two arms have the same row and different offsets. Their slopes sum to the negative of the third slope, hence give an invertible matrix. Each such template choice has a unique lift at the fixed tip before deletions. If the two template cells coincide then all three coincide by partial Latin uniqueness. The coefficient $2A_2$ gives at most four solutions. Consequently the multiplicity $r_0$ of entirely old incidences is bounded by an absolute constant at **every** tip. At tips over the left column of the table it is at most one.

All other tips admitting entirely old incidences with the three required holes use at least one pair lost by deletion. There are $O(pl^2)$ such pairs and at most $6l$ choices of the third vertex. It follows that
$$
                  \sum_\omega r_0(r_0-1)=O(pl^3).                \tag{8}
$$
New insertions can only reduce the admissible old list. The positive lower bound for $P$ in §2 is unaffected.

### 8.2. One new arm

For each new tile apply independent uniform permutations of the three fibre sets to the already chosen binary subtable. These permutations preserve its pure new incidences and all cross tests, since no other tile has the corresponding pairs of fibres. Condition on the old tables and on the chosen unpermuted new subtables. Write $r_1$ for the multiplicity with exactly one new arm. Then
$$
                     \mathbb E\sum_\omega r_1^2=O(pl^3).          \tag{9}
$$
Indeed, fix the tip, the role of the new arm and the three template cells. For an upper bound ignore the outer holes. The two old arms share an internal coordinate with at most $l$ choices. Each choice determines the two other internal points, hence a prescribed cell on the new arm at its fixed outer vertex. Distinct choices give different points in **each** of the other two parts, by Latin uniqueness in each old arm. Under the permutations the star at that outer vertex is a uniform matching of size $s$ on the two fibres. Thus one prescribed pair occurs with probability $s/l^2$, two disjoint prescribed pairs with probability $(s)_2/(l)_2^2$. The expected square is at most $l s/l^2+l(l-1)(s)_2/(l)_2^2=O(p)$. Sum over the tips and use the bounded number of template choices. This proves (9).

### 8.3. Assembling the estimates

Let $r_3$ count pure new incidences. At a tip over any one of the new template triples, a new arm must use this very tile since the new triples form a matching. The other two arms must use this tile as well by the two prescribed template pairs. In particular $r_3 r_1=0$ everywhere. There are no incidences with exactly two new arms. By the estimates of §§3 and 7 choose the binary subtables with
$$
 \sum r_3=\Theta(l^3p^3),\qquad \sum r_3^2=\Theta(l^4p^6),
 \qquad \#\{\text{active pure new ordered pairs}\}
                          =O(l^4p^7+l^3p^3).
$$
Use Markov also for the upper bound on $\sum r_3$. Afterward choose permutations realizing (9) within a constant. By (8)–(9), the constant bound on $r_0$ and $r_3r_1=0$, all ordered records other than pure new pairs number $O(pl^3)$. Indeed the mixed terms are bounded using $\sum r_1\le\sum r_1^2$ and $\sum r_3=O(l^3p^3)$. Apply the support argument of §5. This proves (6).

The exponent $1/7$ is a feature of this construction and estimate. There is no upper bound asserted on the achievable exponent in other constructions.

[DATA] [Old-slope checker](check_prism_slopes.py) verified the template classification, 74,880 undeleted lifted tips each of multiplicity one, and nine edited boards with exact degrees. The latter had 2,448 entirely old ordered records, 30,401 incidences with one new arm, 7,560 pure new incidences and 5,244 mixed ordered records using one entirely old incidence. No incidence with exactly two new arms and no common tip with both a one-new and a pure new incidence was found.


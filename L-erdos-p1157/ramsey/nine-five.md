# Six colours at nine and ten blocks for strength-four quintuple systems

[COMPUTER-ASSISTED, provisional, priority independent challenge] This extends [eight blocks](eight-five.md). Here the finite searches are part of the proof. Only the eight-block argument is search-free among the three. Use the same notation $M=|H|$, $d=5M/\binom n4$ for a partial $S(4,5,n)$. For either fixed $k=9,10$, count $N_k$ on at most $k+5$ points. We obtain
$$
          N_k=o(n^5)\quad\Longrightarrow\quad
                    d\le 44/265+o(1)<1/6.                           \tag{1}
$$
In particular for any fixed $\eta<1/265$, six colours on a host of coverage at least $1-\eta$ force $\Omega_\eta(n^5)$ monochromatic sets at each of these block counts. A single largest class works at both counts. No common point or exact span is asserted.

## 1. Retention and closure

Use the angle components of [old points §2](old-points.md). For an angle start with its two blocks and adjoin any further block meeting the current union in at least four points. Its closure is the family reached on continuing until no such block remains. This family is independent of the order, since every closed superfamily of the initial angle contains every such insertion. We can start by exploring any part of the angle component accessible from that angle.

Discard components of size at least $k$, and all smaller components containing an angle in any witness, under the hypothesis of (1). This discards $o(n^5)$ angles since a large component gives a witness through each of its angles and a smaller one has bounded size. Discard also components with an angle whose closure has positive excess $h$ in the notation of old points §2. The same proof as there applies with the entire closure in place of its component. Every closure of an angle not in a witness has size below $k$. A prefix of $a$ blocks has excess $a+5-v$, where $v$ is its span, and each subfamily of $j\ge2$ of them has span at least $j+5-h$. Hence at most $k-2$ nonextendible angles per root can have positive-excess closures by the gluing argument there. The additional cost is $O_k(M)$ angles even after discarding their components. Thus in every retained component **any** permitted growth from a member angle is tight, with each insertion adding exactly one point, and the closure has fewer than $k$ blocks.

For a component of size $m$ let $A,C$ count its angles and its projected connected components summed over the roots, as before. Its budget consists of $2A+C$ distinct outside pairs $(E,z)$, disjoint from all other components' budgets. Call a component a source when
$$
             2A/(2A+C)>44/53,\qquad\text{equivalently }18A>44C.
$$

## 2. Required finite assertions

An eligible request is a pair $(E,z)$ such that $E$ belongs to the source, $z\notin E$ belongs to its support, and **none** of the source blocks meeting $E$ in three points contains $z$. Also require that at most five blocks of the source span their number plus five points and include $E,z$ in the sense that the family contains $E$ and its union contains $z$. This short family must contain a source angle at $E$.

The following table supplies more requests than we need. For $m\le6$ there are no sources by [eight blocks §2](eight-five.md). At $m=7$ its exceptional case is the only one, and §3 there supplies a request at each of the six degree-five roots. At $m=8,9$ use the enumeration of §5.

| $m$ | $A$ in a source | $C$ | Lower bound on eligible requests | Requests used |
|---:|---:|---:|---:|---:|
| 7 | 18 | 7 | 6 | 2 |
| 8 | 20 to 22 | 8 | 10 | 3 |
| 9 | 23 to 27 | 9 | 8 | 3 |

## 3. Collisions and outside neighbours

Two distinct sources cannot have the same eligible request. Otherwise take a short family from each. If only $E$ is shared, their supports share $E$ and $z$, so the union spans at most its number of blocks plus five. If $j\ge2$ blocks are shared, their span is at least $j+5$ by the subfamily estimate, with the same conclusion. The union has at most nine blocks. It can grow through the two source components from their indicated angles, at cost at most one point per further block. These components together contain at least ten blocks. Indeed they have disjoint angle sets, and if one has size at least eight their angle counts sum to at least $38>\binom92$. If both have size seven but the union has at most nine, at least five blocks are shared. Among the ten pairs of five shared blocks each component can miss at most three, forcing a shared angle. We therefore reach $k$ blocks and a witness through a retained angle, a contradiction.

If a requested $(E,z)$ is used by some projected incidence, pick its neighbour $G$ at $E$ containing $z$. This is an external block by the full geometric absence requirement. Let $J$ be its angle component. Explore the requesting source from a member angle, then add $G$ and explore $J$ starting from $\{E,G\}$. By tight closure the new block $G$ meets the source support in exactly four points, its three on $E$ and $z$. Every subsequent new block found in $J$ must have all four of its old points in the explored part of $J$ by the insertion rule. Hence the intersection of that part's support with the source support stays within $E\cup\{z\}$. Nor can a second member of the source appear in $J$. The first such member would meet $E\cup\{z\}$ in at least four points, so would be a geometric neighbour of $E$ containing $z$, which was excluded. Consequently
$$
                          |J|\le k-m.                               \tag{2}
$$
Here $|J|$ denotes the number of blocks. This argument also applies if $J$ was discarded. In particular no request on a nine-block source is used, and the only possible contributors at sizes seven and eight are small nonsources.

## 4. Charging

At a retained nonsource $J$ allocate its $2A_J$ ordered angles uniformly over its $2A_J+C_J$ budget. For $|J|=b$ this rate is at most $(b-1)/b$ by $C_J\ge b$ and $2A_J\le b(b-1)$. Move every requested pair with its allocation, if any, to the requesting source. There are no repeated requests by §3. Unused pairs and pairs used only by discarded components carry zero. By (2) the moved rates at source sizes seven, eight, nine are bounded respectively by $2/3,1/2,0$. The rates on the enlarged budgets are therefore at most
$$
        \frac{36+4/3}{43+2},\qquad \frac{44+3/2}{44+8+3},
            \qquad \frac{54}{54+9+3},
$$
respectively. All are less than $44/53$. The owners of all remaining pairs already have rates at most $44/53$. Using the degree sum and the discarded angle count gives
$$
          M(5(n-3)d-10)\le(44/53)(n-5)M+o(n^5).
$$
If the density has positive limit along a subsequence divide by $nM$ there. This proves (1).

## 5. Reproducible finite dependency

The two C++17 programs [order eight](check_nine_growth.cpp) and [order nine](check_ten_growth.cpp) use assertions, which must be enabled. Both begin with blocks $01234,01256$, representing an arbitrary angle up to relabelling. At each step choose any four old points not contained in a previous block, and add exactly one fresh point. Require an intersection of three with a previous block. At order nine also require the new block to meet another previous block outside this previous root, the two previous blocks being an angle. This is necessary in exploration of the component. Each source on $m$ blocks has at least $\lfloor22m/9\rfloor+1$ angles by its rate and $C\ge m$. Thus among all pairs of blocks at most eight pairs at $m=8$, or thirteen at $m=9$, may fail to meet in three points. This test can be made on every prefix. These checks cover at least one ordering of each required component.

At each size retain one system per incidence key. Order the blocks by their lists of vertex degree counts and pair intersection counts. Within equal lists try every permutation. Represent each used point by the bit mask of its incident blocks and sort the masks with multiplicity. Keep the least key over the permutations. Equal keys exhibit an isomorphism by matching the points with equal masks. The largest mask has nine bits. The two programs use eight and sixteen bits per mask respectively.

In a final system form the graph on **all** geometric angles, linking them by the shared outside point rule. The original component on this family is an entire component in this graph since links of its angle pairs require no outside blocks, and any additional linked angle would have belonged already. Retain only components using all blocks and passing the source test. For each root $E$, its projected component count is the number of distinct projected vertices minus the number of its projected edges by tightness. For each member angle at $E$ grow by four-point insertions through size five. Mark the distinct outside points so reached at that root, excluding the root itself and every point reached by any geometric neighbour in the family. The union over these angles gives eligible requests.

The numbers of retained isomorphism types during growth, beginning at three blocks, are respectively
$$
 (2,17,423,12142,6366,314),\qquad
 (2,12,157,4524,172637,388123,15693).
$$
The final source types by angle count and minimum numbers of requests are as follows.

| $m$ | $A$ | Types | Minimum requests |
|---:|---:|---:|---:|
| 8 | 20 | 36 | 12 |
| 8 | 21 | 3 | 10 |
| 8 | 22 | 2 | 12 |
| 9 | 23 | 844 | 8 |
| 9 | 24 | 116 | 12 |
| 9 | 25 | 21 | 18 |
| 9 | 26 | 1 | 20 |
| 9 | 27 | 1 | 18 |

[Independent rooted comparison](check_nine_five.py) at order eight yields the same five triples $(A,C,\#\text{requests})$ at $2A\ge5C$. It enumerates a connected projection tree at a root with five, six or seven neighbours, then chooses the remaining blocks. The stricter $18A>44C$ cut, including the check for additional types, is covered by the C++ program. The Python check uses a different prefix criterion, testing span directly. A first version of the independent C++ count included points of $E$ in the outside test. That was corrected by explicit subtraction before recording any results here. No formal certification.

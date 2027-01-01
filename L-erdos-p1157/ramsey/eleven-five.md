# A common bound for three through eleven blocks in partial S(4,5,n)

[COMPUTER-ASSISTED, provisional, high priority independent review] We combine the rooted projection enumeration below with [nonmerger](old-points.md) and [frequency at a root](clean-flags.md). The earlier [eight-block proof](eight-five.md) works by hand and has better finite errors. No exact span or common point is required here.

## 1. Statement

Let $H$ have $M$ blocks of size five on $n\ge5$ points, no four points covered twice, $d=5M/\binom n4$. Let $N_k$ count unordered families of $k$ distinct blocks on at most $k+5$ points. For $3\le k\le11$, set $a=\binom{k-1}2$. The bound is
$$
  2a\binom{k}2N_k
  \ \ge\ M\left(5(n-3)d-10-\frac{34}{41}(n-5)-3a(k-2)\right).       \tag{1}
$$
In particular $N_k=o(n^5)$ implies $d\le34/205+o(1)$. For any fixed $\eta<1/205$ and all sufficiently large $n$, if the system covers at least $1-\eta$ of the four-sets then **any six-colouring has one class** containing $\Omega_\eta(n^5)$ such sets at each of the nine block counts. Indeed take a largest class. Its coverage is at least $(1-\eta)/6$, with margin $(1-205\eta)/1230$ over the threshold.

## 2. Accounting for all omitted angles

Use the angle graph of [old points §2](old-points.md), with intersection size three. Here an angle is an unordered pair of blocks. Every angle of a component on at least $k$ blocks starts a growth giving a witness. Remove all components with a member angle in a witness. This discards at most $a\binom k2 N_k$ angles, since each smaller component has at most $a$ angles. Of the remaining angles at most $(k-2)M/2$ have closure of positive excess by the proof of [nine-five §1](nine-five.md). Drop their entire components for a further cost at most $a(k-2)M/2$. Now every growth by four-point insertions from a remaining angle is tight, with fewer than $k$ blocks.

Call a component large at size at least $\lceil(k+1)/2\rceil$. Drop large components at roots with fewer than $k-1$ partners among the current large components as in [clean flags §1](clean-flags.md). This costs at most $a(k-2)M$ angles. Twice the sum of these three costs is exactly the allowance in (1). When $k\le7$ the last deletion is optional.

## 3. Requests

For each remaining component use $m$ blocks, $A$ member angles, $C$ projected components over its $m$ roots, with $2A+C$ distinct used outside pairs. A source must have
$$
                \frac{2A}{2A+C}>\frac{34}{41},
                       \qquad 14A>34C.                               \tag{2}
$$
This forces $m\ge7$. Indeed $2A\le m(m-1)$ and $C\ge m$. At six blocks, all fifteen angles would be needed. That is impossible by [full angle §2](full-angle.md), since a complete family in one component has at most five blocks here. Thus every source is large for every $k$ under consideration.

Take every request of [clean flags §2](clean-flags.md) using the shorter size limit $\lfloor(m+2)/2\rfloor\le\lfloor(k+1)/2\rfloor$. Explicitly, at root $E$ exclude $E$ and every point reached by any geometric neighbour in the family. Of the other points use those covered by a tight subfamily up to the size limit containing a member angle at $E$. Exclude points covered by **any** tight subfamily containing $E$ with no internal member angle, without a size limit. Count each remaining $(E,z)$ once, giving $R$ requests.

These requests are distinct across sources by clean flags. A donor using one of these pairs has at most $k-m\le b=11-m$ blocks. It cannot itself be a source. Allocate the ordered angles of each retained nonsource evenly over its used pairs. A requested pair carries at most $(b-1)/b$, since at size $j$ the unadjusted rate is at most $(j-1)/j$. An unused or discarded pair carries zero. As in [nine-five §4](nine-five.md), move the requested pairs together with these allocations to the source. It remains to check
$$
                    \frac{2A+R(b-1)/b}{2A+C+R}\le\frac{34}{41}.       \tag{3}
$$
After (3) the retained ordered angle count is at most $(34/41)(n-5)M$. The total ordered angle count is at least $M(5(n-3)d-10)$ by Cauchy on the degrees of the triples. Combining with §2 proves (1).

## 4. Why it suffices to search from one connected projection

At a root $i$ let $d_i$ be its degree in the component and $c_i$ its number of nonempty projection trees. They use $d_i+c_i$ outside points, at most $m$ since the tight family spans $m+5$ points. Thus when $c_i\ge2$,
$$
                    7d_i-34c_i\le7(m-2)-68\le-12 .
$$
If every root with $c_i=1$ has degree at most four, summing contradicts (2). Let $D\ge5$ be the maximum degree **among roots with connected projection**. For a root attaining $D$, explore its entire projected tree first. This is possible since every pair of incident tree edges witnesses a link of angles at that root. Continue by any adjacent-angle exploration to all represented blocks.

Within such a growth, when a block $B$ with old four-set $T$ and one fresh point is inserted, an old root $i$ gains the angle to $B$ precisely if $T$ meets it in three points and the omitted point of $T$ lies in its current used projection. Indeed this gives a link at the old root. If two new angles link at $B$, the two old endpoints already form an old angle linking to both, by [old points §6](old-points.md). Thus no other route to the current component is possible, and old angles cannot join later. Each affected row acquires the single fresh point. Its number of projection trees is unchanged. For the new root the union of the outside pairs of its gained neighbours gives its used points. Its tree count is their number minus its degree. These rules compute the whole spanning component, which is unique at each prefix by nonmerger.

For a prefix with parameters $A',C'$ and $s$ blocks still to add, put
$$
         g=\sum_i\min\{s,D_i-d_i\},\qquad
                  D_i=\begin{cases} D & c_i=1,\\ m-1& c_i>1.\end{cases}
$$
Reject degrees above their caps. The number of additional angles to old roots is at most $g$. New roots add at least $s$ trees, and each new root contributes at most $7D-34$ to the final score $14A-34C$ when counted by root. Therefore both tests
$$
        14(A'+g+\tbinom s2)>34(C'+s),\qquad
        14A'-34C'+7g+s(7D-34)>0                                     \tag{4}
$$
are necessary. They are also the source test at the last layer. No cap $D$ is imposed on the degree of a split row.

## 5. Reproducible search

[Enumeration](check_eleven_five.cpp), C++17 with assertions enabled. Inputs are $m=7,8,9,10$ and $D=5,\ldots,m-1$ separately, fourteen runs including the empty cases. The program starts at $01234,01256$ and tries every uncovered old four-set with one fresh point, requiring a new member angle. The first root gains a neighbour at each step exactly through size $D+1$. The search uses (4). The incidence key of [nine-five §5](nine-five.md) fixes the distinguished root at index zero until the final layer. At that layer the root can be forgotten since $D$ is intrinsic and all tests use the entire family. Incidence masks have ten bits or fewer. On each final representative a second traversal from the first angle rebuilds the member angles directly by common outside points. A separate connectivity calculation checks the number of projected trees. The code checks the hereditary span condition on every subset of at least two blocks and tests both short and excluded supports directly.

The columns in [the saved histograms](eleven-five-counts.txt) are $m,D,A,C$, requests before the last exclusion, $R$, and number of types. [Rational check](check_eleven_five.py) takes their concatenation on standard input. The following counts are in increasing order of $D$ starting at five. Each final representative has $C=m$ and no requests were lost to the last exclusion. Neither fact is used for pruning.

| $m$ | Types by $D$ | Total | Maximum in (3) |
|---:|:---|---:|---:|
| 7 | 0, 1 | 1 | $81/98$ |
| 8 | 0, 8, 33 | 41 | $13/16$ |
| 9 | 0, 116, 3389, 2556 | 6061 | $47/59$ |
| 10 | 0, 46, 30551, 82709, 31032 | 144338 | $5/7$ |

The earlier unrooted search agrees at eight blocks and at nine blocks with $A\ge23$ (983 types). The extra 5,078 cases at nine blocks have $A=22$. At ten the counts by $A=25,26,27,28,29,30,33$ are $117469,22350,3809,618,70,21,1$, with minimum $R$ equal to $10,14,12,22,24,26,24$ respectively. There are no other final scores. A preliminary search for $2A\ge5C$ gives identical histograms at ten. In the last run at ten the subset size test was written as size at most six, exactly the current condition $2|S|\le m+2$ at that order. The smaller layers were rerun with the current condition.

**Correction during testing.** An early version placed the root bit last in the sorting descriptor, which could identify different choices of root when the other descriptors differed. It returned only 36 and 914 cases in the two comparison layers. In the corrected key the first descriptor entry is zero at the root and one at every other block in every intermediate layer, so an equality of keys maps the root to the root. All reported results use this correction. The spanning reconstruction checks search outputs. It does not independently prove completeness at ten. No formal certification.

## 6. What remains at twelve blocks

[CONDITIONAL REDUCTION] Under $N_{12}=o(n^5)$ the same frequency and closure argument works. Keep (2) as the definition of a source. The calculations in §5 with $b=12-m$ give maximum rates $204/245,53/64,22/27,15/19$ on sizes seven through ten. These are all at most $\rho=204/245=5/6-1/1470$.

For an eleven-block source use requests from tight sets of at most six blocks with the same exclusions. Every such pair is unused by the donor lemma. Its rate $2A/(2A+C+R)$ is at most $10/11$. If
$$
                          2A<5(C+R),                                  \tag{5}
$$
then the rate is at most $5/6-1/(6\cdot121)<\rho$ by integrality and $2A+C+R\le121$, since each root has just eleven points outside it within the family. Nonsources also have rate at most $\rho$. Thus if $d\ge1/6-o(1)$ and $N_{12}=o(n^5)$, the fraction of all $(n-5)M$ outside pairs in enlarged budgets of eleven-block sources **failing** (5) must be at least
$$
             \frac{5/6-\rho}{10/11-\rho}-o(1)=11/1236-o(1).
$$
This follows by the same ordered angle sum and disjointness. These sources necessarily have a connected projection of degree at least six. Indeed a split root has $d_i\le11-c_i\le9<5c_i$. With all connected degrees at most five, failure of (5) requires all eleven degrees to be five, impossible by parity. The missing layer at eleven blocks has not been enumerated here. Even one violating finite type would not establish an asymptotic counterexample.

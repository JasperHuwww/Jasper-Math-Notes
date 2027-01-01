# Six colours through eighteen blocks in a partial S(4,5,n)

[COMPUTER-ASSISTED, provisional, high priority independent review] This follows the closure discount and donor packing suggestions of [Round 8 B §§3–5](../literature/round8/02-steiner-components.md) with a new search and direct price checks. It avoids relying on the proposed Pasch exclusion, the external point-frequency cap or the provisional large-source inequalities at seventeen for the new size. The earlier conclusion at smaller sizes retains its own dependencies.

For a partial $S(4,5,n)$ on $n\ge5$ points with $M$ blocks put $d=5M/\binom n4$. Write $N_k$ for the number of unordered sets of $k$ distinct blocks spanning at most $k+5$ points. At $k=18$, $a=\binom{k-1}2$, $\rho=204/245$, the bound is
$$
      2a\binom{k}2N_k
       \ge M\big(5(n-3)d-10-\rho(n-5)-3a(k-2)\big).                 \tag{1}
$$
In particular $N_{18}=o(n^5)$ implies $d\le204/1225+o(1)$. For every fixed $\eta<1/1225$, a six-colouring of a host of coverage at least $1-\eta$ has one class giving $\Omega_\eta(n^5)$ witnesses simultaneously at **every size from three through eighteen**, using [seventeen blocks](seventeen-five.md) for the other sizes. Take a largest colour class, whose coverage exceeds $204/1225$ by at least $(1-1225\eta)/7350$. No exact span or common point is required.

## 1. Sharing requests

Use the angle components and deletions of [eleven blocks §§2–3](eleven-five.md) with the large-component cutoff at seven as in [fourteen blocks §1](fourteen-five.md). For clarity, two blocks meeting in three points form an angle. Link two angles at a common root when the other two blocks share an outside point there. A component on $m$ represented blocks has $A$ member angles. Remove components with a member angle in a witness, components with positive-excess four-point closure, then large components with an infrequent root. Frequency means at least $k-1$ partners among the large components before the final deletion. The cost in ordered angles is at most $2a\binom k2 N_k+3a(k-2)M$ by the cited arguments. Every remaining component has tight closure of size below $k$ and uses $2A+m$ distinct outside pairs, disjoint across components by [old points §7](old-points.md).

Call it a source if $2A>\rho(2A+m)$, equivalently $2A\ge5m$ by integrality at $m\le17$. The smallest possible source has $m=7$ by [eight blocks §2](eight-five.md). Use the three predicates of [clean flags §2](clean-flags.md), with short limits $4,5,5,6,7$ at sizes $7,8,9,10,11$ and nine above eleven. Thus a request $(E,z)$ at a represented root uses a point of the source support outside $E$ absent from every geometric neighbour of $E$. There must be a tight short subset containing a member angle at $E$ and using $z$. No tight subset of any size at least two through $E$ and using $z$ may be independent in the member graph. Denote the number of requests by $R$.

Two sources sharing a request have union size $u\le17$, by gluing the two short families at $E,z$ and then growing the two sources. Their short union has at most $9+9-1=17$ blocks with span at most its size plus five by the hereditary span bound, including the case when only $E$ is common. If $u\ge12$, frequency forces equality in the full union span bound by [clean flags §1](clean-flags.md). A common family on at least two blocks would then have to be tight and use $z$, with internal member angles from both components. This contradicts nonmerger. For $u\le11$ any common family of two or more blocks must be independent in both member graphs by [sixteen blocks §5](sixteen-five.md). In the smaller source of size $m$ it would have at least $2m-11$ vertices. At seven the missing graph is a matching. For $m=8,9,10,11$ the required $10,21,36,55$ missing pairs exceed the allowed $8,13,20,27$ respectively. Hence only $E$ is shared and the two sizes satisfy $m+m'\le18$.

Three claimants have pairwise intersection just $E$ and at most one has size eleven, all others at most ten. Three short families glue on $E,z$ within $1+6+5+5=17$ blocks. Their full union has at least $1+3(7-1)=19$ blocks, giving a witness by growth. Thus there are at most two claimants.

For a collision the **whole closure** of the first source has at most $18-m'$ blocks. Indeed the full initial union has $u\ge13$ and the support intersection is exactly $E\cup\{z\}$ by frequency. Grow the closure in the presence of the entire other source. Each distinct insertion adds exactly one new point to the joint support since any saving contradicts frequency below eighteen, and reaching eighteen gives a witness. Thus the support intersection stays unchanged. A first return to a block of the other source besides $E$ would require four points of $E\cup\{z\}$, forbidden by packing and geometric absence. Counting the union proves the bound.

## 2. Capacity and prices

A used outside pair of a donor on $j$ blocks has price $\min(\rho,2A_J/(2A_J+j))$. Unused and discarded pairs have price zero. The available credit $\rho-p$ is split equally in case of two claimants, so the effective price per such claimant is $(\rho+p)/2$. For a source with effective price sum $W$ we require
$$
                        \rho(2A+m+R)-2A-W\ge0.                      \tag{2}
$$
This suffices simultaneously, since every credit is assigned at most once in total and a donor that is a source gives zero credit. A donor of external size $a'=j-1$ has price at most $\min(\rho,a'/(a'+1))$ with the extra cap $13/16$ at $a'=5$ by [fourteen blocks §3](fourteen-five.md).

By [donor intersections §1](donor-intersections.md), different requests of this source use different donors whose external block sets intersect pairwise in at most one element, inside $v\le17-m$ available external blocks. Repeated singletons are allowed. If any request is shared then $v\le11-m$ by §1, even for the other requests.

For $m=7,\ldots,10$ use the following baseline $p$ and upper excess over $pR$. The third column is a minimum of the left side in (2) with $pR$ in place of $W$, on the demanding rows in the [small histograms](eleven-five-counts.txt) from [eleven blocks §5](eleven-five.md).

| $m$ | $p$ | Minimum baseline margin | Excess bound |
|---:|---:|---:|---:|
| 7 | $3/4$ | $3/10$ | $13/72$ |
| 8 | $3/4$ | $71/245$ | $1/4$ |
| 9 | $5/7$ | $144/245$ | $2/5$ |
| 10 | $2/3$ | $62/49$ | $7/12$ |

Without a collision, at seven the sum of external sizes is at most $10+3$ by the opposite-root bound in donor intersections §2. Each surcharge is at most $a'/72$. At eight four external sets of size at least four on nine points are impossible, since sixteen incidences force at least seven pair intersections by convexity. Thus at most three surcharges of at most $1/12$ occur. At nine and ten each surcharge is at most the table bound times $\binom{a'}2/\binom{17-m}2$. Sum over the disjoint external pairs. If there is a collision, overprice even the unique claims at the double rate. A positive surcharge requires $2a'-1>11-m$, so at most one fits and the same bounds suffice. These scalar checks are included in [prices](check_eighteen_prices.py).


## 3. Eleven through seventeen

The search below proves the individual tests
$$
                        2A-5m+\beta\le PR                          \tag{3}
$$
for demanding sources. The final column is the minimum in (2) over **all** integer pairs $A,R\ge0$ satisfying (3), $5m\le2A\le\min(m(m-1),12(m-2)+2)$ and $2A+m+R\le m^2$, at the indicated price majorants. The degree bound comes from [mark times (1)](mark-times.md), and the last bound counts the $m$ outside points per root inside the support. See [exact arithmetic](check_eighteen_prices.py).

| $m$ | $P$ | $\beta$ | Upper bound on $W$ | Minimum |
|---:|---:|---:|---|---:|
| 11 | 1 | 3 | $2R/3+1/3$ | $3/35$ |
| 12 | 1 | 2 | $2R/3+1/6$ | $103/1470$ |
| 13 | 1 | 1 | $W_{13}$ below | $5/196$ |
| 14 | 1 | 1 | $\max(2R/3,3/4+(R-1)/2)$ for $R>0$ | $5/196$ |
| 15 | 2 | 2 | $R/2+\mathbf1_{R>0}/6$ | $137/735$ |
| 16 | 2 | 1 | $R/2$ | $43/245$ |
| 17 | 5 | 1 | $0$ | $6/245$ |

At eleven a collision leaves no donor budget, hence effective price at most $\rho/2$. Otherwise, of the six available external blocks, each lies in at most two three-sets, so there are at most four three-sets. One four-set permits at most one three-set, and any larger set permits none. This gives the first majorant without a Pasch exception. At twelve there are at most two three-sets on five available blocks, or a single larger set and no other positive surcharge over $2/3$. For thirteen use $W_{13}(0)=0$ and, for $R>0$,
$$
  W_{13}(R)=\max\left(\frac{2R}3,\frac45+\frac{R-1}2,
       \frac34+\frac23\min(3,R-1)+\frac{(R-4)_+}2\right).
$$
A four-set uses every pair. A three-set permits at most three pairs, each incident to the fourth point. The bounds for fourteen through seventeen use at most three, two, one and zero available blocks respectively. At fourteen take zero cost at zero requests.

In particular (3) at fourteen excludes $A=36,R=2$ and at fifteen excludes $A=37+R$ even before testing the price or realizability of the proposed external donors. The old $k=17$ large-source searches are not used in (3). Summing (2) now pays for all retained ordered angles with at most $\rho(n-5)M$. The total number of ordered angles is at least $M(5(n-3)d-10)$ by Cauchy on the degrees of triples. This proves (1) with the omission cost of §1, subject to the computational inputs.

## 4. Search and new requests

The search target is now $M_0\in[11,17]$ blocks and maximum member degree $5\le D<M_0$. Start with $01234,01256$ and explore the entire projected tree at the distinguished maximum-degree root first. It is connected by [old points §7](old-points.md). Then continue by any spanning growth. Each insertion has a four-point old set called its mark and one fresh point. It hits an existing root if the mark consists of three points of that root and one outside point in its member projection. These and only these angles enter the component, and each hit adds exactly the fresh point to the old projection by nonmerger. Keep the root fixed in incidence keys. As in [eleven blocks §5](eleven-five.md), any identical rooted incidence keys give an actual rooted isomorphism by undoing the two block permutations and matching the multisets of point columns. The spanning component of a tight prefix is unique.

At a prefix of $q$ blocks let $s=M_0-q$, $A_0$ be the current member angle count and $R_0$ the current requests using the **same final short limit**. A four-set of prefix points used as a future mark is called pure. By [order freedom](general-depth.md) the corresponding block can be moved immediately after the prefix. Its mark is uncovered there and has a positive hit count $h$. Its hits on the prefix are unchanged by this move. Let $w$ count current requests $(E,z)$ with $T\setminus E=\{z\}$. This bounds the number of lost old requests from the insertion, by [clean flags §4](clean-flags.md). A mixed mark using at least one post-prefix point cannot remove any old request and has at most two prefix hits by [birth labels §1](birth-labels.md).

For a pure mark $T$ moved first, let $u$ be its fresh point. We certify $c$ new requests of the form $(E,u)$ at prefix roots as follows.

1. Ban every root meeting $T$ in three points, since the new block is a geometric neighbour. At each root take the union of that block $E$ and the supports of all independent tight prefix subsets containing $E$. Ban $E$ if this union contains all of $T$. Indeed a new independent tight family through $E,u$ must contain the inserted block. At size two it is already excluded by geometric adjacency. Otherwise deleting the inserted block leaves an independent tight family containing $E$ and using every point of $T$, by heredity and the fresh point. Thus every unbanned root passes both exclusions.
2. Let $l$ be the short limit and $a_0=q+1-l$. For $a_0\le0$ every unbanned root qualifies, using the whole extended prefix. Otherwise let $p$ count private points of the prefix off $T$. Each belongs to a different block, by heredity after deleting one block. When $p<a_0$ use $c=0$. Otherwise delete $a_0$ such blocks, retaining $E$ if possible. Each deletion removes exactly one point and leaves a tight spanning component. Indeed the removed point is private also after the insertion, and heredity prevents the block from having a second private point. Add it back last. By nonmerger a spanning component on at least three blocks can only descend from one spanning the old blocks, since a newly created component is an isolated angle. Repeat this argument. Thus every retained $E$ has a member angle in a tight short witness for $u$. If $p>a_0$ take the full unbanned count by choosing deletions separately at each root. At equality subtract $a_0$ from that count with a floor at zero.

Contributions $c$ from different pure marks refer to distinct fresh points. To check a particular one, put that pure block first. By persistence, loss requires a later geometric neighbour containing that fresh point and three points of its prefix root. Thus **only mixed marks can erase these contributions**, regardless of which order was used to certify each one. If $H$ is the maximum prefix triple multiplicity, at a mixed mark with $h'$ prefix hits the number of such erasures is at most $H-h'$. Indeed hits and erasures require the same prefix triple, erasures use nonmember angles, and at most one post-prefix point can then be in the mark. With fewer than three prefix points both counts vanish.

## 5. Six simultaneous tests and the first move

Put $g=\sum_i\min(s,D-d_i)$ over the current member degrees, $I=2A_0-5M_0+\beta$, $a=I+s(s-1)$, $b=I+sD$, and
$$
           S=\min(a+2g,b+g).
$$
For $x$ future angles from old to new blocks, $x\le g$. The final score $2A-5M_0+\beta$ is at most $\min(a+2x,b+x)$ by counting new pairs and summing new degrees. Require $S\ge\beta$ for demand and $S>P\sum_i(R_i-s)_+$ by persistence, where $R_i$ are current request counts. At $s=0$ these are exactly demand and violation of (3).

For $j=0,1,2$ start from $S,b,a$ respectively and subtract $PR_0$. The necessary condition is strict positivity after adding upper bounds on the sum of the following values for the $s$ insertions. Use each of two columns for each $j$.

| Mark | Old requests | Also count certified fresh requests |
|---|---:|---:|
| Pure | $jh+Pw$ | $jh+P(w-c)$ |
| Mixed | $2j$ | $PH+(j-P)_+\min(H,2)$ |

The mixed upper bound in the second column maximizes $jh'+P(H-h')$ over $0\le h'\le\min(H,2)$. The six comparisons follow from §4 and do not require a common maximizing list.

Separate the slots into $D-d_0$ remaining root hits and the rest, with $d_0$ the current degree of the distinguished root. A pure mark's class is fixed by its current hits. In each class maximize each list separately by taking the top values up to the number of slots, padding with that many copies of the mixed bound. Pure marks cannot repeat. Write $s_j$ for one resulting slack including its starting term, suppressing the column. Require all six positive.

For the next phase, root hits if any remain and nonhits otherwise, let $p$ be its slot count, $f_j$ the mixed bound, $v_j(T)$ the pure value, $l_j$ the smallest selected value there, and $b_j$ the slack with the entire phase sum subtracted. Only pure marks can come next. For any actually used pure mark in this phase necessarily
$$
                       s_j+v_j(T)>l_j
$$
for every test, by forcing its selection and dropping the smallest selected value if necessary. For **one fixed test** the maximum-valued actual pure mark of this phase must also satisfy
$$
                b_j+v_j(T)+(p-1)\max(f_j,v_j(T))>0.
$$
It can be moved first by order freedom, since the phase is current and its class does not change. At least one pure mark exists in that phase because an immediate next block has all its old points in the prefix. Choose the test leaving the fewest options for the entire state. Use the second comparison only for this one test and the first comparisons for all six. This preserves a completion whenever one exists. Requiring simultaneous maximizers would be invalid.


## 6. Implementation and evidence

[Search](check_eighteen_five.cpp), [standard runner](run_eighteen_five.py), [bounded permutation runner](run_capped_five.py), [standard log](eighteen-five-low.txt), [five extra branches](eighteen-five-high.txt). The standard runner covers all $D$ at $M_0\le15$ and $D\le13$ at $M_0=16,17$. For $D\ge14$ at sixteen and seventeen use the second runner with the stronger $\beta=3,2$ respectively. Both runners checkpoint completed branches atomically using source or executable identities. Here is a local reproduction sequence from the directory of this note with an existing temporary directory.

~~~sh
clang++ -O3 -std=c++17 -Wall -Wextra -pedantic check_eighteen_five.cpp -o tmp/check_eighteen_five
python3 -B run_eighteen_five.py
python3 -B run_capped_five.py
python3 -B check_eighteen_logs.py
python3 -B check_eighteen_prices.py
python3 -B check_eighteen_pruning.py
~~~

The C++ code uses an 18-block allocation, with at most 23 points, 18-bit block masks and 23-bit point masks. Incidence degrees use descriptor positions 1 through 18, intersection sizes 19 through 24 and the distinguished root flag position zero. At most $10\cdot18$ triples and $10\cdot18^2$ updates marking four-sets arise before clearing the touched entries. Histograms need positive values at most $18(2+10)$ under the argument bounds. Every tight subset is considered in inherited order. Its first two blocks must form a geometric angle and all subsequent insertions add exactly one point, since they cannot add less in the suborder. For the independent test stop at the first internal member angle. For the short test record the endpoints of all internal member angles through the limit. When the prefix already fits, every root uses the entire prefix as a short witness. The independent test still has no size cap.

The two original unrestricted permutations runs that had reached $(16,14)$ and $(17,14)$ were interrupted after incurring excessive work on symmetric keys. No partial result on these branches was used. The second runner limits the number of relabellings for each key to 1,024 by keeping some groups of blocks in input order. This can only leave extra representatives, since equal keys still supply actual rooted permutations. Across the five new branches 4,288 groups were treated this way. An early trial of the extra request estimate omitted the geometric exclusions at the new point. It was corrected before the reported search and the trial records were not used.

[Log checker](check_eighteen_logs.py) verifies the 63 branches, settings, 784 consecutive layers, 47,905,218 attempted children after filtering, 18,065,191 retained keys summed over all layers and zero final survivors. Only 17 final children needed the exact terminal comparison. The logs do not themselves certify the pruning or the isomorphism search.

[Direct comparison](check_eighteen_pruning.py), seed 1500, constructs 72 actual completions on seven to twelve blocks. It rebuilds the member graph, enumerates tight subsets directly, and checks the combined lower bound on requests. In addition it places each demanding completion one unit on the violating side by setting an artificial bonus, checks that the actual C++ predicate leaves an available pure next move from that completion at each tested prefix, then checks both sides of the terminal comparison. The first test harness used the original point numbers after reordering the blocks, invalid for the code's initial interval of point labels. Renumbering points upon first appearance fixed the harness. The actual searches always append the next point. The final checks passed on 612 prefixes, 2,130 pure and 270 mixed marks, 2,840 certified fresh requests out of 2,847 measured immediately, 1,485 continuation checks and 378 terminal checks. This tests the predicate with positive controls. It does not independently reproduce all classes.

This remains a local computer-assisted result. The angle and frequency arguments, the new first-move test and the small histograms remain dependencies. No Lean certificate or independent full replay is claimed.


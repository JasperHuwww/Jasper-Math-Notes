# Repeated requests and charging inside one closure

[COMPUTER-ASSISTED, provisional, high priority independent review] This is a separate argument for $k=14$ building on [thirteen blocks](thirteen-five.md). As there, let $\rho=34/41$, and work in a partial $S(4,5,n)$. We obtain the same finite inequality (1) there, with $N_{14}$ counting sets of fourteen blocks on at most nineteen points. The two new issues are repeated requests from seven-block sources and donors that can themselves be sources.

## 1. Retention and collisions

Use [eleven blocks §2](eleven-five.md) with the frequency threshold for large components set at **seven** blocks instead of eight. Thus every surviving large component has at each root at least thirteen partners in the original large list. The discarded angle estimate is unchanged. The local extension proof [clean flags §1](clean-flags.md) applies to any family of $8\le u\le13$ blocks containing a frequent root and a retained angle, since $u+7\ge15$.

In a retained component $C=m$ by [old points §7](old-points.md). Take every component with $14A>34m$ as a source, so $7\le m\le13$. Use [clean flags §2](clean-flags.md) with the short limits $4,5,5,6$ at $m=7,8,9,10$ and seven for $11\le m\le13$. In particular two short witnesses with a shared request contain at most thirteen blocks in total.

Suppose two distinct sources request the same pair $(E,z)$. Their union has at most thirteen blocks by gluing the two short witnesses and growing. It has at least eight, since otherwise both are spanning components on the same tight seven-block family, impossible by [nonmerger](old-points.md). If they share two or more blocks the proof of clean flags §2 now excludes the collision. Thus they share only $E$, and necessarily both have size seven. A third requesting component would be another seven intersecting each of the others only in $E$. Glue the three short witnesses using $E,z$ to get at most ten blocks on at most their number plus five points. Grow in the union of nineteen blocks to reach fourteen, impossible.

In a double request the two whole families span at most $12+12-6=18$ points with thirteen blocks. No projected incidence at $E$ can use $z$. Its neighbour would be external by the geometric exclusion in each family, and adds at most one point. Thus a double request splits a genuinely unused pair into two halves.

## 2. A common allowance for all donors of one source

Measure capacity in ordered angles, at $\rho$ per outside pair. Initially a source needs $2A-\rho(2A+m)$ extra capacity. A uniquely requested pair gives capacity $\rho-p$ where the price $p$ is as follows.

* An unused or discarded pair costs zero.
* A pair used by a retained nonsource costs its uniform allocation $2A_J/(2A_J+j)$ for donor size $j$.
* A pair used by another source costs $\rho$ and stays with that source. This convention gives no credit at the requesting end and makes cycles immaterial.

A double request gives $\rho/2$ per requesting source. All positive credits come from distinct pairs or their two halves, and every nonsource remains within its reduced budget. For a retained donor the price is exactly $\min(\rho,2A_J/(2A_J+j))$.

Fix a source $K$ of size $m$. Every retained donor supplying a requested pair meets $K$ just at its root $E$, and their supports intersect precisely in $E\cup\{z\}$. This follows from clean flags §2. Thus one donor can supply at most one requested pair to this source. Moreover **all** donor families are contained in the same closure of a member angle of $K$. Start with that angle, explore all of $K$, add the donor neighbour using $E,z$ and then explore the donor. Closedness gives the assertion simultaneously for every donor. The closure has at most thirteen blocks.

Consequently $j\le14-m$ for each donor. At least $A_J-(j-1)$ of its member angles are pairs wholly among the at most $13-m$ blocks of this closure outside $K$. No two different donors use the same angle. In particular
$$
      \sum_J (A_J-j+1)_+\le \binom{13-m}{2}.                          \tag{2}
$$
This simultaneous restriction is stronger for the present purpose than separate size bounds.

## 3. Small sources

Use baseline prices $p_m=3/4,3/4,5/7,2/3$ at $m=7,8,9,10$, respectively. Since $\rho/2\ge\rho-p_7$, even a split request gives the baseline credit. Every other loss from baseline is at most $(p-p_m)_+$. For a donor of size six one has $A_J\le13$. Indeed fourteen or more angles give a five-clique. By [eight blocks §2](eight-five.md) this is either a simplex whose owners miss at least two pairs to the last block, or a pencil of five. A sixth block missing the common triple meets at most three pencil members in three points. If all six share that triple no angle links exist inside this family. Each possibility contradicts fourteen angles.

The table gives the minimum margin $\rho(2A+m+R)-2A-p_mR$ at the baseline prices from the [histograms](eleven-five-counts.txt), and an upper bound on the total surcharge from (2).

| $m$ | $(A,R)$ at minimum | Minimum margin | Maximum surcharge |
|---:|:---|---:|---:|
| 7 | $(18,6)$ | $11/82$ | $9/80$ |
| 8 | $(22,12)$ | $3/41$ | $3/46$ |
| 9 | $(27,18)$ | $90/287$ | $3/35$ |
| 10 | $(33,24)$ | $38/41$ | $1/12$ |

[Exact arithmetic](check_fourteen_five.py) takes $2\le j\le14-m$, $1\le A_J\le\binom j2$ with the size-six exception. Each positive surcharge has positive integer cost $A_J-j+1$. The upper bound allows arbitrary repetitions of donor types. Start with zero at capacity zero and at each higher capacity take the maximum of the previous bound and every affordable surcharge plus the bound at the capacity remaining after its cost. All four margins exceed these allowances.

## 4. Larger sources

At $m=11,12,13$ use $p_m=2/3,1/2,0$ from the donor size bound. It suffices to exclude a source with
$$
                 6(14A-34m) > h_m R,\qquad
                  (h_{11},h_{12},h_{13})=(40,81,204).                \tag{3}
$$
These coefficients are $6(34-41p_m)$. Use [thirteen blocks §3](thirteen-five.md) with the short size limit seven. All projections are connected, so the initial root has maximum degree $D\ge5$ and every row has cap $D$. In (5) there take $C'=q$ for prefix size $q$ and upper contribution $7D-34$ from each new row. The same loss bound $R_*$ applies by [clean flags §4](clean-flags.md). Reject a prefix whenever $6S\le h_m R_*$. At the final layer this rejects exactly the families satisfying the desired inequality. The [C++17 checker](check_fourteen_five.cpp) uses assertions and arguments $m,D$ with $5\le D<m$. The incidence descriptors now use indices one to thirteen for vertex degrees and fourteen to nineteen for intersections. There are at most eighteen support bits and at most $13^2\cdot10$ weight updates.

[All 21 logs](fourteen-five-checks.txt) show no violations of (3). The penultimate layer sizes in order of increasing $D$ are $(0,0,16,45,104,277)$ at eleven, $(0,0,0,0,0,1,2)$ at twelve and $(0,0,0,0,0,0,1,1)$ at thirteen. This finishes the capacity test and hence (1) of thirteen blocks with $k=14$. No unrooted enumeration at these sizes or formal verification is asserted.

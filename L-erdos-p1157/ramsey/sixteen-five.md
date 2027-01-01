# Joint counting of gains and losses for strength-four quintuple systems

[COMPUTER-ASSISTED, provisional, high priority independent review] This extends [fourteen blocks](fourteen-five.md) with a smaller margin. Use the same hypotheses. Here $\rho=204/245=5/6-1/1470$. With $a=\binom{k-1}2$, $M$ blocks of size five and $d=5M/\binom n4$ the bound for $k=15,16$ is
$$
      2a\binom{k}2N_k
       \ge M\big(5(n-3)d-10-\rho(n-5)-3a(k-2)\big),                  \tag{1}
$$
where $N_k$ counts unordered $k$-block sets spanning at most $k+5$ points. For $k\le14$ use the stronger rate $34/41$ instead. For both additional counts, coverage at least $1-\eta$ at fixed $\eta<1/1225$ therefore ensures that a largest class in any six-colouring has $\Omega_\eta(n^5)$ such sets. Its coverage exceeds $204/1225$ by at least $(1-1225\eta)/7350$.

## 1. Shared requests

Consider $k=15,16$. Use [fourteen blocks §1](fourteen-five.md) with the same threshold seven for frequency. Use as sources only surviving components with $2A/(2A+m)>\rho$. This is a subset of the previous source types. Take short size limits $4,5,5,6,7$ at $m=7,8,9,10,11$. For $m\ge12$ take seven at $k=15$ and eight at $k=16$.

If two sources request the same pair their union has $u<k$ blocks, by gluing both short sets and growing. In fact $u\ge10$. Otherwise both sizes are at most nine. Each source on seven, eight, or nine blocks misses at most three, eight, or fourteen pairs, respectively. If the sizes are $m,m'$, there are at least $m+m'-9$ common blocks. For the five cases $(7,7),(7,8),(7,9),(8,8),(8,9)$ the number of pairs among them is at least $10,15,21,21,28$ respectively, larger than $6,11,17,16,22$. A pair in both components is impossible. Equal families of nine blocks are excluded by nonmerger. Thus $u+7\ge k+1$, and the frequency argument and clean test exclude two or more shared blocks.

Consequently $u=m+m'-1$, with $m+m'\le k$. The possible size pairs are $(7,7),(7,8)$ and, at sixteen only, $(7,9),(8,8)$. Three requesters would intersect pairwise only in the root. Their three short sets can be glued using the root and the requested point, giving at most thirteen blocks, then grown in a union of at least nineteen to $k$. Thus at most two requests occur. If a double request has a donor of size $j$, the donor intersects both sources only in the root. The sources together span at most $u+5$ points. Grow from their union by adjoining the supplying neighbour and then exploring the donor. Every new block adds at most one point. Hence $j\le k-u$. This applies also to a discarded donor.

Divide the remaining credit of a double request equally. Each requester receives at least $(\rho-(j-1)/j)/2$ for a retained donor, or $\rho/2$ for an unused or discarded pair. The largest possible $j$ is three, so this covers the baseline credit $\rho-3/4$ at sizes seven and eight. At size nine a double request is unused since $j\le1$, more than covering $\rho-5/7$.

## 2. Simultaneous donor costs

Use [fourteen blocks §2](fourteen-five.md) with the present $\rho$. A single request gets credit $\rho-\min\{\rho,2A_J/(2A_J+j)\}$ for a retained donor $J$, including credit zero for a donor which is itself a source. The common integer budget is now $\binom{k-1-m}{2}$ for the costs $(A_J-j+1)_+$ of distinct donors, each with $j\le k-m$. As before two different pairs at a source cannot have the same donor. Double requests need no extra allowance.

Here are baseline prices $p$ and upper bounds on the sum of all surcharges $\max(0,\min(\rho,2A_J/(2A_J+j))-p)$. The last column is a lower bound on $\rho(2A+m+R)-2A-pR$.

| $m$ | $p$ | $k=15$ | $k=16$ | Margin |
|---:|---:|---:|---:|---:|
| 7 | $3/4$ | $13/80$ | $9/40$ | $3/10$ |
| 8 | $3/4$ | $9/80$ | $13/80$ | $71/245$ |
| 9 | $5/7$ | $22/161$ | $29/140$ | $144/245$ |
| 10 | $2/3$ | $1/6$ | $11/42$ | $62/49$ |
| 11 | $2/3$ | $1/12$ | $1/6$ | $442/2009$ |

At eleven the margin follows by the fourteen-block test at $34/41$ since $2A+11+R\ge65$ and $65(\rho-34/41)=442/2009$. Below eleven use the earlier histograms. [Rational check](check_sixteen_five.py) verifies both tables here by the integer recurrence of fourteen blocks §3.

For larger sources write $b=k-m$. To cover all charges it suffices to prove
$$
           492A-1224m+\gamma\le P R.                                \tag{2}
$$
Here $P=6(204-245p)$ and $\gamma$ rounds $6\cdot245$ times the surcharge upper bound up to the nearest integer if necessary. Multiplying the margin inequality by $6\cdot245$ gives exactly this sufficient test.

| $b$ | $p$ | Surcharge | $P$ | $\gamma$ |
|---:|---:|---:|---:|---:|
| 1 | $0$ | $0$ | 1224 | 0 |
| 2 | $1/2$ | $0$ | 489 | 0 |
| 3 | $4/7$ | $2/21$ | 384 | 140 |
| 4 | $2/3$ | $1/12$ | 244 | 123 |

## 3. Testing a prefix

As in [old points §7](old-points.md) start at a maximum degree root $D$ and explore its projection tree first. All rows stay connected. A violating source has $D\ge5$. At prefix size $q$ let $s=m-q$ and $A'$ be the member angle count so far. Define $G=246$ and
$$
  g=\sum_i\min(s,D-d_i),\quad I=2GA'-1224m+\gamma,\quad
  a_0=I+Gs(s-1),\quad b_0=I+GsD,\quad
  S=\min(a_0+2Gg,b_0+Gg).
$$
Here $d_i$ are current degrees. Reject degrees above $D$. If $x$ new angles have an old and a new endpoint, then $x\le g$. The final left side of (2) is at most $a_0+2Gx$ by counting new pairs. It is also at most $b_0+Gx$ by summing degrees. Thus $S$ is an upper bound.

Let $R'$ count clean requests inside the prefix at the same short limit. For each four-set $T$ of prefix points not already covered by a prefix block, count
* $h(T)$, the roots $E$ with $T\setminus E=\{z\}$ and $z$ in the member projection at $E$,
* $w(T)$, the roots with $T\setminus E=\{z\}$ requesting $z$.

These use the **same** four-set. At an insertion whose four old points $T$ are all prefix points, the number of acquired angles with prefix roots is at most $h(T)$. Indeed at a prefix root its projection gains just one fresh point per subsequent neighbour and cannot acquire any previously missing prefix point. The insertion can remove at most $w(T)$ of the original requests by [clean flags §4](clean-flags.md). Each such $T$ is used at most once.

If the four old points include a post-prefix point then no original request can disappear on this insertion. Any angle to a prefix root needs three prefix points of the four, and all such roots contain the same triple. Thus the number of new such angles is at most the maximum multiplicity $\Delta$ of a triple in the prefix.

Take the list of pairs $(h,w)$ over all eligible four-sets and append $s$ copies of $(\Delta,0)$. Write $L(c)$ for the sum of the $s$ largest values of $ch+Pw$ on this list. If the final family violates (2), all of the following must hold:
$$
 \begin{split}
 S &> P\sum_E(R'_E-s)_+,\\
 a_0+L(2G)&>PR',\qquad b_0+L(G)>PR',\qquad S+L(0)>PR'.
 \end{split}                                                       \tag{3}
$$
For the first test use at most one disappearance per insertion per root. For the others use the respective upper bounds on the final score, adding the possible cost of lost requests on the same insertions. The three top lists may differ. At $s=0$ the first comparison is the actual violation. Thus no extension is lost by pruning whenever one test fails.

[Direct check](check_joint_insertions.py), seed 1484, compared the combined terms against actual changes in 480 prefixes of sixty eleven-block families. There were 5,760 weighted comparisons, 1,392 insertions with the four old points in the prefix and 768 with a later point. The test included 244 occasions with both $h,w>0$ and 258 lost requests over all prefixes. This tests the inequalities and does not replace the search.

## 4. Search record

The two C++17 programs [size fifteen](check_fifteen_five.cpp) and [size sixteen](check_sixteen_five.cpp) use assertions. For each target $k$, inputs are $m=12,\ldots,k-1$ and $D=5,\ldots,m-1$. They use the rooted key and generation of [eleven blocks §5](eleven-five.md). There are at most fifteen blocks in the search, hence the block incidence masks fit in sixteen bits. Point sets have at most twenty bits. Each prefix root supplies ten triples, and for each triple at most fifteen distinct outside labels in its projection or request list. The tables of active triples and four-sets have space for 150 and 2600 entries respectively. Covered four-sets are zeroed before sorting. The tests on requests and the joint score are used from prefix size six.

The [24 logs for fifteen](fifteen-five-checks.txt) and [34 logs for sixteen](sixteen-five-checks.txt) have no surviving family at the respective terminal sizes. In order of increasing $D$ the penultimate counts are $(0,0,0,0,0,1,1)$ at $m=12$ and $(0,0,0,0,0,0,1,1)$ at $m=13$ for both targets. Every penultimate count at $m\ge14$ vanishes. This establishes (2) subject to the search, and the same summation of ordered angles as in [eleven blocks §2](eleven-five.md) now gives (1).

The computations share the generator and joint test. In particular these are two target ranges, not two independent certifications. The numerical comparisons are rational and the mathematical and implementation steps still merit independent audit.

## 5. A restriction on longer collisions

[PROOF, provisional] If a pair of components retained with tight closures share at least two blocks and request the same pair under the clean test, **neither can have a member angle on their common blocks**. Indeed if the first has such an angle, grow the entire second component from one of its own angles and then the first from the common angle. This is a permitted growth from a retained angle, tight throughout, with final size below $k$. The support inequality in [clean flags §2](clean-flags.md) then forces the intersection to be tight and to use the requested point. Both have internal angles by the clean test, contrary to nonmerger. This deduction does not require the frequency cutoff.

For $k=17$ consider sizes from seven up with the current source threshold, frequency cutoff at size seven and short limits at most eight. In a collision, if the union has at least eleven blocks the frequency test still applies. Otherwise in the smaller family of size $m\in\{7,8,9,10\}$ at least $2m-10$ blocks are shared. They cannot be independent in its member graph. Indeed the numbers of pairs among them are at least $6,15,28,45$, exceeding the respective maximum numbers $3,8,14,20$ of missing pairs. Thus again only the root can be shared. At a double request from two seven-block sources the donor may now have size four. Its uniform rate $3/4$ would give only $(\rho-3/4)/2$ credit per source, short of the baseline in §2. To extend this method one can include double requests in the closure budget at their actual effective prices and bound the number of transfers as well as their total outside angle cost. No seventeen-block conclusion is used here.

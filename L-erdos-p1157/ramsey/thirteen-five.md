# Six colours through thirteen blocks in partial S(4,5,n)

[COMPUTER-ASSISTED, provisional, high priority independent review] The finite inequality (1) of [eleven blocks](eleven-five.md) holds throughout $3\le k\le13$. Explicitly, in a partial $S(4,5,n)$ let $M$ be the number of blocks and $d=5M/\binom n4$. Write $a=\binom{k-1}2$ and let $N_k$ count unordered sets of $k$ distinct blocks on at most $k+5$ points. Then
$$
  2a\binom{k}2N_k
  \ \ge\ M\left(5(n-3)d-10-\frac{34}{41}(n-5)-3a(k-2)\right).       \tag{1}
$$
In a six-coloured packing covering at least $1-\eta$ of the four-sets, for fixed $\eta<1/205$ and sufficiently large $n$, a single largest class thus contains $\Omega_\eta(n^5)$ such sets at **each** block count. Its margin in $d$ is at least $(1-205\eta)/1230$. No typicality or common core is assumed. The proof does not settle arbitrary block counts for six colours.

It suffices to address $k=12,13$. Keep the omissions and costs of [eleven blocks §2](eleven-five.md) and take all remaining sources with $14A>34C$ there. Each source has $m\ge7$, hence $2m\ge k+1$. Use the [clean flags](clean-flags.md) tests with short size limit
$$
                     a_m=\min(6,\lfloor(m+2)/2\rfloor).
$$
All requested pairs are distinct. A used pair at a source of size $m$ has donor size $j\le k-m\le6$. It is enough to account for retained donors.

## 1. When the donor can pay less

We want upper bounds $p$ on the original allocations moved with each requested pair, as follows.

| source | $m=7,8$ | $m=9,\ A\ne27$ | $m=9,\ A=27$ | $m=10$ | $m=11$ | $m=12$ |
|---|---:|---:|---:|---:|---:|---:|
| $p$ | $3/4$ | $3/4$ | $7/10$ | $2/3$ | $1/2$ | $0$ |

Uniform allocation at a donor costs at most $(j-1)/j$. This suffices except at $j=5,6$ and at $j=4$ serving $m=9,A=27$. In each exception **only one pair of that donor can be requested by all sources together**.

Indeed fix such a donor $J$. Its represented family meets the source only at $E$ and their supports intersect precisely in $E\cup\{z\}$ by the proof of [clean flags §2](clean-flags.md). A second request to $J$ from the same source must be identical. Suppose distinct sources of sizes $m,m'$ with angle counts $A,A'$ both request from $J$. Take the entire donor together with both short witnesses. Adding a short witness to the current family costs at most one point per new block. If just its root is shared, use the additional shared point in the donor support. Otherwise use the hereditary span bound on the shared blocks. We have
$$
                     j+a_m+a_{m'}-2\le k.                           \tag{2}
$$
For $k=12$ the only exception is $j=5$ with two sevens. At $k=13$ we have two sevens for $j=6$, sizes seven or eight for $j=5$, and sizes seven through nine with one special nine for $j=4$. These give (2) directly. Grow both sources from their indicated angles. Reaching $k$ blocks would give a witness containing a retained angle. Hence their unions with $J$ occupy at most $k-1$ blocks.

The two families outside $J$ therefore share at least
$$
            i=(m-1)+(m'-1)-(k-1-j)
$$
blocks. The two components have disjoint member angles, so necessarily
$$
           \binom i2\le\left(\binom m2-A\right)+
                            \left(\binom{m'}2-A'\right).            \tag{3}
$$
At sizes seven, eight, nine the respective upper bounds on missing pairs are $3,8,14$ by the source threshold, and the special nine misses only nine. At $j=6$ we have $i=6$, giving $15>6$. At $j=5$ use the harder case $k=13$. Two sevens, seven and eight, or two eights respectively give $10>6,15>11,21>16$. At $j=4$ the special nine with seven, eight, or nine gives $15>12,21>17,28>23$. All contradict (3).

Now at such a donor allocate at most $p$ on that pair and at most $34/41$ on each other pair. This is feasible because
$$
               2A_J\le p+(34/41)(2A_J+C_J-1).
$$
Use $C_J\ge j$ and $A_J\le6,10,14$ at $j=4,5,6$, respectively, the last by the six-clique exclusion in eleven blocks. The hardest size six requires $28\le3/4+33\cdot34/41$. No other pair of that donor moves. In all other cases use uniform allocation as before.

## 2. Source inequality

It remains to show
$$
        \frac{2A+pR}{2A+C+R}\le\frac{34}{41},
        \qquad 14A-34C\le(34-41p)R,                                \tag{4}
$$
where $R$ counts distinct requests. For sizes seven to ten the [histograms](eleven-five-counts.txt) with the above prices give maxima $81/98,53/64,67/81,41/50$. [Rational check](check_thirteen_five.py) verifies the comparisons, donor allocations and rates. Sizes eleven and twelve use the test below. Once (4) holds, the budget summation is unchanged from eleven blocks, proving (1).

## 3. Searching only for a violation

Let $m=11$ or $12$. With $c_i,d_i$ as in eleven blocks, we have $d_i+c_i\le m$. We may again choose the root of maximum degree $D$ among rows with $c_i=1$, and $D\ge5$. To check the only new issue, for $m=12$ each split row has score $7d_i-34c_i\le2$. At least two rows are unsplit because the first two remain unsplit throughout growth. If every unsplit degree is at most four, three or more unsplit rows give total score at most $9\cdot 2-3\cdot 6=0$. With just two, the split degree sum is at most $10\cdot9+8=98$, by counting their internal pairs and the at most eight incidences to the two unsplit roots. Then $2A\le106$ and $C\ge22$, so $14A-34C\le742-748<0$. At eleven each split score is negative.

Use the same rooted growth and permanent tree counts as [eleven blocks §4](eleven-five.md). For a prefix of $q$ blocks with $s=m-q$ still to come put
$$
 g=\sum_i\min\{s,D_i-d_i\},\qquad D_i=D\ (c_i=1),\qquad D_i=m-c_i\ (c_i>1).
$$
Reject degrees above the caps. Writing $A',C'$ for the prefix counts, an upper bound on the final score is
$$
 S=\min\left\{14(A'+g+\tbinom s2)-34(C'+s),\
           14A'-34C'+7g+s\max(7D-34,7(m-2)-68)\right\}.             \tag{5}
$$
The second bound includes all possible new split rows. Reject $S\le0$. Count clean requests locally on this prefix with the same short limit six. For each old four-set $T$ let $w(T)$ count current requests $(E,z)$ with $T\setminus E=\{z\}$. By [persistence under insertion](clean-flags.md) a lower bound for the final request count is
$$
     R_*=\max\left\{\sum_E(R'_E-s)_+,\ \sum_E R'_E-\sum_{h=1}^s w_h\right\},
$$
where $R'_E$ is the current count at $E$ and $w_h$ are the largest weights padded by zeros. The bounds on losses are simultaneous for each extension and do not require a fixed extension order. Reject
$$
          2S\le27R_*\quad(m=11),\qquad
          2S\le68R_*\quad(m=12).
$$
At full size this is exactly (4). The calculation can be skipped before size six.

[Check](check_thirteen_five.cpp), C++17 with assertions enabled, arguments $m,D$ for $m=11,12$ and $D=5,\ldots,m-1$. [All thirteen logs](thirteen-five-checks.txt) contain no complete violating family. The penultimate layer sizes in increasing $D$ are $(0,0,0,1,1,4)$ at eleven and $(0,0,0,0,0,1,1)$ at twelve. The subset loop records the union of blocks and the mask of endpoints of internal member angles for every subset by removing its least index. For a request at $E$, its ten possible four-sets are obtained by adjoining $z$ to each triple of $E$. Each weight is at most the number of roots. At most $12^2\cdot10$ weight updates are needed in a prefix, with at most seventeen support bits. The C++ histogram counts even already covered sets, which only weakens the pruning. The weaker [twelve-block test](check_twelve_five.cpp) addressed just (5) of eleven blocks at the $5/6$ rate. These searches share code. Independent review of enumeration completeness and charge allocation remains desirable.

[REPLAY] [Second implementation](check_thirteen_replay.cpp) recomputes all request tests with direct subset incidence scans and the top weights by partial sorting over triples of each root. On each surviving representative it reconstructs the component from geometric overlaps. All thirteen complete logs matched byte for byte, including attempted extensions and retained isomorphism counts at every layer. This still shares the generator, key and mathematical pruning rule.

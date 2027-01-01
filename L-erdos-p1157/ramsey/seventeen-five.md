# Seventeen blocks in a partial strength-four quintuple system

[COMPUTER-ASSISTED, provisional, priority independent challenge] Let $H$ have $M$ blocks of size five on $n\ge5$ points, no four points covered twice, $d=5M/\binom n4$. Write $k=17$, $a=\binom{k-1}2$, $\rho=204/245$. For the number $N_k$ of unordered $k$-block subfamilies on at most $k+5$ points, we obtain
$$
      2a\binom{k}2N_k
        \ge M\big(5(n-3)d-10-\rho(n-5)-3a(k-2)\big).                 \tag{1}
$$
In particular $N_{17}=o(n^5)$ implies $d\le204/1225+o(1)$. Together with [sixteen blocks](sixteen-five.md) and its inputs, for fixed $\eta<1/1225$ if the system covers at least $1-\eta$ of all four-sets then a single largest class of any six-colouring has $\Omega_\eta(n^5)$ such subfamilies at **each** size $3\le k\le17$. The coverage margin above $204/1225$ is at least $(1-1225\eta)/7350$. This concerns strength four.

## 1. Intersections and pricing

Use [eleven blocks §§2–3](eleven-five.md) with large size threshold seven as in [fourteen blocks §1](fourteen-five.md), and take surviving components with $2A/(2A+m)>\rho$ as sources. They have $m\ge7$ blocks, by the same small-size argument. Use [clean flags §2](clean-flags.md) with short limits $4,5,5,6,7$ at $m=7,8,9,10,11$, respectively, and **nine** above eleven. Write $R$ for the number of requested pairs. Two short witnesses for the same pair have union size at most $9+9-1=17$. Equality would itself give a witness. In every case gluing and growing forces the full union size $u<17$.

Two requesting sources share just the root. For $u\ge11$ use the frequency argument $u+7\ge18$ and the clean test. For $u\le10$ use [sixteen blocks §5](sixteen-five.md), whose argument after establishing $u<17$ is independent of the short limit. In detail the smaller size $m=7,8,9,10$ would give at least $2m-10$ shared blocks. They must be independent in both member graphs when at least two blocks are shared. They contain at least $6,15,28,45$ pairs, respectively, more than the $3,8,14,20$ upper bounds on missing pairs. Hence at a collision $m+m'\le17$. Three requesters would each have size at most ten, pairwise sharing just the root. Their three short witnesses glue at the root and requested point with at most $1+3(6-1)=16$ blocks. Their full union has at least $1+3(7-1)=19$ blocks, allowing growth to seventeen, impossible.

An unused or discarded pair has price zero. A retained donor of size $j$ has price $p(J)=\min(\rho,2A_J/(2A_J+j))$. Credit $\rho-p(J)$ goes to the unique requester or is divided equally between the two requesters. For a double request the effective price per requester is thus $(\rho+p(J))/2$, including $\rho/2$ when the pair is unused. The supplying component intersects each requesting source only in its root. Growing from the full union through the supplier as in sixteen blocks §1 gives
$$
                  j\le 18-m-m'\le11-m
$$
whenever such a supplier exists. On a single request $j\le17-m$. These size bounds hold even for a discarded donor. No positive credit is taken from a retained source.

## 2. Simultaneous losses

Use $p_{\max}(j)=\min(\rho,(j-1)/j)$ with $p_{\max}(6)=\min(\rho,26/32)$ by [fourteen blocks §3](fourteen-five.md). At each size use the baseline price $p$ below. We bound the sum of positive excesses of effective prices over $p$ by $L_m$. It suffices that
$$
                    \rho(2A+m+R)-2A-pR\ge L_m.                     \tag{2}
$$

| $m$ | $p$ | $L_m$ | Lower bound on left of (2) |
|---:|---:|---:|---:|
| 7 | $3/4$ | $1/5$ | $3/10$ |
| 8 | $3/4$ | $17/80$ | $71/245$ |
| 9 | $5/7$ | $41/140$ | $144/245$ |
| 10 | $2/3$ | $5/12$ | $62/49$ |
| 11 | $2/3$ | $1/6$ | $442/2009$ |

At seven a single request with $2\le j\le10$ and a double request with $2\le j\le4$ each have excess at most $(j-1)/60$. By [donor intersections (2)](donor-intersections.md) the sum of $j-1$ is at most $16-7+3=12$. This pays even for a shared request with a four-block supplier. At eight through ten double requests have no excess. For single requests use donor intersections (1) with capacity $\binom{16-m}2$ and integer item cost $\binom{j-1}2$ for the positive values $p_{\max}(j)-p$, allowing repetitions. Use the same maximum recurrence as in fourteen blocks §3. The lower bounds are from the [small histograms](eleven-five-counts.txt) and, at eleven, from fourteen blocks §4 with $65(\rho-34/41)=442/2009$ as in sixteen blocks §2.

At eleven through sixteen one can enumerate the linear families of subsets of $16-m$ points directly, with subset size $j-1$. Any positive excess needs at least two points, so repeated subsets are irrelevant. At eleven at most two triples fit on five points with pairwise intersections of size at most one. A larger subset excludes every other of size at least three. This gives $1/6$. The [exact check](check_donor_intersections.py) verifies both tables and the small-order recurrence. For $m\ge12$ a sufficient form of (2) is
$$
                  492 A-1224m+\gamma\le PR,\qquad
                  P=6(204-245p),\quad\gamma=\lceil1470L_m\rceil.     \tag{3}
$$

| $m$ | $p$ | $L_m$ | $P$ | $\gamma$ |
|---:|---:|---:|---:|---:|
| 12 | $2/3$ | $2/15$ | 244 | 196 |
| 13 | $2/3$ | $1/12$ | 244 | 123 |
| 14 | $4/7$ | $2/21$ | 384 | 140 |
| 15 | $1/2$ | $0$ | 489 | 0 |
| 16 | $0$ | $0$ | 1224 | 0 |

## 3. Large orders

Use [joint insertion tests §§3–4](sixteen-five.md) with the coefficients of (3). For a future insertion whose old four-set contains a post-prefix point, replace $\Delta$ in each extra list position by $\min(2,\Delta)$ by [birth labels §1](birth-labels.md). This insertion cannot remove a prefix request. The test only needs the two-hit bound. The remaining arguments of birth labels are independent of this search.

The [C++17 checker](check_seventeen_five.cpp) uses assertions. For each $12\le m\le16$, the first root is a maximum-degree root, $5\le D\le m-1$, explored first as in [eleven blocks §§4–5](eleven-five.md). Both degree and joint tests are necessary for any violation of (3) by a source. The root is fixed in each intermediate incidence key. All subsets are tested for the independence exclusion, and those of size at most nine for the short witness. Incidence masks fit in 32 bits, with at most sixteen blocks and twenty-one points. The descriptor uses indices 1 through 16 for incidence degrees and 17 through 22 for block intersections. There are at most 160 distinct triples and $16\cdot10\cdot16=2560$ four-set updates before zeroing covered entries, fitting the 2600 entries and 20 extra sorting slots.

The [45 completed runs](seventeen-five-checks.txt) have zero surviving families in both the penultimate and final layers in **every** branch. The logs have one line per layer from three to $m$ and a completion marker per branch. This verifies (3) subject to the search. Summing the capacities after (2) bounds the retained ordered angles by $\rho(n-5)M$. The total is at least $M(5(n-3)d-10)$ by Cauchy. The omission costs of eleven blocks §2 give (1).

The small histograms, size-eleven comparison, rooted generation and pruning share earlier inputs. This is a local computer-assisted result with reproducible branch logs, without independent formal certification.

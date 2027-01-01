# Six colours through nineteen blocks at strength four

[COMPUTER-ASSISTED, provisional, high priority independent review] Use the definitions, pruning proof and ordered-angle count of [eighteen blocks](eighteen-five.md). For a partial $S(4,5,n)$ on $n\ge5$ vertices with $M$ blocks put $d=5M/\binom n4$. Write $N_k$ for the number of unordered sets of $k$ distinct blocks spanning at most $k+5$ points. At $k=19$, $a=\binom{k-1}2$, $\rho=204/245$, the bound is
$$
      2a\binom{k}2N_k
       \ge M\big(5(n-3)d-10-\rho(n-5)-3a(k-2)\big).                 \tag{1}
$$
In particular $N_{19}=o(n^5)$ implies $d\le204/1225+o(1)$. For fixed $\eta<1/1225$ any six-colouring at host coverage at least $1-\eta$ has one class giving $\Omega_\eta(n^5)$ witnesses simultaneously at every size $3\le k\le19$. Use a largest class and the earlier results through eighteen. Its coverage exceeds $204/1225$ by at least $(1-1225\eta)/7350$. No assertion about exact span, nesting or a common point.

## 1. Collisions

Make the same three deletions as at eighteen with the frequency cutoff at seven and threshold $k-1$ partners. The cost in ordered angles is at most $2a\binom k2N_k+3a(k-2)M$. Among the remaining components, a source on $m\le18$ blocks with $A$ member angles again has $2A\ge5m$. Indeed $2A>\rho(2A+m)$ is equivalent to $2A>5m-m/41$. The minimum size is seven. Keep all three request predicates of [eighteen blocks §1](eighteen-five.md) including the full independent-subset exclusion, with the same limits $4,5,5,6,7$ at sizes $7,8,9,10,11$ and nine above eleven.

Suppose two distinct sources of sizes $m,m'$ request $(E,z)$. The short families glue on $E,z$ in at most seventeen blocks at span at most their size plus five, using the hereditary lower bound on their intersection if they share two or more blocks. Grow singly to see that their full union has $u<19$ blocks. At $u\ge13$, frequency forces equality in this span bound by [clean flags §1](clean-flags.md). A common family on at least two blocks would then be tight and contain $E$ and use $z$, impossible by the independent-subset test and nonmerger. At $u\le12$ the stronger degree loss of [collision budget (1)](collision-budget.md) excludes every such intersection. A single shared block already gives $u\ge13$. Thus the intersection is exactly $E$, the common support exactly $E,z$, and $m+m'\le19$.

For three claimants, at most one has size at least ten, and all have size at most twelve. Their three short families glue at $E,z$ with at most $1+8+4+4=17$ blocks since each pair shares just $E$. Their whole union has at least $1+3(7-1)=19$ blocks, giving a witness by growth. This proves multiplicity at most two.

As at eighteen, grow the entire closure of the first source in the presence of the second. While the joint size is below nineteen each new block must add one point by frequency. The support intersection therefore stays exactly $E,z$ and a first return to a block of the second source besides $E$ would violate packing or geometric absence. Size nineteen is impossible. The first closure has at most $19-m'$ blocks. Thus the available external block budget is $v=18-m$, reduced to $v=12-m$ for **all** requests of a source having even one shared request.

## 2. Individual payments

Use [eighteen blocks §2](eighteen-five.md). Each donor with $a'$ blocks off the source costs at most
$$
       f(a')=\min\{\rho,a'/(a'+1),c(a')\},\qquad
       c(5)=13/16,\quad c(a')=1\ \ (a'\ne5).
$$
Take $a'=0$ for an unused pair. A discarded pair costs zero before splitting. At a shared request the upper bound becomes $(\rho+f(a'))/2$ per claimant. Let $R$ be the number of requests and $W$ the total effective price to this source. We need
$$
                       \rho(2A+m+R)-2A-W\ge0.                       \tag{2}
$$
Each credit from an outside pair is then used at most once in total.

For a baseline $p$ bound the sum of positive surcharges over $pR$. By [donor intersections §1](donor-intersections.md) the external block sets use at most $v$ elements, and any two sets share at most one. Repeated singletons cost at most $1/2$ before splitting. All the baseline tests below have no positive surcharge for singletons when allowed, also after the indicated splits. List sizes of positive surcharges in decreasing order with repetitions. For a prefix of $q$ sets of sizes $b_i$ write $\sum b_i=cv+b$ with $0\le b<v$. Necessary tests for $v>0$ are
$$
    \sum\binom{b_i}2\le\binom v2,\qquad
    b_1+b_2\le v+1\quad(q\ge2),\qquad
    v\binom c2+bc\le\binom q2.
$$
The last follows by minimizing pairs of incidences at common elements. The routine collections in [exact arithmetic](check_nineteen_prices.py) branches on every next size at least two satisfying these tests, including the empty list. Each new size consumes at least one pair. This relaxation suffices in the cases using it below.

| $m$ | $p$ | Minimum of (2) at $W=pR$ | Allowed surcharge | Shared case upper bound |
|---:|---:|---:|---:|---:|
| 7 | $3/4$ | $3/10$ | $7/36$ | $81/980$ |
| 8 | $3/4$ | $71/245$ | $1/4$ | $13/196$ |
| 9 | $5/7$ | $144/245$ | $18/35$ | $26/245$ |
| 10 | $2/3$ | $62/49$ | $7/9$ | $61/735$ |

The minima use the demanding rows of [the earlier histograms](eleven-five-counts.txt). Without sharing, at seven the sum of external sizes is at most $11+3$ by the opposite-root bound, and each surcharge at most $a'/72$. At eight each surcharge needs size at least four and is at most $1/12$. Four or five such sets on ten elements must all have size four by the last prefix test. Six four-sets fail that test. Five surcharges of $1/20$ suffice in the former case. At nine and ten each surcharge is at most the allowed surcharge times $\binom{a'}2/\binom{18-m}2$. For the shared column overprice every claim at the double rate, using the list test with $v=12-m$ and threshold $2p-\rho$ before splitting.

## 3. Large sources

Use the following individual tests with the original count of requests, with no realizability requirement for price-maximizing donors.
$$
                          2A-5m+\beta\le PR.                        \tag{3}
$$

| $m$ | $P$ | $\beta$ | Upper bound on $W$ | Minimum in (2) |
|---:|---:|---:|---|---:|
| 11 | 1 | 4 | $2R/3+7/12$ | $1/588$ |
| 12 | 1 | 3 | $2R/3+1/3$ | $17/245$ |
| 13 | 1 | 2 | $2R/3+1/6$ | $79/1470$ |
| 14 | 1 | 2 | $2R/3+2/15$ | $10/147$ |
| 15 | 2 | 4 | $R/2+1/2$ | $13/70$ |
| 16 | 2 | 1 | $R/2+1/6$ | $13/1470$ |
| 17 | 2 | 2 | $R/2$ | $81/245$ |
| 18 | 5 | 2 | $0$ | $44/245$ |

For unshared prices use the list test on $v=18-m$. At eighteen there are no external blocks. With sharing only eleven and twelve apply here, leaving at most one and zero external blocks respectively, both with effective price at most $2/3$. The minima use all integral pairs $A,R\ge0$ satisfying (3), $5m\le2A\le\min(m(m-1),12(m-2)+2)$ and $2A+m+R\le m^2$. The upper bound from [mark times (1)](mark-times.md) matters for this relaxation, e.g. without it the spurious case $m=16,A=93,R=54$ would have negative margin. See [exact checks](check_nineteen_prices.py).

Summing (2) gives the ordered-angle upper bound $\rho(n-5)M$ on the retained components. Cauchy applied to triple degrees gives at least $M(5(n-3)d-10)$ before omissions. This proves (1) subject to the computational inputs.

## 4. Search record

Use the [same search](check_eighteen_five.cpp), pruning proof and capacity bounds of [eighteen blocks §§4–6](eighteen-five.md). Its allocation already allows eighteen represented blocks. For each size $m$ the maximum degree $D$ ranges over every integer from five to $m-1$. At sixteen reuse the eleven earlier branches, including the stronger $\beta=3$ for $D\ge14$. At all other sizes use the [bounded-permutation runner](run_capped_five.py) with [these parameters](run_nineteen_five.py). Limiting permutations only retains extra representatives. Each equality of incidence keys still supplies a rooted isomorphism at a nonterminal layer. The earlier smaller-size results have their own dependencies.

The [new log](nineteen-five-checks.txt) covers 65 branches and 838 layers. The [coverage check](check_nineteen_logs.py) also reads the earlier [low](eighteen-five-low.txt) and [high](eighteen-five-high.txt) logs for size sixteen. The full 76 branches use 992 layers, 208,094,954 attempted children after filtering, 73,150,682 retained incidence keys summed over all layers, 29,654 permutation caps and 66 final child comparisons. No terminal survivor remained. The layer and parameter checks do not independently certify the generation or pruning logic. The [positive controls](check_eighteen_pruning.py) were rerun with 612 prefix comparisons, 1,485 continuation checks and 378 terminal checks. They use small actual completions and artificial bonuses. The histograms at sizes seven to ten were read from the earlier work without a fresh generation.

Local reproduction after the eighteen-block logs are available, from the directory of this note with a temporary directory tmp. The runner reuses atomic completed records keyed by source and parameters.

~~~sh
python3 -B run_nineteen_five.py
python3 -B check_nineteen_logs.py
python3 -B check_nineteen_prices.py
python3 -B check_eighteen_pruning.py
~~~

There is no full independent replay or formal verification. The two-source degree argument also works at twenty but three seven-block sources can fit the size budget there. Equation (1) is only being asserted here at nineteen.

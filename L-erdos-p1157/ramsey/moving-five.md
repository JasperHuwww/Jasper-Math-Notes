# Growing the cutoff and testing the joint rate

[PROOF and COMPUTER-ASSISTED, provisional, high priority independent review] Uses [half requests §§1–2](half-requests.md), [finite forest §§1–2](finite-forest.md) and [eighteen blocks §§4–6](eighteen-five.md). Here $K$ is one tight angle component, $A$ its number of member angles and $m$ its represented size. Denote by $R_*(K)$ the request count with both full exclusions and length at most $l(m)=1+\lfloor m/2\rfloor$. Use $Z_*=R_*+H_*$ where $H_*$ is the count of eligible maximal independent families of half requests §1. The witness for such a family $I$ has at least two blocks in $I$, contains a member angle and has at most $(m-|I|+1)/2$ blocks outside $I$.

## 1. Monotonicity at its own length

At every strength and uniformity, for every spanning growth $K_q$,
$$
                       Z_*(K_{q+1})\ge Z_*(K_q).                       \tag{1}
$$
In fact, retain every previous counted internal family $I$ using its old witness. The family persists or grows by one, so twice the cost cannot increase and the right side $q-|I|+1$ cannot decrease. Count every surviving short request using its old witness too. By finite forest §2 any other previously counted request $(E,z)$ is lost at a new maximal pair $\{E,D\}$, with new block $D$ and mark $T$ satisfying $T\setminus E=\{z\}$. Adjoin $D$ to its old certificate. This is tight and costs at most $l(q)-1$ outside the pair. Now
$$
                 2(l(q)-1)\le q=(q+1)-2+1 .
$$
The new pair therefore counts immediately. Different losses use different new pairs, disjoint as indices from the continuing families. This proves (1).

In particular, at each step $j$ the additional free-block contribution of [free rows §3](free-rows.md) with $w=l(j)$ is available without a complement discount, provided $j\ge4$. Each short request at a previous root for a fresh point is new and cannot be among the traced items. One may sum these increments starting with $Z_*$ of any earlier prefix of size at least three. In contrast, using an unrestricted initial count can still require the discount there.

## 2. Numerical test

For $t=4,r=5$ the sufficient inequality studied here is
$$
                      82A\le204m+153(Z_*-1).                          \tag{2}
$$
The following finite test covers $11\le m\le18$. If the maximum member degree $D$ is at most four, $82A\le164m\le204m-153$. Otherwise start at a maximum-degree block and build its entire member star before leaving the star. Write $M$ for the final size in the search. At a prefix of size $q$ we use two external counts.

* $R_0$ uses the fixed final limit $l(M)$, on the **current** prefix. The pure and mixed mark tests, including the fresh contribution, are [eighteen blocks §§4–5](eighteen-five.md) with $P=3,\beta=5$. In fact a violation of (2) implies
$$
          41(2A-5M+5)>153 Z_*+52-M\ge123 R_*(K_M).
$$
Thus the strict score condition is necessary even if $2A<5M$. We remove the separate demand condition and use strict positivity in the six tests. The score upper bound $S$ before those tests still satisfies $2A\le S+5M-5$.
* The second count $r=R_*(K_q)$ uses $l(q)$. By (1), $Z_*(K_M)\ge r$ for **every** growth of a counterexample. Prune if
$$
 41\min\left(S+5M-5,\,2+2\left\lfloor\frac{28(M-2)}5\right\rfloor\right)
                    \le 204M+153(r-1),                               \tag{3}
$$
using [depth layers (1)](depth-layers.md). This also applies at $q=M$, where $r=R_0$. The prefix condition uses the internal credits for persistence, even though no internal count is evaluated by this search.

All these tests still allow the single maximizing first move in eighteen blocks §5. In particular (3) is necessary after any reordering. The rooted key determines the whole spanning component by nonmerger and therefore both counts. Only the exact parameters in §2 are being tested. The statement proved is (2) with the combined count. A prefix test on $r$ need not be necessary for a violation of a stronger external-only assertion.

## 3. Evidence and limits

[Runner](run_moving_five.py) generates C++ from [bounded permutations](run_capped_five.py) and [the base search](check_eighteen_five.cpp), with assertions on the substitutions. For short supports keep the endpoint masks at both lengths. Even for a prefix fitting the final length one must now continue past a member angle to compute the shorter count. Independent exclusions have no length cap. The generated source digest is `f4cda1fab08682a106fe9a755db301f22363d94ac21ed2714100fedea231acf0`. The cache is indexed by this digest and all five parameters. A completed branch is validated before its atomic replacement. No-argument execution collects or computes all 76 branches.

[Consolidated records](moving-five-checks.txt) and [coverage check](check_moving_logs.py) give 992 layers, 188,262,800 filtered child attempts, 70,889,534 retained keys over the layers, 7,011,632 expanded parents, 36,312 permutation groups capped and 24 exact terminal tests. No terminal key survived. Peak layer size was 3,044,255 at $(M,D,q)=(18,11,9)$.

[Direct comparisons](check_moving_controls.py) generated 216 growths with 1,968 prefixes. Full subset enumeration gave 502 losses of short requests and 64 extensions of counted families. The injections and (1) passed. Among 1,920 comparisons to the actual C++ pair of counters, 189 had different counts at the two cutoffs. The controls bypass the scalar prunes and return directly after checking both counts. They do not independently regenerate the full search or establish every pruning rule. No formal certification.

Together with [small sizes](request-forest.md) §6 and [large sizes](free-rows.md) §4 this leaves $19$ through $43$ for (2) at this stage. The previous six-colour result through $k=19$ by [prices](nineteen-five.md) is independent of these new tests.

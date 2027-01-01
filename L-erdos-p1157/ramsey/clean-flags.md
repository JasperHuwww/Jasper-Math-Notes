# Recovering a point of excess at a frequent root

[PROOF, provisional, priority independent challenge] This removes the minimum root degree test from [short flags](short-flags.md). Section 3 uses a computer-assisted input. Use $r>t\ge2$, $\ell=r-t$ and fixed $k\ge3$ throughout. The packing and the count $N_k$ are as in [old points](old-points.md). Assume $N_k=o(n^{t+1})$. As in [nine-five §1](nine-five.md) discard $o(n^{t+1})$ angles in whole components to ensure that no retained angle belongs to a witness and all their closures are tight with fewer than $k$ blocks. The proof uses the suborder estimate with $\ell$ fresh points and $t$ old ones per insertion.

## 1. A local extension test

Say a component is large if its number of represented blocks is at least $b=\lceil(k+1)/2\rceil$. Call $E$ frequent if there are at least $k-1$ distinct partners of $E$ in retained large components. Discard large components touching an infrequent root. This costs at most $(k-2)\binom{k-1}2 M$ angles, with $M$ the number of blocks of the packing. Measure frequency **before** this last deletion.

Let $\mathcal U$ be any family of $u$ blocks, $b\le u<k$, containing a frequent $E$ and a retained angle. Then
$$
                       |V(\mathcal U)|\ge\ell u+t+1.                  \tag{1}
$$
In fact the proof needs only $u+b\ge k+1$. Suppose the span is smaller, and start with this one unit of excess. Choose an unused partner of $E$ in the frequency test, possible as long as there are fewer than $k$ blocks. Explore its entire large component from this angle, stopping upon reaching $k$ distinct blocks in total. If the component meets the current family only in $E$, its addition will reach $k$ since it has at least $b$ blocks. Otherwise a **whole** addition costs at most $\ell$ per new block, by the suborder bound for the at least two blocks already present. The final truncated prefix starts at $E$ and costs at most one extra point in all, again by the suborder bound. Each step adds a block, so we obtain a witness through the initial retained angle, a contradiction. This argument may use the large components dropped in the last deletion.

## 2. A local sufficient test for disjoint requests

Let $K$ be a remaining large component, with represented family $\mathcal B$. At $E\in\mathcal B$ request $z\in V(\mathcal B)\setminus E$ under the following tests.

* No geometric neighbour of $E$ in $\mathcal B$ contains $z$. A geometric neighbour meets $E$ in exactly $t-1$ points.
* A tight subfamily of at most $\lfloor(k+1)/2\rfloor$ blocks contains a member angle at $E$ and has $z$ in its support.
* **Every** tight subfamily in $\mathcal B$ containing $E$ and using $z$ has some internal member angle of $K$. Here and below a tight subfamily has at least two blocks, with span $\ell$ times its size plus $t+1$.

Two distinct such components cannot request the same pair. By gluing the two short subfamilies and then growing the two components as in [old points §6](old-points.md), their union has $u<k$ blocks. The intersection $B$ of their block families has $j\ge2$ blocks, since both components are large. The union spans at most
$$
           \ell u+t+1-\big(|V(B)\cup\{z\}|-\ell j-t-1\big).
$$
The term in parentheses is nonnegative by heredity, and vanishes by (1). Thus $B$ is tight and uses $z$. Both components would have an internal member angle there, contrary to nonmerger in old points §6.

If the pair is in use, its donor has at most $k-m$ blocks when $m=|\mathcal B|$. The argument in [nine-five §3](nine-five.md) works with the same $t,\ell$. In a growth exploring the source and then the donor, the first donor neighbour uses $t-1$ points of $E$ and $z$, with all $\ell$ other points fresh. Every new block encountered in the donor has all its $t$ old points already within the part of the donor seen so far. A first return to a source block other than $E$ would therefore require that block to meet $E\cup\{z\}$ in at least $t$ points, excluded by packing and the first test. Thus all donor blocks except $E$ contribute distinct new blocks and $m+|J|-1<k$. This needs tight closure at the source, also when the donor is discarded.

## 3. Application to linear triples

[COMPUTER-ASSISTED, provisional] In the table of short flags the entries through $k=11$ follow without an exceptional pattern. At $k=12$ the bound under $N_{12}=o(n^3)$ improves to
$$
                  |H|/n^2\le85/936+o(1).
$$
Use all requests passing §2 in each remaining large component with $2A\ge3m$. Use the unchanged rate (4) of short flags. The extra discarded components have $O_k(n^2)$ angles and contribute zero allocation on their used pairs. The maximum rate at twelve occurs at $m=8,A=19,C=8,R=6$, with donor rate at most $3/4$. Thus the bound is $(38+6\cdot3/4)/(9(38+8+6))$.

[Growth](check_clean_flags.cpp) uses the same spanning layers as [short flags §5](short-flags.md) through size eleven. Within each family enumerate every subset by deleting the least bit recursively, storing its span and whether it contains any member angle. At each root take the union of supports of all tight subsets containing that root with no internal member angle. Remove these points from the possible requests. [Arithmetic](check_clean_flags.py) checks every layer size and rate, and optionally compares the full histogram of possible requests to the older independent subset loop via its output file. Both routines use the same underlying isomorphism search. No request in the tested range was lost at the last test of §2. No such assertion is used at larger sizes. No claim for general simple hosts.

## 4. Persistence under one insertion

[PROOF, provisional] In any tight spanning growth, use §2 at every prefix with the **same** short size limit. Count requests locally regardless of source size. Suppose that a new block $D$ with old $t$-set $T$ is inserted on a prefix of $p$ blocks and gains $e$ member angles. Every old request $(E,z)$ that disappears satisfies
$$
     |E\cap D|=t-1,\qquad T\setminus E=\{z\},\qquad \{E,D\}\notin K .
$$
Indeed the old short witness persists. A new tight subfamily invalidating the last test has to contain $D$. If it has at least three blocks, deleting $D$ leaves an old tight subfamily, since at least $\ell$ points are private and the hereditary span lower bound holds. Thus all of $T$ is in the old part and in particular the old part uses $z$, whether or not $z\in D$. This would already have precluded the request. A two-block tight subfamily through $E,D$ using $z$ is a geometric neighbour, as in the first test. If its angle belonged to $K$, the insertion rule of [old points §6](old-points.md) would already place $z$ in the old projection at $E$, impossible. Consequently at most $p-e$ old requests disappear. The result holds equally for arbitrary tight subsets appearing along the growth, provided the old component is spanning and the insertion attaches to it.

For $s$ insertions still to come let $w(T)$ count current requests $(E,z)$ with $T\setminus E=\{z\}$ on each $t$-subset of the current support. Every loss of a current request uses one of these sets, even if the insertion occurs several steps later. The responsible $t$-sets are distinct by packing. Hence at most the sum of the $s$ largest $w(T)$ requests can be lost. One can also cap the loss at each root by $s$.

[DATA] [check_flag_survival.py](check_flag_survival.py), seed 1480, tested 900 insertions and 14,240 exposures of requests under intentional attempts to cover them. There were 846 losses, up to four at one insertion. At strength four the request at $23567$ for $4$ in $01234,01256,23567$ disappears on adding $24568$. Thus the loss term cannot simply be dropped.

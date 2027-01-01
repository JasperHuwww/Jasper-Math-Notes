# Repeated outside requests, arbitrary multiplicity and closure size

[PROOF, provisional, high priority independent review] Uses [clean flags](clean-flags.md) and [old points](old-points.md). The arguments in §§1 and 2–4 are independent. The first is useful with the longer short witnesses used in the strength-four computations. The second allows all fixed strengths, block sizes and target lengths at a shorter local cutoff.

## 1. Degree loss at a shared block

Work in a partial $S(t,r,n)$ with $\ell=r-t$, $s=\ell+1$. Use the angle graph with intersection size $t-1$ and outside-point links. For $k\ge3$ call a component clean when its closure by insertions on at least $t$ old points is tight of size less than $k$ and none of its member angles belongs to a $k$-block witness of span at most $\ell k+t+1$. A tight family of $j\ge2$ blocks has span $\ell j+t+1$.

Suppose two distinct clean components $K,L$ request the same pair $(E,z)$ by the clean tests. Thus $E$ belongs to both, $z$ is external to $E$ but in both supports, is absent from every geometric neighbour of $E$ in either family, and every tight subfamily of either family through $E$ and using $z$ has some internal member angle of its respective component. No short-witness condition is needed in this section.

When the two represented families have at least two common blocks, their union cannot be contained in a sparse family. Indeed the common blocks include $E$. If there are $j\ge2$ of them, in a sparse union they would be tight and the common support would be exactly their support by [closure forest (1)](closure-forest.md). This forces $z$ there and an internal member angle of each component, impossible by [old points §6](old-points.md). This argument concerns $j\ge2$ only. For a single common block the union can be sparse.

Assume $j\ge2$ henceforth and let $m$ be the size of $K$. No member angle of $K$ lies in the closure of $L$, since it would bring in the whole of $K$ by growth and the latter closure is sparse. In particular the common blocks are independent. Moreover, **at every common block $F$ the entire member projection of $K$ avoids the support of $L$**. Otherwise a member neighbour of $F$ uses $t-1$ points of $F$ and a further point in that support. This would bring the neighbour into the closure. The same holds with the support of the closure in place of that of $L$.

The support intersection has size at least $\ell j+t+2$. Otherwise the common blocks are tight and use $z$, as above. At $F$ the member projection uses $\ell d_F+1$ points. All are outside the intersection, so
$$
          \ell d_F+1\le\ell(m-j)-1,\qquad
          d_F\le m-j-\lceil 2/\ell\rceil .
$$
Consequently if $A$ counts member angles in $K$,
$$
            \binom m2-A\ge\binom j2+j\lceil2/\ell\rceil.             \tag{1}
$$
This strengthens mere independence. All the additional missing pairs counted here have exactly one endpoint among the common blocks.

For $t=4,r=5$, $2A\ge5m$, $m\ge7$ the test settles all overlaps of two or more blocks in the frequency gap through $k=20$. Take the smaller size $m$. If the union size $u$ fails $u+7\ge k+1$, then $m\le u\le k-7$ and $j\ge\max(2,2m-(k-7))$. At $k=20$, for $m=7,\ldots,13$ these lower bounds are $2,3,5,7,9,11,13$. Substitution in (1) contradicts $A\ge\lceil5m/2\rceil$ in every case. The conditions are stronger at smaller $k$. For larger $u<k$ the frequency argument already excludes the overlap after its usual pruning. The arithmetic alone first permits $(m,j)=(8,2)$ at $k=21$. See [arithmetic](check_nineteen_prices.py).

## 2. A shorter local test for all $k$

Take a collection of clean components with requests satisfying the three clean tests of §1 and the following additional requirement. For a requesting component of size $m$ there is a tight subfamily containing a member angle at $E$ and using $z$, on at most
$$
                            \lfloor(m+2)/2\rfloor                    \tag{2}
$$
blocks. The limit depends on the individual component. For $M$ host blocks one can delete at most
$$
                         (k-2)\binom{k-1}2 M                         \tag{3}
$$
member angles in whole requesting components so that the following holds simultaneously for each key. Let the remaining distinct claimants have sizes $m_i$ and closures $C_i$. Then for any one claimant $i$,
$$
   \boxed{\quad (|C_i|-1)+\sum_{j\ne i}(m_j-1)\le k-2 .\quad}        \tag{4}
$$
Moreover $C_i$ and the represented family of any other claimant meet just in $E$, and their supports meet exactly in $E\cup\{z\}$. In particular the same holds between two represented families. This does not require the two closures to meet just in $E$. They could have a common donor.

For example, if every claimant has size at least $b\ge2$, a single key supports at most $\lfloor(k-2)/(b-1)\rfloor$ of them. A claimant $i$ has at most $k-1-m_i-\sum_{j\ne i}(m_j-1)$ available external blocks in its **entire** closure. All donors to its requests, even requests at unrelated keys, use those same available blocks. For different shared keys take the strongest separate bound without summing their savings.

## 3. Excluding bad pairs by exact filling at the root

Fix an ordered pair of distinct claimants $K,L$ at $(E,z)$. Let $A$ be the closure of $K$ and $B$ the represented family of $L$. Both are tight and sparse. Both can grow singly starting with an angle at $E$ of their respective claimants. Each can also grow from the whole of its short family, first exploring the claimant and then completing the closure if applicable.

Call the pair bad if $A,B$ share another block or if their support intersection contains an extra point beyond $E,z$. Then their union $U$ has
$$
                              |V(U)|\le \ell |U|+t.                  \tag{5}
$$
This is immediate for just one common block. If $j\ge2$ blocks are shared, their support has size at least $\ell j+t+1$. Equality in the corresponding lower bound on the support intersection forces a tight common family containing $E$ and using $z$. By the test in $B$ this brings an angle of $L$ into $A$, hence $B\subseteq A$. The two **original** claimants now lie in the same sparse family. If their represented families have two common blocks, §1 excludes this.

If the original claimants share just $E$, their supports meet exactly in $E,z$ by sparsity of $A$, and their represented union is tight. Grow $A$ by taking the represented family of $K$ first, then restrict this order to the tight union of the two original represented families. Every later insertion still uses exactly $t$ old points by the tight restriction argument of [closure forest §1](closure-forest.md). The first block from $B$ besides $E$ must therefore use $t$ points in $E\cup\{z\}$. This contradicts packing or geometric absence in $B$. This proves (5).

Every union $U=A\cup B$ above has size below $k$. More generally for every $2\le l\le |U|$ there is an $l$-block subfamily containing $E$ and a member angle, spanning at most $\ell l+t+1$ points. Up to the size of the larger side, use its prefix at $E$. Beyond it, start with both short families. Their union has size at most
$$
 \lfloor(m_K+2)/2\rfloor+\lfloor(m_L+2)/2\rfloor-1
               \le \max(|A|,|B|)+1 .
$$
It satisfies the span bound since it shares $E,z$ in support and any block intersection of size at least two satisfies the hereditary lower bound. Continue singly on both sides, skipping present blocks. Reaching size $k$ would contradict cleanness.

Suppose there were $k-1$ distinct member angles at $E$ in first claimants of bad pairs, allowing the keys to differ. Begin with one such whole union. While below size $k$ choose such an angle with its other endpoint outside the current aggregate. Consider its bad pair union.
* If only $E$ is shared in blocks, add the entire new union if it fits. This preserves (5) since $|E|=\ell+t$. If it would overshoot, use the exact size just proved to reach $k$, spending at most one extra point.
* If another block is shared, first take a side with two or more common blocks. Grow that side starting at $E$, skipping present blocks. The full addition costs at most $\ell$ points per new block by sparsity of the side, and the same holds for any growth prefix sharing at least two blocks. For a truncated final prefix sharing only $E$ the cost is at most one more. On adding the second side, even if only $E$ is shared in blocks, the full first side has already supplied $z$, so completing the second costs at most $\ell$ per new block in total. The same final truncation allowance holds.

The size increases, preserving the initial saved point until the final step. This produces a witness through the initial clean angle. Thus at most $k-2$ such angles use any root. Drop every first claimant of a bad pair. Each has at least one such angle and costs at most $\binom{k-1}2$ angles, proving (3).

## 4. Counting many claimants

Fix one remaining key and a distinguished claimant. Use its closure for one side and the represented families of all other claimants as the other sides. Every two sides meet only in $E$ and have common support exactly $E,z$ by the deletion, using containment of the corresponding represented families in their closures. Thus the union size is one plus the sum of side sizes minus one per side.

Suppose some subcollection is inclusion-minimal with union size at least $k$. Write $a_i$ for the size of each side in it minus one, and choose a smallest $a_1$. There are at least two sides and $\sum_{i>1}a_i\le k-2$. Each short family contributes at most $\lceil a_i/2\rceil$ blocks off $E$. Since $\sum_{i>1}\lfloor a_i/2\rfloor\ge\lceil a_1/2\rceil-1$, the union of the short families has at most $k$ blocks. Their spans glue within $\ell$ times size plus $t+1$ since each shares $E,z$ with the preceding ones. Grow singly to exactly $k$. This contradiction proves (4).

The argument is local and unverified formally. It supplies simultaneous size restrictions. It does not choose a feasible allocation of credits for arbitrary growing $k$, and the discarded-angle cost is stated explicitly.

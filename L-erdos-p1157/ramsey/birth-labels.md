# Using the last birth in a set of points

[PROOF, provisional, priority independent challenge] This strengthens the uniform estimate of [old points](old-points.md) at general strength and gives a new pruning inequality for [joint counting](sixteen-five.md). Here $r>t\ge2$, $\ell=r-t$, $s=\ell+1$. Work in any partial $S(t,r,n)$. Angles are unordered pairs of blocks meeting in $t-1$ points. Link angles at a common root when the two projected neighbours share an outside point, as in old points §2.

## 1. Two hits before a point was born

Fix a tight component $K$ on $m$ blocks with $A$ member angles, so its blocks span $\ell m+t+1$ points. Explore from any member angle. The first pair is one initial step. Every subsequent block $D$ contains exactly $t$ old points $T_D$ and $\ell$ fresh points, born at this step. Mark $T_D$ on that block. For each of the initial blocks mark a $t$-set containing their intersection. Write $b(v)$ for the birth step of a point. By [nonmerger](old-points.md) §§6–7, at an old root any later member neighbour adds just its fresh points to the projection. In particular a label present in the support but absent from the projection at a step can never enter that projection at the root later.

Suppose a prefix of at least two blocks is fixed and $T_D$ is not contained in its support. Then $D$ has at most **two** member neighbours among its blocks. If any such neighbour exists then $T_D=P\cup\{z\}$ with $P$ of size $t-1$ in the prefix and $z$ outside its support. All these neighbours contain $P$, and $z$ must already be in their projected lists when $D$ is added. Thus the block $G$ at which $z$ was born must have been joined by a member angle to each of those roots. Indeed $G$ is the only later insertion able to add $z$ to any of those lists.

Put $h=|P\setminus G|$. We have $h\ge1$, since $G$ containing $P$ would also contain $T_D$, contrary to packing. If there are $q$ such neighbours, their parts off $P$ are disjoint by packing. The old points of $G$ include $t-1-h$ from $P$ and at least $h$ more from each of the $q$ disjoint parts. Hence
$$
                        (q-1)h\le1.                                  \tag{1}
$$
In the case $q=2$ we have $h=1$. The two hits therefore recover two different points in $G\setminus D$, one in each hit. In particular the joint list of sixteen-five §3 may use $\min(\Delta,2)$ instead of $\Delta$ in each of the $s'$ extra positions for $s'$ remaining insertions. This is a bound on member angles, even if other geometric neighbours exist.

## 2. At most $3\ell+1$ labels at a fixed marked face

For each $(t+1)$-set $W$ call a block an owner if it contains exactly $t$ points of $W$. Consider only sets with at least two owners in the family and at least one member angle between owners. All owner pairs are then member angles. Indeed no two can have the same face and packing forces their intersection to be exactly the shared $(t-1)$-face. At each owner all other owners project to sets containing the same omitted point, so these angles are linked. Call an owner marked if $T_E\subset W$, and active if also
$$
                          \max_{v\in T_E} b(v)=\max_{v\in W} b(v).
$$
A marked owner fails to be active only if it omits the unique latest point. Thus at most one marked owner fails this test on a given $W$.

**An owner appears by the last birth in $W$.** Otherwise take the first owner $F$, added after all points of $W$ exist. Its old set is its $t$-face of $W$. The point omitted by $F$ must occur in the member projection at $F$ because of another owner. Since it was already present when $F$ was added it must have been supplied at that very step. Such a neighbour contains the omitted point and $t-1$ points of $F$'s old set, giving an earlier owner, a contradiction.

Now fix $E$. Count the possible $x$ for which $E$ is active on $W=T_E\cup\{x\}$. Write $j$ for the last birth in $T_E$. If $j$ is the initial step then $x$ lies in the support of the initial pair outside $T_E$, giving at most $2\ell+1$ possibilities. For an initial owner $E$ the point $x$ must even be outside all of $E$, leaving at most $\ell+1$. Otherwise $E$ was added strictly after $j$. By the preceding paragraph $x$ lies outside $E$ in a member neighbour of $E$ present by $j$. Call the block added at $j$ the block $G$. By (1) at most two such neighbours precede $G$. When there are at most two neighbours in all, the number of possibilities is at most $2s\le3\ell+1$. With three, each of the two earlier neighbours meets $G$ outside $E$ at the distinct point described after (1). Thus their projections with $G$ at $E$ cover at most $3s-2=3\ell+1$ points. This proves the claimed bound for every $E$.

## 3. Accounting on the $(t+1)$-sets

Give each member angle one unit. For an angle $D,E$ in order, write $P=D\cap E$. We have $P\subset T_E$.
* If $P\subset T_D$, send the unit to $T_D\cup T_E$.
* Otherwise send $1/s$ to each of the $s$ sets $T_E\cup\{x\}$ for $x\in D\setminus E$.

In the second case $D$ is unmarked on the receiving set. The angle is not the initial pair. A point of $P$ was born at the step of $D$ because it is unmarked there, also for an initial block under the common initial step convention. Thus every $x$ used has birth no later than some point of $T_E$, making $E$ active on this set. In both cases the two blocks are owners. In the first case the two marks cannot coincide by packing, and their union meets each of the two blocks in exactly its mark.

At a receiving set write $p$ for the number of marked owners, $u$ for the number of unmarked owners, and $a$ for the number of active owners. The total assigned is at most
$$
                 \binom p2+\frac{ua}s
             \ \le\ \frac{pa}{2}+\frac{ua}{2}
             \ \le\ \frac{(t+1)a}{2}.                              \tag{2}
$$
Here $a\ge p-1$, $s\ge2$ and $p+u\le t+1$. Summing by §2 proves
$$
             2A\le(t+1)\big((3\ell+1)m-4\ell\big),                  \tag{3}
$$
using the saving of $2\ell$ on each of the initial roots. The proof applies to a single tight component without any assumption on its closure or on witness counts.

## 4. Consequences

In [old points (1)–(2)](old-points.md) one can replace $L=t(3+2ts)$ by
$$
                         L=(t+1)(3\ell+1).                           \tag{4}
$$
Indeed $C=m$ and the same omitted angles, outside-pair identity and summation apply. For the simultaneous result with $B=\binom r{t-1}$, at any fixed coverage $d_0$ and
$$
         1<\lambda<d_0\frac{B}{s}\left(\ell+\frac{1}{(t+1)(3\ell+1)}\right)
$$
there is $\delta>0$ with $N_k\ge \delta n^{t+1}\lambda^k$ for every $3\le k\le\delta n^t$ and all sufficiently large $n$. As in old points use sampling for $k$ up to a sufficiently small multiple of $n$, then averaging on a smaller point set for the remaining range. The palette test in a near-complete system is strict. For $r=t+1$ it becomes
$$
                       c< t(t+1)/4+t/16 .
$$
For example this permits 28 colours for $S(10,11,n)$ throughout the growing range. The earlier uniform estimate in old points gives only 27 there. For $S(4,5,n)$ the constant $L$ drops from 76 to 20 but this argument alone still gives five colours in the growing range. The separate finite six-colour estimates retain their own scope.

[DATA] [check_birth_labels.py](check_birth_labels.py), seed 1486, tests strengths two through seven and $\ell$ one through four. It checked 3,879 tight components and 79,429 receiving sets, with 772 occurrences of two pre-birth hits, 369 local equalities in (2) and 153 instances of $3\ell+1$ active labels at a root. These tests are diagnostic. The bound is a hand proof, with no priority or formal verification claim.

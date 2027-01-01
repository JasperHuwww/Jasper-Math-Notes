# A linear family inside a source closure

[PROOF, provisional, priority independent challenge] This strengthens the common budget in [fourteen blocks §2](fourteen-five.md) in every strength. Use $r>t\ge2$ and $\ell=r-t$. The statement concerns actual components in a partial $S(t,r,n)$.

## 1. Intersecting two attached families

Let $K$ be a source with block family $\mathcal B$ of size $m$. Its closure from a member angle is tight and has at most $k-1$ blocks. Take requests $(E,z)$ with $E\in\mathcal B$, $z\in V(\mathcal B)\setminus E$ absent from every geometric neighbour of $E$ in $\mathcal B$. Here $V$ denotes the union of the indicated blocks. No short support assumption is needed.

For a used request choose its donor $J$, the angle component using the pair at root $E$. Use $U_J$ for its set of blocks outside $\mathcal B$. All donors, even discarded ones, lie in the same source closure by [clean flags §2](clean-flags.md). In fact their only common block with the source is $E$, and their support intersection with the source is $X_J=E\cup\{z\}$. This follows by exploring the donor after the entire source. Every later insertion has exactly $t$ old points and therefore cannot meet a further source point. A second source block could not enter that exploration, since it would meet $E\cup\{z\}$ in at least $t$ points. In particular different requests of this source use different donors. The family $\mathcal B\cup U_J$ is tight.

For two such donors $J,L$ for distinct requests, the family
$$
                 \mathcal I=\mathcal B\cup(U_J\cap U_L)
$$
is tight. Indeed both larger families are tight, and their union and intersection both have at least two blocks and are inside the same tight closure. The hereditary lower bounds on their spans sum to the sum of the two larger spans. Submodularity of span forces equality in both.

If there is a first shared outside block, it must therefore use $t$ points of $X_J\cap X_L$. To see this, restrict the donor growth after $\mathcal B$ to $\mathcal I$. The shared additions use at most $t$ old points each, with equality forced by tightness. For equal roots and different requested points the intersection is just the root itself, impossible by packing. For different roots $E,F$ and requested points $z,w$ the intersection has size at most $t$. If $|E\cap F|=t-1$ then $z\notin F$ and $w\notin E$ by geometric absence. Otherwise $|E\cap F|\le t-2$ already suffices. So the first shared block uses the whole intersection, necessarily of size $t$. A second shared block could use old points only from this intersection and the fresh part of the first shared block. All are in the first block, again impossible by packing.

Consequently
$$
   |U_J\cap U_L|\le1,\qquad
   \sum_J\binom{|U_J|}2\le\binom{k-1-m}2.                            \tag{1}
$$
In the case of equality in the first bound, either the roots meet in $t-1$ points and the requested points agree, or the roots meet in $t-2$ points with $z\in F,\ w\in E$. This describes necessary conditions, not sufficiency. Compared with the old budget, the cost for donor size $j$ has risen from $A_J-j+1$ to $\binom{j-1}2$, independently of the missing angles.

## 2. Seven blocks at strength four

Let $t=4,r=5$. In the seven-block source of [eight blocks §§2–3](eight-five.md) there are three disjoint missing pairs, with one universal root. At each nonuniversal root the projection uses six of the seven possible outside points. A geometric neighbour outside the member angles would have to use two other points. Thus there is none. The unique unused point in the family is private to the opposite block in the missing pair. It passes the four-block test, and the independence screen holds since the largest independent family has size two and an opposite pair is not tight. There are exactly six requests.

Hence distinct donors to these requests can overlap outside the source **only** at opposite roots, by §1. Padding an unused request with an empty set of outside blocks, this gives
$$
                  \sum_J(j-1)\le k-1-7+3.                           \tag{2}
$$
This uses no restriction on the number of sources asking for a given pair.

[DATA] [Checker](check_donor_intersections.py) starts with $01234$ and the six sets consisting of $0,6$, a pair from $\{1,2,3,4\}$ and a separate private point. The opposite roots have a common four-set in their augmented supports. Adding it with a fresh point gives a common outside block of two distinct two-block donors. The checks include shared core and private extensions for $4\le t\le8,\ 1\le\ell\le4$, retaining the six original requests in the tests. All sixty insertions attain the one-block intersection bound. Additional private points can themselves create more requests when $\ell>1$.

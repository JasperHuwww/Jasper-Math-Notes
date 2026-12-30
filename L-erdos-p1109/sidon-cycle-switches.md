# Long simple cycles with vanishing binary labels and simultaneous prime-square targets

Local proof draft. The independent collaboration thread proposed disjoint four-vertex switches, a matroidal Hall application and the arithmetic use of a segment of free vertices. We give a finite proof of the required matching fact using dual copies and augmented chains. The general matroidal result is due to Aharoni and Berger, as restated in [Theorem 5.1 here](https://arxiv.org/pdf/2511.04863#page=18). For context on matching complexes see [Theorem 3.8 and Corollary 3.9 here](https://heguo.site/files/papers/intersectionsofmatroids.pdf#page=9). The filling argument below uses the edge deletion and neighborhood removal method. Neither external theorem is needed as an assumption.

## 1. Statement

Let $A$ be any set of $M$ integers. Label each unordered pair of **distinct** vertices by an arbitrary vector $v(x,z)\in\mathbb F_2^j$. There is a subset $S\subseteq A$ and an integer $r\le j$ with
$$
     |A\setminus S|\le 7(j-r)
$$
on which the even-cycle label space has a basis of $r$ four-cycles with pairwise disjoint vertex sets. Consequently for every even $n$ with $4r+4\le n\le |S|$ there are simple cycles of length $n$ whose total edge label is zero. In fact, arbitrary ordered choices of the other $n-4r$ vertices from the complement of the switches in $S$ can be used. The order of the switches and their endpoints is fixed in advance.

For the arithmetic version take $A\subseteq[1,N]$, $L=\log(2N)$, $y=L^a$, $a\ge 100000$, $y^{2k}\le M$, $k\ge1$. Use any ordered list of $k$ distinct primes in $(y/2,y]$ satisfying [the path bound (6)](sidon-rectangle-coverage.md), hence a proportion $1-o(1)$ of all such lists, and let $Q=\prod p^2$. If $j\le M/12$, take any even $n$ between $2M/5$ and $5M/12$. For cyclic vertices $x_i$, set $e_i=x_i+x_{i+1}$. In the above family of zero-labeled simple cycles, for every $t\bmod Q$ the proportion of ordered constructions with
$$
              \sum_{i\bmod n} e_i e_{i+1} e_{i+2}=t\bmod Q           \tag{1}
$$
is $(1+o(1))/Q$. One can also choose $n$ to be the largest even integer at most $|S|$, or to be the largest even integer at most $M-7j$. The assertion is uniform over the initial binary labels chosen **after** the prime list. For these lengths the basis construction leaves a positive fraction of $M$ free slots.

For the longest choice one may take **any** $j\le cM$ with fixed $c<1/7$. Fix an even set $S'$ by dropping one nonswitch vertex if necessary to make $|S|$ even. Every element of the surviving four-cycle span can be imposed as the total label. The cycles in the construction are Hamiltonian on the same $S'$, and for each such label and each residue there are $(1+o(1))f!/Q$ ordered constructions with $f=|S'|-4r$. This count uses the fixed placement and order of all switches.

In particular take $v(x,z)$ to record the parity of the valuations of $x+z$ at every prime up to $c M\log M$, for any fixed $0<c<1/7$ and large $M$ in the longest version. By the prime number theorem $j=(c+o(1))M$. The same product of all edge sums on a simple cycle has even valuations at **all** these primes, while (1) holds at the prescribed prime squares. On a squarefree-sum set each bit simply counts incidences. No restriction is proved here on the remaining prime factors.

## 2. A finite matching lemma

Let $E$ be a finite index set. To $e\in E$ attach a four-element support $B_e$ from a common ground set and a vector $v_e$ in a binary vector space. Duplicates are allowed. Write $r(I)$ for the dimension of the span on $I$, and $\tau(I)$ for the minimum number of ground elements meeting all $B_e$, $e\in I$. If
$$
        \tau(I)>7\big(r(E)-r(E\setminus I)-1\big)
                          \quad\text{for all }I\subseteq E,         \tag{2}
$$
there is a basis on pairwise disjoint supports.

We include the finite details. A complex is a family of finite subsets closed under taking subsets and containing the empty set. A chain of size $d$ is a binary sum of faces of cardinality $d$. Boundary deletes one element in all possible ways, with $\partial\varnothing=0$. Thus $\partial^2=0$. Say a complex fills below $u$ if each chain of size $d<u$ with zero boundary is the boundary of a chain of size $d+1$. A cone fills in every size by adjoining its apex to every term missing the apex and sending the others to zero. This operator $H$ satisfies $\partial H+H\partial=1$, including on the empty face.

**Dual choices.** For $I\subseteq E$ use the complex on second copies of the elements of $I$ in which a face $J$ is allowed if $E\setminus J$ still spans the full vector space of the labels. It fills below
$$
                 d_0=|I|-r(E)+r(E\setminus I).
$$
To verify this, use the more general description with a fixed base subspace $H$ and a set of $m$ vectors which together with $H$ span a space of dimension $r$. A face is any discard leaving the span unchanged. We prove filling below $m-r+\dim H$ by induction on $m$. The case $m=0$ is vacuous. A vector already in $H$ is a cone apex. Otherwise choose a vector $e$ outside $H$. The subcomplex never discarding $e$ places it into the base, so by induction has the same filling bound. If $e$ cannot be discarded this suffices. If it can, the link (remaining choices after discarding $e$) has the bound lower by one by induction. Split a cycle into the part without $e$ and the part $e*B$ containing $e$, where $*$ denotes adjoining the indicated vertices. For a nonempty second part, $\partial B=0$ by looking at terms still containing $e$. Fill $B=\partial D$ in the link and add $\partial(e*D)$ to eliminate all terms with $e$. Then fill in the first subcomplex. This also handles size zero by using just the first subcomplex. Take $H$ to be the span on $E\setminus I$ for the claim.

**Disjoint first copies.** Keep those dual choices on all second copies of $I$. On the first copies of a subset $J\subseteq I$, impose any conflict graph whose edges are pairs of intersecting supports. A face comprises an allowed second-copy face and any independent first-copy set. There are no cross conflicts. This complex fills below
$$
                    d_0+\lceil\tau(J)/7\rceil .                    \tag{3}
$$
Induct on the number of first vertices plus conflict edges. For $J$ empty use the preceding paragraph. An isolated first vertex gives a cone. Otherwise choose a conflict $uv$. Erase this edge and fill a cycle of size $d$ in the larger complex by induction. In the filling the terms containing both $u,v$ have form $uv*B$, where $B$ has size $d-1$. If there are none we are done. Otherwise $\partial B=0$ since the cycle has no term containing both vertices. The first copies in $B$ lie outside both closed neighborhoods. The support union $B_u\cup B_v$ has size at most seven and hits all the removed supports, so the cover number on the remaining first copies is at least $\tau(J)-7$. The second copies are unchanged. Thus (3) by induction on that smaller graph fills $B=\partial D$. Add $\partial(uv*D)$ to the filling in the enlarged complex. This eliminates every forbidden face and preserves its boundary, proving (3).

**Taking one of each color.** For each $e\in E$ color its two copies by $e$. In the full graph use all conflicts on first copies. The complex restricted to any nonempty color list $I$ fills below $|I|$ by (2) and (3) with $J=I$. Recursively make a chain $C_I$ of size $|I|$ supported on those colors. Start with $C_\varnothing=\varnothing$ (the basis chain with coefficient one) and require
$$
                        \partial C_I=\sum_{i\in I} C_{I\setminus\{i\}} .
$$
The right side is a cycle by double cancellation, so it can be filled. Map each face to its color set if colors are distinct and to zero otherwise. This commutes with boundary, since in the one-repeated-pair case the only two potentially surviving terms cancel. The image of $C_I$ is the basis face $I$ by induction, as it has the same nonzero boundary for $I\ne\varnothing$ and no other size-$|I|$ face is available on these colors. Thus there is a face using every color exactly once. Its first copies are disjoint and span by the condition on the second copies. Extract a basis, proving (2)'s consequence.

## 3. Applying the lemma to switches

On the current complete graph use all ordered quadruples of different vertices as switches. The two paths $a,b,c,d$ and $a,c,b,d$ have the same endpoints. Their label difference is
$$
       v(a,b)+v(c,d)+v(a,c)+v(b,d).                               \tag{4}
$$
These are exactly the four-cycle sums, allowing permutations. Every simple even cycle has its sum in their span, by splitting off four-cycles along chords. If (2) fails, there is some $I$ with $t=r(E)-r(E\setminus I)\ge1$ and a hitting set of size at most $7(t-1)$. Delete the hitting vertices. Every remaining switch belongs to $E\setminus I$, so the rank drops by at least $t$. Repeat until (2) holds. The total deletion is at most seven times the total rank drop. This gives $S$ and $r$ as in §1, including $r=0$.

Concatenate the $r$ switch paths in fixed order, followed by any ordered choice of distinct free vertices in $S$ outside the switches, and close the cycle. All edges between segments are unchanged by switching. Its sum lies in the span by evenness, and exactly one of the $2^r$ choices of orientations makes the sum zero. This proves the combinatorial assertion.

## 4. The CRT constraint on the same cycle

For the indicated lengths and $j\le M/12$, put $f=n-4r$. We have $f\ge M/15-O(1)$ and $n\le |S|$. Choose $f$ independent uniform entries from the original $A$ for the free segment, and independently choose each switch orientation with probability $1/2$. Impose distinctness on the free segment and membership in $S$ outside the gadgets. This has probability at least $f!/M^f=\exp(-O(M))$, since $|S|-4r\ge f$. Condition (13) of [the closed-walk argument](sidon-rectangle-coverage.md) then costs exactly $2^{-r}$. Hence the complete restriction has density at least $\exp(-O(M))$.

For a fixed orientation activate the triples in positions $0,1,2$ of each consecutive six-place block of the free segment, starting at its beginning, freezing the other positions, including any last incomplete block. No four-vertex window meets two active triples, including windows crossing the closure. Each triple contributes twice its cubic monomial as in [§8](sidon-rectangle-coverage.md). All other terms miss an active column. The binary condition is an average of edge characters and all other restrictions are unary or pair masks. Thus (11) there with $D=\lfloor f/6\rfloor$ bounds each nontrivial Fourier coefficient, still valid after averaging over frozen vertices and orientations. Formula (12) gives relative error $o(1)$ since $D\gg M$ and $\log y\to\infty$. The conditional law is uniform over the ordered constructions. This proves (1).

For the Hamiltonian extension take $S'$ as in §1. The free segment has length
$$
                f\ge M-7j+3r-1\gg_c M.
$$
Require the free vertices to be exactly the $f$ members of $S'$ outside the switches, each once. Its density before the orientation test is exactly $f!/M^f$. Each prescribed label in the span has a unique orientation and the indicator of the prescribed label has the same absolute character expansion as before. Apply the same proof with this density. There are exactly $f!$ ordered constructions per label, giving the asserted count.

## 5. An obstruction for unrestricted labels

The order $M$ for the number of arbitrary binary tests is necessary if one requires length at least $2M/5$. Partition the vertices into six almost equal colors. Use six bits for each vertex $x$, indexed by possible neighbor colors. On edge $xz$ turn on the bit of $x$ for the color of $z$ and the bit of $z$ for the color of $x$. A zero-labeled simple cycle must have the two neighbors at each vertex of the same color. Its color sequence is two-periodic, so its length is at most $2\lceil M/6\rceil$. These abstract labels need not be valuation parities of sums, and this example gives no obstruction to testing more actual primes.

## 6. Prescribing individual large primes on a genuine squarefree-sum set

There are absolute constants $c_1,C>0$ with the following property. Let $A\subseteq[1,N]$ have all sums squarefree, $M\ge CL$, and put $H=\lfloor c_1 M/L\rfloor$. Prescribe any $j\le H$ symmetric binary edge tests. There are an even set $S'\subseteq A$ with
$$
                 |S'|\ge M-7j-1
$$
and **one fixed list of $H$ distinct primes** larger than $2 M$ such that every parity pattern on these primes is realized by a Hamiltonian cycle on $S'$ passing all $j$ tests with value zero. The parity at $p$ is the number of edges whose sum is divisible by $p$, modulo two. In particular with $j=0$ one may use all vertices if $M$ is even.

Under the additional size hypothesis for §4, the same statement holds **simultaneously with every target in (1)** for every good prime list. The set $S'$ and the $H$ large primes may be fixed before seeing that list if the original tests are fixed. In particular one may take the $j$ tests to be all valuation parities up to $c_3 (M/L)\log(2+M/L)$. Indeed the prime number theorem bounds the number by $H$ if $c_3$ is small enough and $C$ sufficiently large. One may also decrease $c_3$ to put this threshold below $2 M$ since $\log(2+M/L)\le 2L$. The selected large primes need not lie below a polylogarithmic cutoff.

**Proof.** Throughout any remaining population of size $\ge 0.99 M$ the span of switches in the large prime coordinates has dimension at least $4H$, for suitable constants. This follows directly from [the odd-prime surplus and distinct switch bound, §§1–2](sidon-odd-surplus.md) by taking $c_1$ small and $C$ large, since $2.04\cdot 0.99>2$. This avoids an earlier unnecessary loss from passing to a single dyadic interval.

First use §§2–3 on the $j$ tests, obtaining $r$ switches on $S$. Drop at most one vertex away from the switches to make $S'$ even. Keep their $r$ large-prime vectors, whether independent or not. Greedily choose $H$ **additional** switches with disjoint supports, always excluding the already used vertices, requiring each new large-prime vector to be outside the span of all the preceding ones. This is possible by the preceding paragraph since fewer than $2H$ vectors have been selected at each step and at least $0.99M$ vertices remain. Indeed at most $7(j-r)+1+4(r+H)\le 11H+1$ vertices have become unavailable, and $H\le c_1 M/L$.

For every new switch add a combination of the initial switches that kills its original $j$ test coordinates. The initial switch labels span all tests on even cycles of $S$. The $H$ corrected vectors remain independent on the large primes, by independence modulo the span of the initial ones. Select $H$ actual prime coordinates giving an invertible minor. In the cycle construction concatenate **all** $r+H$ switches, followed by any ordering of the unused vertices of $S'$. For every such ordering solve for the initial $r$ bits to zero the tests. The corrected vectors now give every prescribed large-prime pattern exactly once. These corrections are binary changes of orientation. Their validity follows because each actual path toggle changes only the four labels in (4), independently of the other toggles.

The free length $f=|S'|-4(r+H)$ is $\gg M$. For any fixed pair of target patterns the density is $f! M^{-f}2^{-(r+H)}$ by uniqueness. The §4 argument applies with this density and the joint character expansion. Thus there are $(1+o(1))f!/Q$ ordered constructions for each chosen large-prime pattern and CRT target. In particular even with a fixed target in (1), the genuine products have at least $2^H$ distinct rational square classes. This conclusion requires the squarefree-sum hypothesis for the large-prime rank input.

# A directed obstruction to failure at eight cells

[PROOF, provisional hand proof] This uses only the charge injections and the ordinary [graph triangle removal lemma](https://arxiv.org/abs/1006.1300) as in [prism localization](prism-localization.md). It transfers a seven-cell conclusion on sublists to an eight-cell conclusion at a weaker rate on the negative angles than [prism containers](prism-containers.md). The spectral consequence in §5 uses one sign and no separate density rate in the fourth-moment case.

## 1. Statement

Use an arbitrary partial Latin table $E$ on $X,Y,Z$ of order $n$ and any list of distinct triangles
$$
          (a,j,t),\quad (i,b,t),\quad (i,j,c)
$$
at tips $\omega=(a,b,c)$ with all three pairs $ab,ac,bc$ missing. At each tip the internal triples $(i,j,t)$ are injective in each coordinate. Use $m=m(\omega)$ for the number kept there and set
$$
     W=\sum m^2,\qquad l=W^{1/4},\qquad \sum m=o(W).              \tag{1}
$$
In particular $l\to\infty$ for nonempty lists. We usually have $M=W/n^3\to\infty$, which suffices for (1) since the internal triples identify the incidences. Use $B_U$ for the **unnormalized ordered** count of negative angles at pivots in $U$, meaning pairs of distinct incident cells with both opposite pairs missing. Write $B=B_X+B_Y+B_Z$.

An ordered pair of distinct incidences at a tip is a record. In plane $XY$ the single ordered test is occupancy of $ij'$, with primes on the second incidence. Its reversal tests $i'j$. Define $A_k$ for $k=7,8$ as the number of unordered sets of $k$ cells on exactly $k+3$ vertices containing the six cells of a record and with every cell in a loose triangle inside the set.

**Directed conclusion.** Suppose $A_8=o(W)$ and $B_X+B_Y=O(l^3)$. Partition the incidences into two classes $0,1$. There is such a partition for which, apart from $o(W)$ exceptions, every positive ordered $XY$ test goes from class $0$ to class $1$. Thus two opposite tests on the same pair are negligible. This does not require an intercalate bound.

**Three planes.** If $A_8=o(W)$ and $B=O(W^{3/4})$, one can assign a single type $X,Y,Z$ to each incidence. Apart from $o(W)$ exceptions a hit $ij'$ goes from type $Y$ to type $X$, and the permuted rules hold simultaneously. Thus at least $W/3-o(W)$ ordered records are blocked, with all six crosses missing. There is a sublist of squared sum at least $W/9$ with $A_7=o(W)$. For a single controlled plane one obtains a sublist of squared sum at least $W/4$ and $o(W)$ ordered hits in that plane. In particular any lower bound $\Omega(W)$ on the corresponding hits, uniform over those sublists, gives $A_8=\Omega(W)$ as well as $A_7=\Omega(W)$. It is enough to have that lower bound on subsequences. The new cells may be anywhere in the host.

## 2. Four negative angles at a failed oriented hit

Fix the ordered $XY$ hit $e=(i,j',z)$. The symbol $z$ is fresh by the already occupied pairs $it,j't',ic$. Write $u=t'$ and denote the four old cells away from the outer symbol $c$ by
$$
 R=(a,j,t),\qquad Q=(a,j',u),\qquad P=(i,b,t),\qquad S=(i',b,u).
$$
If either of the other planes is active its cell and $e$ give two fresh vertices in different parts. If $az$ or $bz$ is occupied, the resulting eighth cell also gives the exact span. For $az$ the new label differs from $b$ by the hole $ab$ and from $j,j'$ by the existing cells at $a$. The other test is symmetric. Each ordinary cross is covered by the two old cells through the opposite pivot. The cell at $az$ forms a loose triangle with $Q,e$, and the cell at $bz$ with $P,e$. These constructions give boundedly many descriptions for any final set by assigning the roles of the first six cells. Hence only $o(W)$ ordered hits have any such success.

All remaining hits have the following four consecutive negative angles, with pivots shown:
$$
                R\ \xleftrightarrow{a}\ Q\
                \xleftrightarrow{j'}\ e\
                \xleftrightarrow{i}\ P\
                \xleftrightarrow{b}\ S .                        \tag{2}
$$
The outside two angles are negative by inactivity of $YZ,XZ$. The middle two also use the failures at $az,bz$. The roles of these four angles matter. **Each consecutive triple of cells** in (2) determines the record.

* $R,Q,e$ give $i,j,t,u,a,j'$. Recover $b$ at $i,t$, then $i'$ at $b,u$, and $c$ at $i,j$.
* $Q,e,P$ give $b,u,a,t,i,j'$. Recover $i'$ at $b,u$, then $j$ at $a,t$ and $c$ at $i,j$.
* $e,P,S$ give $j',u,i,b,t,i'$. Recover $a$ at $j',u$, then $j$ at $a,t$ and $c$ at $i,j$.

Thus one can charge to the old cells as well as to the fresh cell. The tests do not require $i'j$ to be missing.

## 3. Two constrained coordinates per incidence

Fix $\epsilon>0$. For a single plane take $B'=B_X+B_Y$, and for all planes take $B'=B$. In the first case use only loads at vertices in $X,Y$, in the second use all three parts. Let $K$ consist of cells with at least $\epsilon l$ negative partners at one of the tested vertices. Then
$$
                 |K|\le B'/(\epsilon l)=O_\epsilon(l^2).
$$
Call a vertex in **any** of the three parts heavy if it belongs to at least $\epsilon l$ cells of $K$. Write $I,J,T$ for the heavy sets in $X,Y,Z$. Each has size at most $B'/(\epsilon^2 l^2)=O_\epsilon(l)$.

Up to $6\epsilon l B'$ failures in the indicated orientation, every failed hit in (2) satisfies
$$
              P,Q\in K,\qquad i\in I,\ t,u\in T,\ j'\in J.        \tag{3}
$$
In each of the following six cases fix an ordered negative angle, then use fewer than $\epsilon l$ choices for a third cell.

| Exception | Fixed angle | Third cell |
| --- | --- | --- |
| $P\notin K$ | $e,P$ | $S$ at $b$ negative with $P$ |
| $Q\notin K$ | $Q,e$ | $R$ at $a$ negative with $Q$ |
| $P\in K,\ i\notin I$ | $e,Q$ | $P\in K$ at $i$ |
| $Q\in K,\ j'\notin J$ | $e,P$ | $Q\in K$ at $j'$ |
| $P\in K,\ t\notin T$ | $R,Q$ | $P\in K$ at $t$ |
| $Q\in K,\ u\notin T$ | $P,S$ | $Q\in K$ at $u$ |

The first four recoveries are in §2. For the fifth, $R,Q,P$ give $i,j,t,b,u,j'$, hence $c$ at $i,j$, $i'$ at $b,u$ and $z$ at $i,j'$. For the sixth, $P,S,Q$ give $a,t$ and thus $j$, after which $c,z$ are fixed. In particular the last two rows count **membership** at the third vertex of a cell, without requiring a negative angle at that vertex.

## 4. All three internal vertices cannot be concentrated

Let $m_*(\omega)$ count incidences having all three internal coordinates in $I,J,T$ at once. We prove
$$
                           \sum m_*^2=o_\epsilon(W).              \tag{4}
$$
This holds for any three sets of size $O_\epsilon(l)$ under $A_8=o(W)$. For each outer row $a$, set $t_j$ to the symbol at $a,j$ if present, and take $J_a=\{j\in J:t_j\in T\}$. By Latin uniqueness,
$$
                     \sum_a |J_a|\le |J||T|=O_\epsilon(l^2).
$$
At fixed $a$, a pair $(i,j)$ specifies at most one incidence, since $t=t_j$, then $i,t$ give $b$ and $i,j$ give $c$. Hence $\sum m_*\le |I|\sum_a |J_a|=O_\epsilon(l^3)$ and $\max m_*=O_\epsilon(l)$. If (4) fails, pass to a subsequence and retain tips with $m_*\ge\gamma l$ for some sufficiently small fixed $\gamma>0$. They contain $\Omega_\epsilon(l^3)$ eligible incidences in total. Only $O_{\epsilon,\gamma}(l)$ outer rows can occur since $|J_a|\ge\gamma l$ on them. Each such row has $O_{\epsilon,\gamma}(l)$ retained tips and $O_\epsilon(l^2)$ incidences. Thus $\Omega_\epsilon(l)$ rows have $\Omega_\epsilon(l^2)$ incidences each.

Use the graph of [prism containers §7.1](prism-containers.md) at such a row $a$. Its parts are $I,J_a$ and the retained tips at $a$. Join $i$ to $j$ if $ij$ and $it_j$ are both occupied. Join each tip to its matched rows and labels. The incidences give edge-disjoint triangles by the pair uniqueness and the matching property at a tip. Ordinary triangle removal on these graphs of order $O_{\epsilon,\gamma}(l)$ gives $\Omega_\epsilon(l^4)$ graph triangles in total. Only $O_\epsilon(l^3)$ are diagonal. An off-diagonal triangle uses both $ij'$ and $iu$ occupied at its tip, hence gives an exact eight-set with bounded description multiplicity. This contradicts $A_8=o(W)$, proving (4).

Records meeting an all-heavy incidence cost at most $2\sum m m_*=o_\epsilon(W)$ by Cauchy. By (3), the first incidence of a remaining hit has exactly one light coordinate, in $Y$. The second has exactly one, in $X$. Give each incidence with a unique light coordinate the type of that coordinate, and assign the others arbitrarily. For all three planes use the same $K,I,J,T$. The violation count is at most $18\epsilon l B'+o_\epsilon(W)$, including the initially successful hits. Minimize over type assignments, let $n$ grow and then let $\epsilon$ decrease. Since $B'=O(l^3)$ and $W=l^4$ the minimum is $o(W)$. For just the $XY$ plane merge any unused third type with one of the others, using $Y$ as class $0$ and $X$ as class $1$.

For $k=3$ types, pairs in the same class number at least $W/k-\sum m$ by Cauchy at each tip. Each is blocked except for $o(W)$ violations. To produce a **single sublist**, keep a largest class separately at each tip. Its squared sum is at least $W/k^2$. Every seven-set containing a kept prism must use an active cross, because in each plane the only unused old pairs are the two crosses and one outer hole. Each record supplies only boundedly many seven-sets. Thus $A_7=o(W)$ on this sublist. For a single tested plane use $k=2$ and count its ordered hits only.

**Correction to the paused calculation.** The within-class pair bound $W/k$ is for a sum over all classes. It does not give a single class of that squared weight. Keeping a largest class guarantees $W/k^2$, which is attained for equal class sizes at the level of this counting step. The three types above replace three independent binary choices.

## 5. Spectral consequences and the transfer at one plane

Write $P=n^{-3}\sum m$, $M=W/n^3\to\infty$ and $R=M/n$. Here $P$ denotes the normalized first moment, independently of the cell names in §2. Suppose $B_X+B_Y=O(W^{3/4})$ and the $XY$ plane satisfies [prism spectral (7)](prism-spectral.md) with **any** fixed $\rho_{XY}>0$. Then both $A_7,A_8=\Omega(W)$.

Indeed on a contrary subsequence for eight take the one-plane sublist of §4. Its moments satisfy $M'\ge M/4$, $P'\le P$ and $M'/P'\ge M/(4P)$. The one-sided approximation transfers to its scale by taking the approximation at $c/4$ on the original list. Thus the same-type square count in prism spectral §§2–3, 6 gives $\Omega(W)$ occupied ordered tests on this plane, contradicting §4. Its two-active-plane failure hypothesis holds on the sublist since its square mass is comparable to $W$. Every eight-set constructed by the argument comes with an intermediate seven-set. Alternatively the same spectral condition already gives seven.

In particular it suffices to have just
$$
             D_4(f)=O(R^3),\qquad N=O(W^{3/4}),                  \tag{5}
$$
where $f=2F-1$ is the original full $XY$ shadow sign and $N$ counts four-cell sets on at most seven vertices. Indeed $\|f/n\|_{\rm op}\le D_4(f)^{1/4}=O(R^{3/4})$. Both $|\nu|$ and $|D|$ in [shadow transfer (3)](shadow-transfer.md) are bounded by this norm, the latter by fixing the symbol and testing a product. Consequently $B_X+B_Y=O(n^2+N+n^3 R^{3/4})=O(W^{3/4})$. One needs the both-positive bound only at $X,Y$. The spectral hypothesis follows from [prism spectral §1](prism-spectral.md). There is **no additional density-deficit rate** in (5).

For the more general spectral condition of [prism spectral §6](prism-spectral.md) with $P$ small or with large singular values carried on a small part of the spectrum, one can separately test the negative-angle hypothesis. For instance [shadow transfer (1)](shadow-transfer.md) suffices if $N=O(W^{3/4})$ and $(-\nu)_++\Phi(f)=O(R^{3/4})$.

In the half setting with $K_+^Y=o(1)$ and $D_4(g)=O(n^{-3/4})$, use the full $XZ$ sign and a prism kept in any fixed positive-density edge subfamily at the original three holes. Then $M\gg n^{3/4}$ by [centre split (12)](../centre-split.md), so $N=O(n^{45/16})$ suffices for both sizes. For the full list and $N=O(n^2)$ either vanishing bit at output $Y$ suffices under the same fourth moment rate by [local descent (1)](../local-descent.md). All conclusions about such half-regime hosts are conditional on the supplied inputs.

## 6. Finite tests

[DATA] [Checker](check_prism_failure.py) verifies the four negative angles, all five recovery keys, the six exception bounds, the sizes of the heavy sets and the fixed-row incidence boxes. On 210 boards there were 28,388 ordered records, 448 negative steps, 560 injection keys and 59,362 off-diagonal implications over 2,520 choices of threshold and pivot parts. Six permutations of a sparse thirteen-cell example supply hits surviving the heavy tests with two distinct types. All six exception branches occurred. The numerical test checks both the total within-class count and the smaller guaranteed squared mass of a single retained list. The removal and limiting steps remain hand arguments.


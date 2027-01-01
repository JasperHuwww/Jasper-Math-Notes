# Prescribing the conflicts of coarse incidences

[PROOF, provisional hand proof] This extends [the inversion codes](crossing-coded.md). It gives an exact worst-case finite optimization for simultaneous (H) descent with a fixed fibre size, together with a sharpness example for the density floor in [crossing overlap §2](crossing-overlap.md). There is no counterexample to BES here.

## 1. The incidence problem

Use a fixed nonempty set $I$ of prescribed axes. A full base table $B$ has entries $e$. Mark each incidence at an axis in $I$ by a type in a fixed finite set. Put an arbitrary symmetric irreflexive conflict graph on each type set. At each base vertex on these axes choose an independent set of its graph. Write $a(B)$ for the maximum fraction of entries accepted at all their tested incidences.

We use the full base $abc=1$ over a group of order $b_0$ and minimum nontrivial representation dimension tending to infinity. The groups of [crossing coded §2](crossing-coded.md) suffice. The following realization works for any assignments of the types on these bases.

* There is a full Latin square $M$ with an inner group over each base vertex. The largest density attainable under (H) at the axes in $I$ is $a(B)+o(1)$. Precisely, every such sequence of subtables has density at most this, and a sequence attains $a(B)$.
* Give each base entry a partial Latin table on a fixed set of $m$ tags on each axis. Assume at each tested **base vertex**, among the incidences using any fixed tag there, no two types conflict. Refine $M$ by these tag tables, using the same table over every entry above that base entry. The refinement has (H) at all axes. In particular one may use nonempty subsets of $[m]$ as types, with disjointness as conflict, whenever the tag projections are contained in the indicated subsets.

## 2. A neutral permutation

Let $G$ also be as in [crossing coded §2](crossing-coded.md), of order $g$ tending to infinity. Use its table $xyz=1$. At a pivot $z$ let $H_z$ send $x$ to $y$. For two labels $u,v$ let $R_{u,v}$ act on rectangles by the cell move
$$
                  (x,y)\mapsto (H_v^{-1}y,H_u x).
$$
It is a unitary permutation on ordered rectangles, with inverse $R_{v,u}$. There is a permutation $\pi$ of $G$ such that for any two maps $\phi,\psi$ from the list
$$
                   +:z\mapsto z,\qquad -:z\mapsto z^{-1},
                          \qquad 0:z\mapsto\pi(z)
$$
other than the two orders of the pair $+,-$, we have
$$
  \left\|\mathbb E_z R_{\phi(z),\psi(z)}
                      -\mathbb E_{u,v}R_{u,v}\right\|_{\rm op}=o(1).
                                                                    \tag{1}
$$
For equal maps this is the group walk estimate. Indeed $R_{u,v}$ is a fixed swapping move followed or preceded by two independent diagonal translations when $u,v$ are independent. In $xy=s$ coordinates the input translations are left on rows and right on columns. Thus the independent average is the common move on the invariant space and zero on its orthogonal complement. The common average on that complement has norm at most the reciprocal of the minimum dimension, by [the group calculation](structure-randomness.md). Replacing $s$ by $z^{-1}$ leaves both averages unchanged.

For one neutral and one signed map use a uniform $\pi$ and the [permutation moment bound (1)](permuted-internal-tables.md) on the Hermitian dilations of the rectangle permutations, with dimension $2g^4$ and moment index $\lceil 2\log(4g^4)\rceil$. With probability tending to one the deviation is $O(\sqrt{\log g/g})$ for each sign, since precomposing a uniform permutation by inversion does not change its law. Reverse by taking adjoints. This proves existence simultaneously. The same choices apply after cyclic permutation of the three parts.

For fixed products of these factors, with possibly different map pairs in each factor and also an ordinary base group factor, the same operator conclusion holds by telescoping the tensor product of contractions. The independent average on the whole group sends a box product of vanishing box power to a vector of vanishing $L^2$ norm by the invariant projection argument of [crossing coded §2](crossing-coded.md). In particular for two such maps on the product, and real unit-bounded $f,h$ with $b(h)=o(1)$,
$$
          \mathbb E_z b\big(f\cdot h(H_{\psi(z)}^{-1}y,
                                             H_{\phi(z)}x)\big)=o(1).
                                                                    \tag{2}
$$
This follows by pairing the two box products against the average in (1). Here the functions in $b$ are evaluated on the whole grid and $z$ includes the base label.

## 3. Realization

Allocate a separate coordinate of a product group $G^l$ to every unordered conflict of every selected axis. Add an ordinary coordinate if needed to ensure $l\ge1$. At the axis that owns a coordinate, use $+$ on one endpoint of the conflict, $-$ on the other and $0$ on all remaining types. In that coordinate use the identity at the two other axes. Denote the resulting coordinatewise permutations by $\phi_{e,X},\phi_{e,Y},\phi_{e,Z}$ at an entry $e$. Set
$$
       \phi_{e,X}(x)\,\phi_{e,Y}(y)\,\phi_{e,Z}(z)=1               \tag{3}
$$
on the inner variables, above $abc=1$. This gives the full coarse Latin square by two successive unique completions. All type lists and $l$ are fixed while $b_0,g$ tend to infinity.

For the upper bound consider a subtable with (H) at the selected axes. At a fixed actual pivot split the arms by the type data of the whole base entry. For two classes conflicting at the pivot, the coordinate for that conflict has labels $z,z^{-1}$ and ordinary endpoint coordinates. Exactly as in [crossing coded §4](crossing-coded.md), the mixed one-step test on that coordinate bounds the average product of the squares of the two class fractions by $o(1)$. Delete the smaller class for this pair at each pivot. Its average fraction is $o(1)$ by the fourth power bound. Remove the union of the exceptions for the fixed list of conflicts and class pairs. Each actual selected vertex now uses an independent set of types. Independently rounding these choices on each base vertex according to the frequencies over the inner group incurs $o(1)$ error by the three-function convolution bound of [crossing coded §4](crossing-coded.md). Indeed the three tests of membership are unary after the permutations in (3). Thus $a(B)$ gives the claimed upper bound.

For the refinement assertion take a selected pivot, say the third axis, fixing its tag. Split the product of a test with its move into a bounded number of terms by the input and output endpoint tags and the two full base-entry types of the arms. Here a full type records the three incidence types, with dummy values on untested axes. At each actual pivot a term is supported on a product of row and column subsets. Within the term relabel the row and its corresponding output column by the permutations from the first type and the input column and its corresponding output row by those from the second. These are fixed permutations on the inner groups. They turn the two movements into those of (2) on the full product with the base, with row label recoded by the first type and column label by the second. At the pivot these types are compatible whenever the term can occur, by the common tag. No factor uses opposite signs. The two test matrices after relabelling are fixed independently of the pivot, with vanishing box powers for the slices of a box-small test. Drop the rectangular restriction using box monotonicity and apply (2) before summing the bounded list by the box norm triangle inequality. If the pivot is untested, the recodings at it are always identities and the same argument applies. The one-step criterion proves (H) for the refinement.

Finally keep all coarse entries above the cells accepted by an optimal base choice. Use the same argument with one tag, putting a singleton tag triple above each accepted cell and no triples above the others. This attains $a(B)$ and proves both assertions in §1.

## 4. Exact finite optimization at fixed fibre size

Fix $m\ge1$ and an integer $1\le L\le m^2$. Every coarse entry is required to have at least $L$ fine triples. Write
$$
  \mathcal R=\{r\in[m]^3:r_i r_j\ge L\text{ for every }i\ne j\}.
$$
For an intersecting family $\mathcal F$ of nonempty subsets of $[m]$ put
$p_{\mathcal F}(k)=|\mathcal F\cap\binom{[m]}k|/\binom mk$. Let
$$
 V_I(m,L)=
  \min_{\nu\ {\rm probability\ on}\ \mathcal R}
    \ \max_{(\mathcal F_i)_{i\in I}\ {\rm intersecting}}
       \sum_{r\in\mathcal R}\nu(r)
                   \prod_{i\in I}p_{\mathcal F_i}(r_i).             \tag{4}
$$
This is the sharp worst-case fraction of the coarse table that can be retained subject to (H) on all prescribed axes. In absolute counts the guarantee is $V_I(m,L)|M|$ on any coarse partial Latin table with the fine (H) hypothesis at these axes. Full coarse examples, even with (H) on all three fine axes and **exactly** $L$ fine triples everywhere, have no better guarantee up to $o(n^2)$.

For the lower bound let $r$ be the sizes of the three support sets of an entry. Pair injectivity puts $r$ in $\mathcal R$. Use the actual empirical distribution for $\nu$, with the empty case immediate. Fix maximizing families. Independently at each vertex randomly permute its family and accept entries lying in all the required families. The expected number is at least the guarantee, so some outcome achieves it. Within the retained subtable two incident masks at a tested pivot intersect. Each positive fine degree is at least $1/m$ so the overlap is at least $1/m^3$. Apply [pair overlap §1](crossing-overlap.md). There is no randomness condition on the chosen outcome.

For the upper bound use §1 with subsets as types and disjointness as conflict, sampling $r$ independently at each base entry from a minimizing distribution. Given $r$ choose three independent uniform masks of the three sizes. For any deterministic choice of families at the base vertices, the mean acceptance probability of every entry is at most (4). The events are independent for this choice. There are at most $2^{3b_0 2^m}$ choices. As in [crossing coded §3](crossing-coded.md), an exponential tail bound gives a realization with $a(B)\le V_I(m,L)+o(1)$. Inside the three masks one can place $L$ fine triples. After sorting sizes $u\le v\le w$, use the first $u$ rows and $v$ columns of addition modulo $w$, relabel in the masks and keep any $L$ entries. Exact equality of the resulting supports with the masks is unnecessary for the upper bound. Section 3 now gives the assertion.

## 5. Only threshold choices are needed

For $1\le a\le\lceil m/2\rceil$ define
$$
   P_a(k)=\begin{cases}
           0 & k<a,\\
           k/m & a\le k\le m-a,\\
           1 & k>m-a .
          \end{cases}                                             \tag{5}
$$
Each is realized by accepting all sets in the upper range and those containing the point 1 in the middle range. These families intersect. In (4) it suffices to maximize over these lists, independently for each tested orientation. Thus all coefficients of the linear program are explicit rationals with at most $\lceil m/2\rceil^{|I|}$ family constraints.

Indeed enlarge an intersecting family to an inclusion-maximal one. It is upward closed and contains exactly one set from each complementary pair, by maximality. Thus $p(m-k)=1-p(k)$ with $p(0)=0$. At $1\le k\le m/2$ one has $p(k)\le k/m$. On a uniform cyclic ordering there are at most $k$ accepted intervals of length $k$. Fix one accepted interval if nonempty. The only other possible starting shifts are $\pm1,\ldots,\pm(k-1)$, with the two shifts $i,i-k$ incompatible for $1\le i<k$. Average over orderings. Also $p(k+1)/(k+1)\ge p(k)/k$ when $k+1\le m/2$. On each ordering with $t>0$ accepted starts at length $k$, the starts of the upper intervals include these and their unit translates, at least $t+1\ge t(k+1)/k$ in total. Average again.

Consequently $mp(k)/k$ below half is a nondecreasing list in $[0,1]$. At half, if present, this ratio is one. Use the list as the cumulative law of the threshold $a$ up to the last index below half, putting all remaining mass at $\lceil m/2\rceil$. Then $\mathbb E P_a(k)=p(k)$ at every size by complementarity. This works also at $m=1$. Independent thresholds give exactly the same score, and some deterministic choices do at least as well. This proves the reduction without any classification of extremal families.

## 6. Sharpness of the uniform density floor

For three tested axes the number $\delta_0=(3-\sqrt5)/2$ in [crossing overlap §2](crossing-overlap.md) is the smallest possible universal floor for guaranteeing at least the fine mass in the coarse subtable. For any proposed smaller floor choose a rational $d=s/m$ strictly between its maximum with $1/3$ and $\delta_0$. Put $L=sm$. In (4) take the three permutations of $(s,m,m)$ with equal shares of total weight $1-\epsilon$ and take $(m-s,m-s,m-s)$ with weight $\epsilon$. All are admissible since $(1-d)^2>d$. If all three families have $p_i(s)=d$, the score is at most
$$
                 (1-\epsilon)d+\epsilon(1-d)^3<d.
$$
Here disjointness of complementary sets gives $p_i(m-s)\le1-d$, and $(1-d)^3<d$ for $d>1/3$. Otherwise, by (5), some family in the reduced list has $P_a(s)=0$, giving score at most $(1-\epsilon)2d/3+\epsilon$. For $0<\epsilon<d/(3+d)$ this too is strictly below $d$. Thus $V_{\{1,2,3\}}(m,L)<d$. The examples may have all their fine densities equal to the same $d$. At two axes the integrated density always survives by [crossing descent §4](crossing-descent.md).

For instance $m=8,s=3$ permits $\epsilon=1/10$ and gives an upper bound $27/80+25/1024<3/8$. The first value in this sum is the contribution of the three permutations, the second is $(1/10)(5/8)^3$. This is an upper example for the mass guarantee, without a claim that the displayed distribution minimizes (4).

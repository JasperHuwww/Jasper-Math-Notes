# Alternating cycles and the odd rectangle condition

[PROOF, provisional hand proof] This addresses [checker lift §1](../checker-lift.md), assertion 2. Here odd refers to the bit sum on a matched rectangle. The alternating cycles in §1 must in fact have even length measured in rows. We do not obtain a contradiction for all near-full partial tables.

## 1. Signs and cycles

Let $T$ be a partial Latin table of order $m$. In one orientation write $F(x,y)\in\{\pm1\}$ for the signed entry on each occupied position of the row-column projection. Require the product on every fully occupied nontrivial matched rectangle to be $-1$. Fix two distinct symbols $s,t$ and take all closed alternating cycles of their matchings. A cycle $C$ of length $d$ in row units has rows $x_i$, columns $y_i$, indices modulo $d$, and entries
$$
                 T(x_i,y_i)=s,\qquad T(x_i,y_{i+1})=t .
$$
Here $d\ge2$ by Latin uniqueness. The cycles are disjoint in rows and in columns. If the odd requirement holds also in the projection on rows and symbols (with a possibly unrelated sign array), every such $d$ is even. Indeed the product of the two signs at $(x_i,s),(x_i,t)$ changes sign at each step, by the shared column $y_{i+1}$ of the corresponding crossed cells.

On the union of the cycles write $\sigma$ for the successor permutation. Use a single index for the corresponding row and column of the $s$ matching. Normalize
$$
         A_{ij}=F(x_i,y_j)F(x_j,y_j),\qquad
         r_i=A_{i,\sigma i},\qquad R_C=\prod_{i\in C}r_i .
$$
This does not change any rectangle sign. On fully present pairs with $i\ne j$ we have
$$
        A_{ij} A_{ji}=-1,\qquad
        A_{i,\sigma j} A_{j,\sigma i}=-r_i r_j .                 \tag{1}
$$
Each identity only requires the positions in that identity, in addition to the two matching cycles. The product $R_C$ is the product of all $2d$ original signs along the alternating cycle.

## 2. Two disjoint charges for holes

Inside $C\times C$ consider any full antidiagonal $\{(i,l-i):i\in C\}$ of offset $l$ modulo $d$. Its product by the first identity is $(-1)^{(d-f_l)/2}$ where $f_l=\#\{i:2i=l\}$, since the fixed entries are one. By the second it is $R_C(-1)^{(d-f_{l-1})/2}$ since the new fixed entries are $r_i$. Comparison gives $R_C=(-1)^{d-1}$, in particular $-1$ for even $d$. Thus if this parity fails there must be **at least $d$ holes** in this block, one on every antidiagonal. It suffices that a single antidiagonal is complete to force the parity.

For distinct cycles $C,D$ of lengths $d,e$ put $g=\gcd(d,e)$. Between the two blocks $C\times D,D\times C$ group the positions by $i+j\bmod g$. If one group is completely filled, multiply the first identities across its $de/g$ pairs. The product is $(-1)^{de/g}$. The second identities on the preceding offset have the same left product and right product multiplied by $R_C^{e/g} R_D^{d/g}$. Hence
$$
                   R_C^{e/g}=R_D^{d/g}.                          \tag{2}
$$
Failure requires at least $g$ holes in the union of these two blocks. The offsets need not be canonically labelled since completeness of some group is independent of the two origins.

Let $H$ be the total number of holes. At each fixed $s,t$ the blocks charged above are disjoint, so
$$
 H\ \ge\
    \sum_{C:R_C\ne(-1)^{d_C-1}}d_C
    +\sum_{\{C,D\}:\ (2)\ {\rm fails}}\gcd(d_C,d_D).              \tag{3}
$$
The second sum is over unordered pairs. Do not sum over all $s,t$ without a multiplicity estimate.

## 3. Consequences

In a full table all even cycle lengths at a fixed pair have the same 2-adic valuation. Indeed $R_C=-1$ and (2) requires $e/g,d/g$ both odd. Under the second orientation in §1 this covers all their cycles. Equivalently a suitable power of the relative permutation acts by disjoint transpositions along all cycles at once. In particular with $L$ the least common multiple of the lengths, that power is $L/2$.

For a near-full table at fixed length cutoff $k$, suppose some fixed pair has at least $\eta m$ **rows** in cycles of length $\le k$ with $R_C=-1$, and the second orientation holds. For that pair there is a value $a$ such that all but $O_k(H/(\eta m))$ rows in cycles of length $\le k$ satisfy
$$
       \nu_2(d_C)\ge a,\qquad R_C=-1\ \Longleftrightarrow\
                                      \nu_2(d_C)=a.               \tag{4}
$$
Indeed at least $\eta m/k^2$ negative cycles have some common valuation $a$. Every exception in (4) violates (2) with every cycle in that group, so (3) bounds the number of exceptions. The statement is uniform in the pair. Every length-two cycle is negative automatically. Positive cycles above valuation $a$ must have holes on every internal antidiagonal. A global hole count $o(m^2)$ alone permits many such internally spoiled cycles for a given pair.

## 4. A length bound in the full case

If the row-column table is full and obeys the single odd orientation there, its sign matrix $F$ is Hadamard. For any two distinct rows the product of the two signs in each column reverses when we move to the column in the second row carrying the first row's symbol. This is a fixed-point-free permutation of the columns, so the two rows are orthogonal.

On a full internal block with $R_C=-1$ (and also on a linear segment with all needed entries) we have for $0\le i<j<d$
$$
           A_{ij}=(-1)^{j-i-1}r_i r_{i+1}\cdots r_{j-1}.         \tag{5}
$$
The first superdiagonal is the definition. For the second use the second relation (1) with $j=i+1$. Further steps move both ends one position inward by (1), multiplying by $r_i r_{j-1}$. Thus after conjugating by diagonal signs with successive ratio $-r_i$, the block has ones on its diagonal, minus ones above it and ones below it. Acting on the vector with entries $z^j$ for $z^d=-1$ it has eigenvalue $-2z/(1-z)$, by the geometric series. Taking $z=\exp(\pi i/d)$ gives
$$
            \csc(\pi/(2d))\le\sqrt m,\qquad
            d\le\frac{\pi}{2\arcsin(1/\sqrt m)}.                 \tag{6}
$$
Here the block operator norm is at most that of $F$, since the normalization was by signs. Full occupancy is essential for the Hadamard assertion. Even without the second orientation the same length argument applies to odd cycles using (5).

For a partial table fill the holes by zero. Two distinct row inner products in absolute value are at most a constant times the sum of their missing degrees. In fact if the rows have $a,b$ holes, the partial bijection matching their symbols has domain and image each of size at least $m-a-b$. On its arrows the two row products sum to zero whenever both are nonzero. An arrow with exactly one nonzero endpoint can be charged to a missing cross position, in at most $a+b$ arrows overall. The two uncovered sets cost another $2(a+b)$ in the sum of twice the inner product. Thus the squared Frobenius norm of $FF^\top$ is $O(m^3+m^2 H)$ by summing squares. In particular $\|F\|_{\rm op}=o(m)$ for near-full tables. This only bounds lengths of fully filled blocks or segments in (5), since those may fail to occupy most of a long cycle.

## 5. Exactness for the two specified matchings

For the isolated constraints (1) with just the two specified matching colours the lower bound (3) is sharp, if every length-two cycle is assigned $R_C=-1$. This does not assign actual other Latin labels or enforce their parity tests. Prescribe all $r_i$ with the stated products, protect the two matching positions at every row and allow deletion of any other entries.

On the antidiagonal of offset $l$ in a single cycle identify an entry by its row $i$. The two involutions comparing signs in (1) are $i\mapsto l-i$ and $i\mapsto l-1-i$. Their product is a unit shift, so they give a connected graph. Fixed points correspond exactly to the prescribed diagonal or successor signs. There are two fixed points in total. After suppressing fixed loops the graph is a path with these prescribed endpoints. All interior signs follow from either end. Their compatibility is exactly the product test of §2, because each edge equation relates its two ends by a sign and every interior unknown occurs twice. At a bad parity, delete any one interior position, disconnecting the two forced ends. This is possible for $d>2$ and the obstruction at $d=2$ was excluded in the assertion.

On the two cross blocks the same two involutions are both fixed-point-free and their product translates by one in opposite directions on the two indices within either block. The orbit in one block has length $\operatorname{lcm}(d,e)$ and is precisely the specified class modulo $g$ there. Thus the union for this offset is one cycle, of twice that length, with no prescribed entry. The product test (2) is necessary and sufficient. If it fails, delete one position to obtain a path with free ends. All these systems have disjoint unknown positions after fixing the matching signs. This proves sharpness for the restricted question.

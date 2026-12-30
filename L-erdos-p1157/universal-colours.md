# Close to linear many bits suffice for every four-block colour test

[PROOF, provisional hand proof for independent audit] There is one list of colourings of the complete set of **potential triples**, chosen without knowing which triples exist. Restrict this list to any given linear triple system. It realizes its full four-block profile up to fixed accuracy, including the distinction between six and seven vertices. The same list works on every system, with real logarithmic size $O_{q,\epsilon}(n\log^2(2n))$. We give a lower example for the number of bits in §6 and a sampling consequence in [observing profiles](observing-profiles.md).

## 1. Normalizations and the tests to preserve

The host $T$ is an arbitrary linear triple system on $n$ labelled vertices. Alternatively it is a partial Latin table on three classes of size $n$, with a specified order of the parts. Use block masses $1/n^2$ and count ordered descriptions of four distinct blocks spanning at most seven points in units of $n^3$. One can prescribe each incidence type, a fixed orientation and any word in $q$ colours. Use fixed injective embeddings of each labelled pattern. The finite multiplicities for unordered copies are then obtained by division by the automorphism order. No lower bound on host density or number of descriptions is needed.

For a signed real function $h$ on actual triples use the pairing
$$
                       \langle h,V\rangle_T=n^{-2}\sum_{a\in T}h(a)V(a).
$$
Take as dual tests $V$ the following functions of an actual root block:

* products of three vertex signs in a fixed order in the partite case, symmetrized over orders for unordered blocks,
* for each pattern and distinguished slot, the coefficient of a weight at that slot in the normalized four-block count. Put arbitrary real weights bounded by one at the other three slots, allowed to be different. Thus each coefficient is the sum of products at completions divided by $n$.

These form a uniformly bounded family. At a root block there are only a bounded number of ways to place its vertices, and at most $O(n)$ completions per placement as verified below. Include negatives and the constant. We will approximate every such coefficient in $L^1(T)$ by a member of a single list of bounded functions on ambient triples with
$$
                      \log|\text{list}|\le C_\epsilon n\log^2(2n).
                                                                    \tag{1}
$$
The lists have no efficiency requirement for generating or evaluating their members.

## 2. Matched diagrams and distinct vertices

Replace a linear system by the partial Latin table of all six orders of each block, with three copies of the vertex set. Extend a block weight to every order and put zero on holes. This is a partial table because of linearity. In the tripartite problem we can use just the assigned part order and its permutations.

Use the abstract ordered slots
$$
               (x,y,s),\quad (u,v,s),\quad (x,v,t),\quad(u,y,w).
$$
Initially allow all coincidences. For either matched root the coefficient is the test of [short certificates §4](short-certificates.md). For either crossed root the coefficient on its pair of endpoints is $A_{a,b}g$ of (1) there with the two matched weights and the opposite crossed indicator with weights. Apply (9) there at fixed resolution. The $L^2$ approximation on the whole endpoint grid gives the needed $L^1$ approximation on the root triples because each pair occurs at most once in this order. A fixed sum over the placements on an unordered root costs at most six such lists. This proves (1) for the unrestricted coefficients.

To require seven distinct vertices, independently give each actual vertex a uniform label in $[7]$ and demand a specified distinct label at each of the seven positions. The demand can be imposed by multiplying each of the three other weights by unary tests in its own positions and multiplying the coefficient by unary tests at the root. When a slot is evaluated in a specific order we may use the corresponding nonsymmetric array on that ordered table. A record of the labelling costs $O(n)$ bits. The expectation is exactly $7^{-7}$ times the injective coefficient. By boundedness, averaging $O_\epsilon(1)$ independent trials and rescaling approximates this coefficient in $L^1(T)$ to the desired accuracy for some samples. More explicitly the expected $L^2(T)$ squared error after rescaling is $O(7^{14}/\#\text{trials})$. Approximate each restricted coefficient by the previous lists at a sufficiently small fixed resolution. This proves (1) for the injective seven-vertex diagram.

For the six-vertex version impose just $t=w$, with all remaining positions distinct. If both matched blocks are distinct, they meet only at $s$. Thus $x,y,u,v,s$ are distinct. Neither crossed third point can be one of these five, since the block would then repeat a pair of one of the matched blocks or repeat one of its own vertices. If the matched blocks coincide, the order $u=x,v=y$ gives a trivial repeated description, and the reversed order has a crossed pair of identical vertices, impossible. Thus subtract the injective seven-point version from the unrestricted one, ignoring the repeated description with root cost $O(1/n)$. This gives exactly the desired coefficient up to that error. For boundedly many small $n$ one may instead use a direct finite grid of all bounded functions. These arguments preserve the ordering of all the slots.

## 3. The other seven-point diagram

A sail consists of a base $(i,j,k)$ and three spokes $(s,i,x),(s,j,y),(s,k,z)$. The three base vertices and the centre are the only shared points. Given the base and $s$ outside the base the spokes, if they exist, are unique and have distinct new endpoints off the base by linearity. We may also use the label filters of §2 on the seven positions.

At the base root, with the three weighted spoke arrays $F,G,H$ on their incident pairs, the coefficient is
$$
                     n^{-1}\sum_s F(s,i)G(s,j)H(s,k).
$$
Sample $O_\epsilon(1)$ values of $s$ and store their three quantized rows. A mean square argument gives (1). At a spoke root $(s,i,x)$ the coefficient depends just on $s,i$ before the optional label filter. It is
$$
              V(s,i)=n^{-1}\sum_{j,k} A(i,j,k)G(s,j)H(s,k),        \tag{2}
$$
where $A$ is the base weight on the ordered triples, zero elsewhere. For each fixed $j$, the matrix $B_j=(A(i,j,k))_{i,k}$ is a weighted partial permutation. In ordinary matrix notation
$$
                V(s,\cdot)=U_s H(s,\cdot),\qquad
                U_s=n^{-1}\sum_j G(s,j)B_j,\qquad
                \|U_s\|_{\rm HS}^2\le1.                           \tag{3}
$$
Indeed $j$ is unique at each $i,k$. Row vectors in this display are read as columns. Norms on functions of one vertex use uniform measure on that vertex.

For $\tau=\epsilon/8$, sample $O(\tau^{-2}\log(2n))$ values of $j$ with replacement, **the same sample for all $s$**. At a sampled $j$ use signs of the respective means at the nonzero positions of $B_j$ and signs of means $G(s,j)$, independently in the two lists. The sampled matrix for each $s$ has mean $U_s$ and norm at most one before averaging. By [Latin menus (3)](latin-menus.md) and a union bound, some sample gives $\|\widehat U_s-U_s\|\le\tau$ simultaneously in all rows $s$. Store the signed partial permutation and the $n$ signs per sampled index. This costs $O_\epsilon(n\log^2(2n))$ bits in total.

For each $s$ take the left singular space of $\widehat U_s$ above $2\tau$. As in [short certificates (5)](short-certificates.md), its dimension is at most $\tau^{-2}$ and projection loses at most $3\tau$ in (3). Store a $\tau$-net point in its unit ball per row and clip componentwise. This costs only $O_\epsilon(n)$ more bits. The squared row errors in normalized $L^2$ are at most $16\tau^2$. The pairs $s,i$ used by actual ordered roots are a sublist without repetition, so (1) follows. The sample of $j$ here is shared even though the row subspaces at $s$ are different.

By the intersection count in [entropy samples §5](entropy-samples.md), a linear four-set on seven vertices is one of these two diagrams. On six points the six extra incidences exhaust the available six pair intersections. Thus every point has degree two and the diagram is a Pasch, as in §2. Fewer than six points are impossible by the same count. This proves completeness of the tests.

## 4. A single list of genuine colourings

For every fixed $q,\epsilon$ there is a family of functions from the set of possible blocks to $[q]$, of log size at most $C_{q,\epsilon}n\log^2(2n)$, with the following simultaneous property. For every $T$ and every colouring $f_c=1_{\{\text{colour }c\}}$ of its blocks, a member $g$ of the family satisfies
$$
              \sup_{c,V}|\langle f_c-1_{\{g=c\}},V\rangle_T|
                                      \le\epsilon                 \tag{4}
$$
on the dual tests above. This also applies to fractional colourings $f$ with $\sum_c f_c=1$ pointwise. Only the restriction of $g$ to $T$ is used. Telescope on the four slots to see that each colour word changes by at most $4\epsilon$. Vertex sign comparisons and colour densities are preserved to $\epsilon$.

To prove this take a deterministic list as in (1) at error $\epsilon/8$, including the product signs, and use a fixed common absolute bound $B$. For a probability vector field $h$ on the ambient triples start with uniform probabilities. If some colour and list member have signed discrepancy above $\epsilon/4$ on $T$, add $\epsilon/(4B^2)$ times that signed list member in that coordinate, then project each probability vector to the simplex in Euclidean distance. The squared distance to $f$, integrated on $T$, drops by at least $\epsilon^2/(16B^2)$ since projection toward a point of the simplex is contractive in distance to that point. The initial distance is at most two. Encode only these boundedly many choices of colour, sign and list index. The resulting soft field is determined on **all** potential triples even though the constraints were tested only on $T$.

For each such field choose independent colour draws at the potential triples. For fixed $T$, failure of rounding to within $\epsilon/4$ on all the list tests and all colours has probability at most $\exp(-c_{\epsilon,q}n^2)$ for large $n$, by the bounded sum tail and (1). Use $n^2$ independent whole draws per field. For any one pair of field and $T$ the probability of having no good draw is at most $\exp(-c_{\epsilon,q} n^4)$. A union bound over the soft fields and even $2^{O(n^3)}$ possible supports allows fixing all draws before seeing the host. Include every resulting hard rule. The two discrepancies and the cost of list approximation are within (4). For small $n$ all colourings of the ambient triples can be included by increasing the constant. The same conclusion for fractional colourings at small $n$ needs an additive rounding allowance, so the fractional assertion is only for sufficiently large $n$ at each fixed accuracy.

## 5. Preserving (H) witnesses without a known table

In a full Latin table the three vertex sign tests control all three ordinary pair cut norms, since the remaining function may be constant. Thus a violation of the lower test of [parity counting §1](parity-counting.md) can be witnessed by a two-colouring from the list, using accuracies decreasing sufficiently slowly. Conversely any such witnesses on the restricted list are witnesses in the original problem. The signed test is also preserved by summing over the sixteen words. At a prescribed density it suffices to allow an $o(1)$ discrepancy in density, since changing $o(n^2)$ cells costs $o(1)$ in normalized statistics. All these witnesses use $n^{1+o(1)}$ bits, before the underlying Latin square is known. The $o(1)$ and the bit allowance can be fixed independently of the sequence of hosts by diagonalizing the finite accuracy bounds.

In particular the test for the existence of an exceptional colouring becomes a list of linear and degree-four statistics of the **uncoloured** table with predetermined masks. Failure of supersaturation with a positive-density mark is also preserved on this list. This does not bound the values of those statistics on an arbitrary table.

## 6. Why the bits cannot be linear for the dual comparison

For $q=2$ and some absolute $\epsilon>0$, any family satisfying (4) for all full Latin tables requires log size $\Omega(n\log n)$ along a subsequence. This lower bound concerns (4) with arbitrary other slots, not just the list of attainable four-word vectors.

Take $m=2^k$, $n=2m$. Each part has two halves indexed internally by $\mathbb F_2^k$. Use the four blocks of a binary additive base table. Both diagonal blocks use addition with labels in the first half, and are fixed for the entire construction. Off the diagonal use the second half of the label set. At a row $x$ in the first half and column $v$ in the second, the label is $s=\pi(x)+v$, with $\pi$ an arbitrary permutation of the $m$ vectors. At a row $u$ in the second half and column $y$ in the first, the label is $s=u+y$. This gives a full Latin table for every $\pi$.

Use the first diagonal block as the distinguished crossed slot. At the two matched slots use signs $(-1)^{\pi(x)\cdot s}$ and $(-1)^{u\cdot s}$ respectively on the indicated blocks. At the opposite cross use $(-1)^{u\cdot v}$ in the second diagonal block. Use zero outside the indicated blocks. For each fixed root pair $x,y$ the product is
$$
          (-1)^{\pi(x)\cdot y}
$$
for every one of the $m$ labels $s$, since $v=s+\pi(x),\ u=s+y$. The coefficient, allowing both the seven- and six-vertex outcomes, is thus one half this sign on the fixed root block and zero elsewhere. The two matched blocks are distinct, so there is no repeated-cell contribution. This coefficient is a sum of two allowed tests, one for each span.

Mark exactly the positive entries on the first diagonal block. Any approximating rule in (4) must disagree with this mark on at most $4\epsilon n^2=16\epsilon m^2$ of the common root positions, since the signed discrepancy counts every error positively. Changing $\pi(x)$ at a single row changes exactly half that row by character orthogonality. Consequently two permutations approximated by the same rule differ on at most $64\epsilon m$ rows. A ball of this radius in the permutations has size at most $(m+1)m^{64\epsilon m}$. Dividing $m!$ by this upper bound proves the assertion, for instance at $\epsilon=1/256$.

The same lower bound up to constants applies in the unrestricted linear problem by forgetting parts in this tripartite example and supporting the other tests on their assigned blocks. The specified incidence roles force the root order. In detail the arm blocks on $X_1Y_2$ and $X_2Y_1$ share the pivot in $Z_2$. Their intersections with the opposite block on $X_2Y_2$ are in $Y_2$ and $X_2$, fixing the remaining root contacts in $X_1,Y_1$. Changing the normalization from $2m$ to $6m$ just changes the required fixed accuracy.

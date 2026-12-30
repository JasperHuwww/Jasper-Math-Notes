# The two labels must have subquadratic joint support

[PROOF, local research handoff, unrefereed] Assumptions are precisely the half-density regime with a second labelling as in [even-relations](../even-relations.md), §§4, 6, 7. We use its properties 1–3 and (16). All means and cut norms are normalized. The small-error convention for $j$ free coordinates is $o(n^j)$ exceptions. Fixed finite limits below may be taken along subsequences.

**Claim.** Write $L(x,y)=t$ for the original red symbol and $C(x,y)=b$ for the second colour, defined on all but $o(n^2)$ cells. Then
$$
     |\{(L(x,y),C(x,y)):(x,y)\text{ red and labelled}\}|=o(n^2).
$$
Equivalently, on a uniform red cell the multiplicity of the pair tends to infinity in probability. For the reverse implication, pairs with multiplicity greater than $K$ cost at most $n^2/K$.

## 1. Signs and a dense relation

Write $F,G,H$ for the $XY,XT,YT$ incidence indicators and $f,g,h$ for their signs ($+1$ on edges). All three signs have $o(1)$ cut norm. Use the actual partial matchings $M_t:D_t\to I_t$ of $L$. Extend each matching of $C$ separately to a permutation $P_b:X\to Y$. Its added edges number $o(n^2)$ in total. Put
$$
       v_b(p)=f(p,P_b p),\qquad w_b(z)=f(P_b^{-1}z,z).
$$
These are the signed columns of $B,J$ in the peer note up to the added entries. For almost all $b$, the two sign classes have sizes $n/2+o(n)$. We will always discard added positions in any appeal to the Latin property. In particular crossing a fixed $C$-colour pair with distinct signs gives two cells either both blue or both red of the same $L$-symbol, with $o(n^3)$ exceptions. A pair in $M_t$ gives two crosses with the same $C$ and opposite signs, also with $o(n^3)$ exceptions. These statements hold for the $C$ in §4. If one assumes only an almost complete $C$ and the transposition rule (12), properties 1 and 3 follow also by saturation. Indeed mixed pairs with both crosses red number at most $(1/2+o(1))\sum_b 2n_b^+ n_b^-$ by the $F$ cut test on each of the two rectangles per colour, with a total additive $o(n^3)$ error. Here $n_b^\pm$ count the two signs. Transposition and the red flip supply $(1/4+o(1))n^3$ such pairs, so balance and the claimed mixed rule follow by counting both crosses separately.

Suppose there are at least $\delta n^2$ different pairs. Choose **one** red representative $(x,y)$ for each such $(t,b)$. This is a set of distinct cells. By (16), for almost all choices of representative and extra row $p$,
$$
            f(p,y)=1\ \Longrightarrow\ g(p,t)=v_b(p).
$$
The dual implication holds for an extra column. Thus with normalized Hamming distance $d$ and normalized inner product,
$$
   d(g_t,f_y v_b)=\tfrac12\langle g_t,v_b\rangle+o(1),\qquad
   d(h_t,f^x w_b)=\tfrac12\langle h_t,w_b\rangle+o(1)
   \tag{1}
$$
in mean absolute error on representatives. Here $f_y$ is a column and $f^x$ a row. Indeed disagreement in the first case means agreement of $g_t,v_b$ on the negative part of $f_y$, up to exceptions, and the positive part has size $n/2+o(n)$ for typical representatives. For each fixed $b$, averaging $|\langle g_t,v_b\rangle|$ over all $t$ gives $o(1)$ uniformly, by testing the cut norm of $g$ against $v_b$ and the signs of the inner products. Since pairs are distinct and dense, both distances in (1) tend to zero in mean.

For typical representatives there are $n/4+o(n)$ rows $p$ with $v_b(p)=-1$ and $f(p,y)=-1$. For each $b$ apply the $F$ cut estimate to its negative row set and sum absolute discrepancies over $y$. At fixed $b$ each $y$ occurs at most once among the representatives. The mixed rule gives $f(x,P_b p)=f(p,y)$ on almost all these rows. Equation (1) therefore gives
$$
             p\in D_t,\qquad P_b p\in I_t .
$$
Let $p'=M_t^{-1}P_b p$. The two edges at $t$ in rows $p,p'$ force $P_b p'=M_t p$ and $v_b(p')=1$. Each exceptional transposition here costs at most once since $t,p,p'$ determine $b$ from the labelled cross. The map $p\mapsto p'$ is injective, and all these new rows are also in $D_t\cap P_b^{-1}I_t$. Together the two signs account for $n/2+o(n)$ rows, so
$$
                   |P_b D_t\triangle I_t|=o(n).
   \tag{2}
$$
All uses of typicality can be enforced simultaneously by deleting $o(n^2)$ pairs with a slowly vanishing tolerance.

Call the remaining relation $R\subset T\times [n]$. Trim the columns $b$ of degree less than $\delta n/4$, leaving at least $\delta n^2/2$ pairs for large $n$. There are $\Omega_\delta(n)$ tests $t$ with $S_t=R(t)$ of size at least $\delta n/4$. We may insist on $|D_t|,|I_t|=n/2+o(n)$ at tests. Refer to the trimmed relation for the rest of the proof.

## 2. A test gives finite partitions exchanged by typical matchings

For any selected test $t$ form the bipartite graph
$$
                 U_t(x,y)=1_{\{C(x,y)\in S_t\}}
$$
with missing entries counted as zero. Each side has degree $|S_t|$ up to total error $o(n^2)$ by the Latin property. By (2) almost all its edges satisfy $g_t(x)=h_t(y)$.

Pass to a subsequence and partition each side into corresponding pieces indexed by $i=1,\ldots,l_t$, with maps $a_t:X\to[l_t]$, $b_t:Y\to[l_t]$. Use subscripts on $b_t$ to distinguish this map from a colour $b$. Require the following.

- Each index has the same positive limiting mass on both sides. The partitions refine the sign split $g_t,h_t$ with the same signs on corresponding pieces.
- All but $o(n^2)$ graph edges lie within corresponding pieces.
- Inside one piece, a cut of its two vertex sets into two classes with both classes of positive limiting mass cannot have $o(n^2)$ crossing edges, even on a further subsequence. Crossing edges here join different classes in either direction.

Indeed start with the sign split and maximize the number of pieces obtainable along any subsequence with just the first two conditions. The degree estimate forces equal masses across each piece and mass at least $\delta/4$ per piece. It also forces both sides of any further positive-mass split with negligible boundary to have positive mass in each new class. This proves existence and the third property.

For a uniform original symbol $u$, the restricted graph on $D_u\times I_u$ has the same no-splitting property in probability, measuring sizes still on scale $n$. Here are details to justify using a joint sample of its two sides. Take for each positive integer $j$ a partition of bounded size refining the pieces on which the average matrix of $U_t$ has residual cut norm at most $1/j$. A witnessing cut increases the squared norm of the averages by at least $1/j^2$ after splitting both sides. For fixed $j$, the portions of every part sampled by $D_u,I_u$ are half their sizes up to $o(n)$ in probability, by the cut estimates for $g,h$. Take $j$ to infinity slowly so that the sum of absolute sampling errors is $o(n)$ with high probability. If a sequence of such samples admits a split of a piece with negligible crossing count and both classes macroscopic, extend each class to the full parts in the proportions observed within each sampled part, rounding and using arbitrary proportions for empty samples. The class counts in the full parts differ from twice their sampled counts by total $o(n)$. For the average matrix the full crossing count is therefore four times the sampled one up to $o(n^2)$. The cut errors for crossing rectangles cost $o(n^2)$ on both sides. This contradicts the third property. The argument applies also to a split into boundedly many labels, by taking a single class against the rest.

For all but $o(n)$ choices of $u$,
$$
        U_t(x,M_u p)=U_t(p,M_u x)
$$
for all but $o(n^2)$ pairs $x,p\in D_u$, by the $C$ transposition. On the sampled graph give each $x\in D_u$ the label $b_t(M_u x)$ and each $y\in I_u$ the label $a_t(M_u^{-1}y)$. For almost all sampled edges the labels agree since the transposed edge lies inside corresponding pieces. They must therefore be asymptotically constant in each piece. Denote the common label in piece $i$ by $\pi_{t,u}(i)$. The matching and its inverse exhaust the sampled sides, so this is an involution. More explicitly, almost every row in piece $i$ is sent into piece $j=\pi_{t,u}(i)$ and almost every column in that piece $j$ comes from piece $\pi_{t,u}(j)$, forcing $\pi_{t,u}(j)=i$. In particular
$$
                b_t(M_u x)=\pi_{t,u}(a_t(x))
                \quad (x\in D_u)
   \tag{3}
$$
up to $o(n^2)$ errors over all $u,x$. Take arbitrary involutions on exceptional symbols.

## 3. Reading equality from the second colour

For a fixed test the equality bit $1_{\{a_t(x)=b_t(y)\}}$ is unchanged at almost all diagonal moves of $L$. Indeed at the two crosses of a pair of rows of $M_u$ use (3) and involutivity. Each exceptional $(u,x)$ costs at most $n$ choices.

It follows that there is a bit $e_t(b)$ on $C$-colours that agrees with this equality bit off $o(n^2)$ cells. To see this, fix a typical colour $b$ and split each of its two sign classes by the equality bit. Two macroscopic opposite-sign classes with different bits would give $\Omega(n^2)$ pairs with one red cross by the $F$ cut estimate. For almost all of them the other cross would be red with the same $L$ by the mixed rule. This contradicts invariance on the move. Exceptions over all $b$ still cost $o(n^3)$ since the pair of positions is recovered from the move and its orientation. Both signs have asymptotically half the positions at a typical $b$, so all but a vanishing fraction of its positions must agree on one bit.

In particular $e_t(b)=1$ on all but $o(n)$ of $S_t$, by the second partition property. **For every fixed selected test** the number of pairs of the trimmed relation with $e_t(b)=1$ is at least $(\delta^2/16-o(1))n^2$. This uses the column trimming in §1. It does not require the exceptional positions on the single matching $M_t$ to be negligible relative to that matching.

## 4. A product of finite fibres

Choose infinitely many tests in sequence (each test is a sequence of symbols). At each step pass to further subsequences as above. Make the next $g_t$ asymptotically balanced in every joint row part of the preceding tests, possible since a positive fraction of symbols are eligible and $g$ has vanishing cut norm. Pass to limits for all finite type frequencies and distributions of the corresponding permutations on uniform $u$. Only finitely many tests at a time will be used. Equivalently take a diagonal subsequence.

For any finite set of tests, the limiting row and column type distributions are uniform on their respective supports, and these supports have equal size. To check this, let $i,j$ be joint types and $\pi_u$ the tuple of componentwise involutions. The samples $D_u,I_u$ have half the masses of each type for almost all $u$. Thus in the limiting distribution $\pi_u$ sends the row law to the column law. Moreover
$$
                 \Pr_u(\pi_u i=j)=\Pr_Y(j)
   \tag{4}
$$
for $i$ of positive row mass, since counting red cells between these two type classes gives half the product of their sizes up to $o(n^2)$ by the $F$ cut norm, and (3) counts the same cells by matchings. Consequently all positive row and column masses coincide. We need not identify their supports. In particular a tuple of involutions can exchange two different supports.

Use a finite base of earlier tests. For a further test the joint row support extends each base type by the same number $s$ of indices, by uniformity. This is also the number on the column side because both full support sizes agree between sides, and likewise both base sizes. The number $s$ is even by conditional sign balance. Choose a base for which the least value of $s$ attained infinitely often is as small as possible over all finite bases (the empty base is permitted). Keep infinitely many later tests attaining this value. After adjoining any finite number of them to the base, conditioning can only lower the fibre sizes of future tests. By minimality, only finitely many of the remaining tests can give a strict drop. Greedily select a subsequence on which each next test still has size $s$ over all earlier selections and the base.

Consequently, conditional on any fixed base type on either side, all the further coordinates are independent uniform on their respective $s$-element sets. Indeed a fibre contained in a given $s$-element set and of size $s$ is that set. Pass to a subsequence on which each extra alphabet has the same size, with the same support sets $A_i$ over row base types $i$ and $B_j$ over column base types $j$. Their number is bounded solely in terms of $\delta$.

Fix a row base type $i$ and a column base type $j$. Condition on $\pi_u i=j$ in the base, an event of fixed positive probability by (4). In every extra coordinate the involution maps $A_i$ onto $B_j$ and thus also $B_j$ onto $A_i$. Each specified input in $A_i$ is sent uniformly onto $B_j$ by (4) on the extended tuple, conditional on the base event. Therefore $A_i,B_j$ are disjoint or equal: if they intersect, every input in the intersection stays there, forcing it to exhaust $B_j$.

## 5. Even fibre obstruction

Take $m$ extra tests. Suppose a representative lies at row base type $i$ and column base type $j$ and has $e_1(b)=1$, indexing just these extra tests. By §3 there are $\Omega_\delta(n^2)$ such representatives in total, apart from negligible errors. Their base pairs must have $A_i=B_j$, and their symbol $u$ sends $i$ to $j$ by (3). For any extra coordinate $d$ with $e_d(b)=1$, its involution must fix some point of $A_i$.

On uniform $u$ conditional on the base event, let $Z_d$ count these fixed points in $A_i$. We have $\mathbb E Z_d=1$ and $\mathbb E Z_d Z_{d'}=1$ for $d\ne d'$ by (4) on the joint fibres. Indeed each input pair has probability $1/s^2$ of mapping to itself. These bounded variables are pairwise uncorrelated, and each is even, since $s$ is even and the permutation on the common set is an involution. Except for conditional probability $O(s^2/m)$, at least $m/3$ tests have $Z_d=0$, by Chebyshev on their sum.

Now fix such a symbol $u$ and base pair. For uniform $b$, the probability of $e_1(b)=1$ and $e_d(b)=0$ on all those zero tests is at most $(1-1/s)^{m/3}+o(1)$. Indeed sample a uniform cell to sample the colour. Conditional on the two base types of **that independent cell**, its extra coordinates have the product laws of §4 on the two sides. If the two support sets are disjoint then $e_1=1$ is impossible. Otherwise each equality bit has probability $1/s$ independently. The error is uniform over subsets for fixed $m$ by finiteness. This step uses the full colour distribution, not the distribution of colours conditional on having a representative.

The proportion of admissible pairs $(u,b)$ in the product space is therefore at most
$$
        O_{\rm base}\big(s^2/m+(1-1/s)^{m/3}\big)+o(1)
$$
after summing over the fixed base pairs. Every retained representative uses a distinct pair, and all but $o(n^2)$ of them obey the finitely many tests. Taking $n$ to infinity and then $m$ large contradicts the fixed lower bound from §3. This proves the claim.

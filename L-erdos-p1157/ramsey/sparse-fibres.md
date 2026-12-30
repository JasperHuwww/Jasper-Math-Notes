# A strict third gap from a few prescribed tables in a Steiner construction

[PROOF, provisional, conditional on the mixed comparison and quotient inputs] The base order is bounded, but most crossing tables and all internal systems can be completely arbitrary. The permitted crossing tables need not be consistent in their relabellings. The conclusion is a single-set assertion on one vertex set.

## 1. Statement

Fix a Steiner triple system $A$ of order $v\ge3$. At each point place a fibre of $m$ vertices, so $n=vm$. Use arbitrary linear triples within fibres. Other triples must project onto a block of $A$, using one vertex in each of its fibres. On each block we allow an arbitrary partial Latin table. Thus the whole host is linear, without a completeness assumption.

Fix a base point $o$. Let $d$ be the dimension over $\mathbb F_3$ of the functions $l$ on base points with $l(o)=0$ and zero sum on each block. Then $3^d\le v$ by [ternary quotient §2](ternary-quotient.md). There is a choice of $\max(1,d)$ base blocks such that if their tables are subfamilies of products of bounded-order Steiner tables and binary projective tables of arbitrary orders, up to separate bijections of the axes for each block, the following holds for fixed bound $b$ on the first kind of factor. There are constants $\epsilon,c>0$ depending only on $A,b$ such that at sufficiently large $m$ any subfamily $E$ with
$$
                 3|E|/\binom n2\ \ge\ 1/3-\epsilon
$$
contains at least $cn^3$ four-sets on at most seven points.

For $d>0$ select $d$ points whose evaluations form a basis of the dual of the space of forms. Use the blocks joining them to $o$. No two selected points share such a block, since that would make their evaluations negatives of one another. For $d=0$ use any one block. More generally one needs a nonempty collection on which no nonconstant form is constant separately on every selected block. The number $\max(1,d)$ is minimal for this **selection condition**, since constancy on one block is only one linear equation on forms. No necessity is asserted for the density theorem.

For example, one may take any base of order prime to three, including the Fano system, and prescribe just one crossing table. For the affine system of order nine one may prescribe two blocks in independent directions through one point. The individual fibres need not themselves admit product descriptions.

## 2. A local rule for proportions

Use three probability vectors $a,b,c$ on $\{0,1,2\}$ satisfying, for all different $i,j,k$,
$$
                       a_i b_j=a_i c_k=b_j c_k .                  \tag{1}
$$
Either all three are uniform, or all are point masses whose labels are all equal or all distinct.

Indeed if one is a point mass, say $a_i=1$, any $b_j>0$ with $j\ne i$ forces $b_j=c_k=1$. If there is no such $j$, the analogous argument forces $c$ to be concentrated at $i$ as well. If no vector is a point mass and $a_k=0$, then for the other two labels $i,j$, both $b_i c_j$ and $b_j c_i$ vanish. The two supports each contain at least two labels, so they must both be $\{k,i\}$ or both be $\{k,j\}$. In the first case $a_j,b_k>0$ and $a_i,b_k>0$ would force both $c_i,c_j>0$, impossible. The other case is symmetric. Thus all entries are positive and equal by (1).

## 3. A balanced crossing cannot occur in a prescribed table

Here is the required three-part lemma. Suppose the ambient table is a product as in §1, with three **separately** labelled copies of its alphabet. Each copy is split into three classes of fractions $1/3+o(1)$ each. Suppose a partial table consists of rainbow cells (three different classes) and its shadow between **each ordered pair of different classes on different axes** tends to the constant $1/2$ in cut norm with full denominator $m^2$. Then the count cannot be $o(m^3)$ as $m\to\infty$.

We give the changes to [ternary quotient §§2–5](ternary-quotient.md) and [projective gap §§2–7](projective-gap.md). Use the same common raw, ternary and binary labels in the three copies after undoing their separate bijections. In the label selection include all nine class indicators, allowing the classes to be different on the copies. Nothing in that inverse or extraction requires equality of these tests. For any deterministic finite raw and ternary quotient and any three of its tags related by the table operation, write $a,b,c$ for the three class proportions at these tags on the respective axes. They satisfy (1). Indeed for given distinct $i,j,k$ each pair of tags determines the third, and counting the same retained cells by each pair gives half the corresponding product of class proportions times the common pair mass. This is [projective gap (5)](projective-gap.md), now with axis-specific tests. Every tag pair is allowed on distinct axes, so by §2 either all tags on all axes are pure or all are uniform.

If every such finite projection is uniform, then projective gap (6) holds separately on every axis. For clarity, the remaining argument there needs no identification of the three class functions. The deterministic binary tags of weight zero give projective gap (8) with three different functions already. For a fixed ordering each has mean $1/3$, and their common nonzero value is $1/3$ or $2/3$ by the Boolean period argument there. For two classes on one axis use a common third class on a second axis to identify their nonzero values. Summing to one excludes $2/3$, proving projective gap (7) for each axis. On the remaining Boolean group, positivity of the convolution semigroup for the three functions on the **output** axis gives disjoint sets where the respective smoothed values are at least $1/2$. By the shadow lower bound [projective gap (4)](projective-gap.md) on the first two axes, each such set contains almost all translates of the corresponding second-axis support by almost every first-axis support point. Each has mass at least $1/3$, hence exactly $1/3$, and equality gives the forbidden Boolean period subgroup as in §7 there. The application of (4) uses only that a retained pair has an ambient completion in the remaining class, and the same three-class inverse estimates with the output indicator. If there are no unbounded binary factors, (4) already contradicts uniformity directly.

Thus some finite raw and ternary quotient is pure. Its class functions $l_X,l_Y,l_Z$ satisfy
$$
                   l_X(p)+l_Y(q)+l_Z(p*q)=0
$$
by §2. By commutativity and the symmetry of the three roles the functions differ by constants. More explicitly, exchange any two arguments of a table triple. Their two labels can be arbitrary, so the difference of those two functions is constant. By idempotence the three constants after normalization at a common origin sum to zero. Consequently the functions are $l_i=l+c_i$ for one normalized ternary form $l$ and $c_X+c_Y+c_Z=0$. The form is nonconstant by balance. Pull it back to the product. As in ternary quotient §2, it is the sum of coordinate forms and can depend only on bounded factors, putting order three in the bounded list.

Choose a nonzero summand $\psi$ on one such factor with order at most $b$ and write $l(z,y)=\psi(z)+\lambda(y)$. The copies of the three functions agree with the actual class partitions on all but $o(m)$ letters on their respective axes by the limiting purity. Take the section $s$ through a block of this factor as in ternary quotient §5. For any ordering $(i_X,i_Y,i_Z)$ of the three different classes, the injections into the axes
$$
             y\longmapsto (s(i_j-c_j-\lambda(y)),y),
                         \qquad j=X,Y,Z,
$$
realize the whole table of the remaining product, since $\sum i_j=\sum c_j=0$. The three images lie almost entirely in the assigned classes. Testing the cut on the first two gives density $1/2+o(1)$ on that copy, of order at least $m/b$. The mixed tripartite gap of [mixed gap §1](mixed-gap.md) gives the contradiction. This proves the balanced crossing lemma.

## 4. Proof on the base

If the conclusion fails there is a sequence with density at least $1/3-o(1)$ and count $o(n^3)$. Apply [half cap §6](../half-cap.md), retaining only the triples with one vertex of each of the three stability classes. All three global class sizes are $n/3+o(n)$ and every shadow between different classes has cut distance $o(n^2)$ from half. Pass to limits for the class proportions within each fibre. Since $v$ is fixed, all these cut estimates are also $o(m^2)$.

Within a fibre any retained pair must be completed there. Comparing the counts on the three pairs of classes gives (1) with all three vectors equal to that fibre's proportions. For a base block and three distinct prescribed classes, a pair on two of its fibres must be completed on the third in the remaining class. Thus the same comparison gives (1) for the corresponding three fibre vectors. By §2 and the fact that every two different base points are on a block, the whole base is either pure or uniformly split.

In the uniform case apply §3 on any one prescribed block. In the pure case the limiting assignment of labels to the base has zero sum on every block by §2. It cannot be constant by global class balance. Subtract its value at $o$. Some prescribed block has three distinct labels by the selection condition. Its retained density tends to half by the shadow cut between the first two corresponding classes. The mixed tripartite gap gives a contradiction on that block of order $m=n/v$. This proves §1.

Only one prescribed block needs the balanced crossing lemma. The others may come from **any** family with a uniform strict tripartite half gap, including [mixed Latin](mixed-latin.md) under its assumptions. Alternatively any one block whose table has a uniform square bound at density $1/3-o(1)$ suffices for the uniform case, since the total density in that table tends to $6(1/3)^2/2=1/3$. The choice of prescribed blocks is fixed before the stability partition is known.

## 5. A version independent of the mixed comparison

[PROOF] In §1 replace all the prescribed tables by subfamilies of abelian group tables up to isotopy. The conclusion follows from [half cap §6](../half-cap.md) and [abelian steps §1](../abelian-steps.md) alone. Indeed in the uniform case the retained density above any prescribed block is $1/3+o(1)$ as computed in §4. In the pure case at least one of the chosen blocks has retained density $1/2+o(1)$. Both give the abelian count at density $1/4$ for large orders. Nontrivial steps give four distinct triples and the repetitions cost only $O(m^2)$. No quotient extraction on the fibre, limiting switch argument or palette theorem enters this version. In particular with the Fano base a single abelian table suffices, with the six other tables arbitrary and the internal triples arbitrary subject to linearity.

## 6. What happens when the selection condition fails

[REDUCTION, for the partial host class in §1] If the prescribed collection is empty, or there is a nonconstant form constant on every prescribed block, then the strict third gap on that class is **equivalent** to the unrestricted strict half gap for partial Latin tables. For nonempty collections the reduction applies both to the abelian prescription and to the Steiner product prescription with $b\ge3$ (the binary projective order seven is unrestricted). It does not construct any counterexample to the unrestricted gap.

One direction follows from half cap §6: a contrary sequence at one third gives an unrestricted contrary sequence at half. For the other, suppose there are partial Latin tables $E_j$ of orders $l\to\infty$ with density tending to half and with $o(l^3)$ four-sets. We use that their product with any fixed full Latin table of order $t$ still has vanishing normalized count. In each pivot the ordered marked rectangle count including repetitions multiplies by $t^3$, and the sum of those counts is comparable to the number of cells plus four-sets by [Latin lifts §1](latin-lifts.md).

If the prescription is empty, use fibres of size $3l$, partitioning each into three parts of size $l$. Use the three union parts as separate axes and take the product of $E_j$ with the table $A$ including its idempotent diagonal. This uses only internal triples and triples projecting to base blocks. It has density $1/3+o(1)$ in the one-set normalization and $o(n^3)$ configurations.

Otherwise let a nonconstant form on the base be constant on every prescribed block. Its three classes have equal size $t=v/3$. The blocks using all three classes give a full Latin table of order $t$, since each pair from different classes has a unique completion of the remaining class. Put $E_j$ times this table on the three union classes, with fibres of size $l$. This already gives density $1/3+o(1)$ on $n=vl$ vertices and count $o(n^3)$. It uses no prescribed block. Fill those blocks in the host as specified, without putting any of those extra cells in the retained set. The host remains linear since the new blocks lie in individual classes. For an abelian prescription use cyclic groups of order $l$.

For the product prescription, first pad $E_j$ by empty vertices to an order $m=3^a7^c$ with $m/l\to1$ and proceed with $m$ instead. Indeed for any fixed $\eta>0$ the residues of a finite initial list $c\log_3 7$ modulo one form a forward $\eta$-net by irrationality. Choose the next residue after $\log_3 l$ cyclically, then add a nonnegative integer $a$ for all large $l$. This gives $l\le m\le3^\eta l$. Sending $\eta$ to zero sufficiently slowly proves the assertion. Both filler factors are permitted, and the padding leaves the threshold and count unchanged asymptotically. This proves the equivalence. There is no assertion of completability to a full Steiner system in this reverse reduction.

[DATA] [Checker](check_sparse_fibres.py) tests (1) on 627,483 triples of probability vectors of common denominator at most ten, selects blocks for bases of orders $7,15,9,21,27,81$, and checks 548,208 shifted section identities. These are tests of the finite steps only.
## 7. Arbitrary bounded Latin factors on the balanced crossing

[PROOF, provisional, using histogram return and phase masks] The prescribed crossing products in §1 may in fact use **arbitrary Latin tables of orders bounded by $b$** together with unrestricted binary projective systems. This includes the balanced crossing in §3. The change is important because a nonconstant ternary quotient of a general Latin table may lack a section. For example the reduction of the cyclic group of order nine to order three has no subgroup of order three mapping onto the quotient.

We detail the inverse and the last restriction. On the bounded Latin factors use normalized loops and the abelian forms of [mixed Latin §2](mixed-latin.md), with conjugation of the appropriate lines when changing orientation. On binary projective factors of order at least seven use constants and centred functions, keeping order three in the bounded part. If $T_f(x,y)=f(B(x,y))$ has operator norm at least $\eta>0$ with $\|f\|_2\le1$, decompose into the orthogonal blocks from [mixed returns §2](../mixed-returns.md) and [binary inverse §3](binary-inverse.md). Input and output lists are orthogonal separately. On a winning block, factor off the product of the character lines on the bounded side and call the remaining function $f_*$. On the two copies of $f_*$, use the averaged pullback that forms the kernel of $T_{f_*}T_{f_*}^*$ by averaging the middle vertex. Its squared output norm is at least $\eta^4$.

* On the bounded complement positions the local estimate of mixed returns §2 and the dimension estimate give an upper bound $(1-c/2)^r$ with $r$ the number of such positions, ignoring all the binary contractions. Thus $r$ is bounded.
* Conversely ignore the bounded contractions. The binary estimates (4)–(5) give bounded reciprocal weight on the centred binary positions. In binary inverse §4 retain the bounded complement positions in the prefix throughout. For clarity, the averaging contraction on the bounded positions need not be self-adjoint. Drop those factors at the outset by using their norm at most one. Apply the estimate on $M_S(1-P_R)$ only on the binary positions to infer $\|P_R(f_*\otimes\bar f_*)\|_2\ge\eta^2/2$. Fourier inversion on the binary tail then gives the same positive correlation with a bounded-prefix function times one binary sign. Its coefficient function lies in the prescribed bounded complement spaces by linearity, so the leakage estimate in the last paragraph of binary inverse §4 applies unchanged.

Thus the inverse gives one product form on the bounded coordinates, boundedly many raw coordinates of bounded individual order, and a binary sign of bounded reciprocal weight. The same holds in every orientation. Use the selection of [projective gap §2](projective-gap.md) with all three sets of class indicators and their products with earlier cylinders on their axes. Deterministic labels now consist of all named raw positions and all selected bounded-side product forms. Every finite level is a genuine uniform quotient: keep the raw positions literally, divide their contributions out of the selected forms and take the joint finite abelian image on the remaining bounded positions as in [mixed Latin §4](mixed-latin.md). Relations and connecting maps can be stabilized on subsequences. The three roles of each form are included on all axes. There is no need to assert that this image splits inside the factors.

The binary signs and corrections in projective gap §§2–3 are supported on the separate binary coordinates. In particular removing finite named raw dependencies of the binary signs has no dependence on the bounded-side forms. The deterministic label space is now an inverse limit of finite Latin quotients with the uniform laws, still having pairwise independent tags and deterministic completion in each direction. The corrections and Boolean convolution law in projective gap (2)–(3) are unchanged. The ambient inequality (4) there follows by the three oriented inverse estimates just derived, without symmetry of the bounded operation. The retained measure rule (1) here holds on every deterministic finite quotient by the same count as §3. The argument there from uniformity through the Boolean contradiction needs only deterministic completion, measure preservation and the independent binary correction law, not commutativity on the deterministic part.

It follows that a finite projection is pure. By global class balance choose a first tag and a second tag of two different stability classes. Their completion has the remaining class by (1). The three actual fibres give a Latin subsquare of fixed positive relative order on which the retained density tends to half, using the shadow cut and the vanishing disagreement on each of the fixed fibres. This contradicts [phase masks §§4–5](phase-masks.md) applied to that subsquare. One may use the finite completion in [histogram compression §6](../histogram-compression.md) for the same relative gap. The relative-order bound here can be sequence dependent, since the assumed contrary sequence already has a vanishing density deficit and normalized count. This finishes the balanced case. The pure-base case uses [histogram return §1](histogram-return.md) on the full selected crossing table.

Consequently §§1 and 6 give the same criterion and converse reduction for these more general prescriptions, with no need for the group case of §5 in the positive direction. The abelian-only proof of §5 remains independent of all histogram claims.

## 8. Arbitrary finite groups on the prescribed crossings

[PROOF, provisional, using the combined result in [averaged flips §4](averaged-flips.md)] Each prescribed crossing in §1 can independently be an isotope of a subfamily of a multiplication table of **any finite group**, or a table of the mixed type in §7. This includes the case where the balanced crossing has an arbitrary finite group. In particular at the Fano base a single group crossing suffices. The common density and count constants are independent of the groups.

Here is a separate rigidity lemma. It uses no small-count hypothesis. In the balanced setup of §3 let the host have $z=xy$ on a finite group $L$. Suppose the retained triples are rainbow and have the indicated half cuts between each two different labels on different axes. Then, up to $o(|L|)$ disagreements per axis, the labels come from a **common onto homomorphism to the additive group of order three**, followed separately by permutations of that group. The resulting labels have zero sum at each triple. Thus the original group must have this quotient for all sufficiently late terms of any such sequence.

Write $X_i,Y_j,Z_k$ for the three sets of labels on the axes, indexed by $\mathbb F_3$. For large orders they each have density $1/3+o(1)$. Choose a nontrivial unitary irreducible representation $\pi$ for which
$$
                  \|\mathbb E_z 1_{Z_2}(z)\pi(z)\|_{\rm op}
                             \ge c_0>0 .                           \tag{2}
$$
In fact
$$
  \mathbb E_{x,y}1_{X_0}(x)1_{Y_1}(y)
                         (1_{Z_2}(xy)-\Pr(Z_2))
                    \ge 1/18-1/27-o(1).
$$
The retained cells supply the first term. The operator with kernel $1_{Z_2}(xy)-\Pr(Z_2)$ has norm at least the displayed correlation. Invert the row argument to obtain the average of right translations $h(t)\mapsto h(tz)$ with this centered coefficient. Decompose the right translations into irreducibles. The trivial component vanishes, proving (2), say with $c_0=1/100$. Matrix coefficient orthogonality bounds the squared Hilbert–Schmidt norm of the mean in (2) by $1/\dim\pi$, so the degree is bounded absolutely.

Put $A_i=\mathbb E_{X_i}\pi(x), B_j=\mathbb E_{Y_j}\pi(y), C_k=\mathbb E_{Z_k}\pi(z)$ using conditional means. Then for each ordered triple of distinct indices,
$$
                     A_i B_j=C_k+o(1),\qquad
                     A_i^* C_k=B_j+o(1).                          \tag{3}
$$
Indeed evaluate the sum of $\pi(z)$ over the retained cells of those labels twice. On the first two axes use $\pi(x)\pi(y)$ and the half cut entrywise, with bounded degree. On the first and third axes use $\pi(z)$ and the corresponding half cut. Both main prefactors tend to $1/18$. The set of retained cells is exactly the same in both computations by the rainbow rule. For the second identity sum $\pi(y)=\pi(x)^*\pi(z)$ instead. The adjoint must be on the left in this identity. All error estimates also hold in Hilbert–Schmidt norm.

Since the $A_i$ are contractions, (3) gives $\|B_j\|_{\rm HS}=\|C_k\|_{\rm HS}+o(1)$ whenever $j\ne k$. The bipartite graph of these incidences is connected, so the six norms agree up to $o(1)$ and are bounded below by (2). Also $\sum B_j,\sum C_k=o(1)$ by balance and nontriviality. In particular the $C_k$ are pairwise separated by a fixed positive distance: the squared distance between any two is three times the common squared norm up to $o(1)$ by expanding the squared norm of their sum.

For each $x$ of label $i$, except on a total of $o(|L|)$ rows, we have simultaneously
$$
                  \pi(x)B_j=C_{-i-j}+o(1)\qquad(j\in\mathbb F_3). \tag{4}
$$
For $j\ne i$ the mean squared error over $X_i$ tends to zero by unitarity, the equality of norms and the first equation of (3). For $j=i$ subtract the other two from the two zero sums. Take a single tolerance tending to zero sufficiently slowly. Denote the good rows by $D$ and their original labels by $l(x)$.

For **every** $g\in L$ choose $x,gx\in D$, possible since $|D|>|L|/2$. Apply (4) twice. This gives
$$
              \pi(g)C_k=C_{k+l(x)-l(gx)}+o(1)
                                  \quad\text{for all }k.
$$
The error is uniform in $g$ and in the choice of the good pair. Separation makes the shift $l(gx)-l(x)$ unique for each $g$. Call it $\chi(g)$. Comparing $\pi(g)\pi(h)$ with $\pi(gh)$ on the three matrices and using unitarity and separation shows $\chi(gh)=\chi(g)+\chi(h)$ **exactly** at all sufficiently large orders, simultaneously for all $g,h$. On $D$ the difference $l(x)-\chi(x)$ is constant. Balance implies surjectivity. This argument requires neither compact group limits nor a quantitative stability theorem for approximate homomorphisms.

Now pass to limits of the three class proportions within the three fibres of $\chi$ on each axis. The first-axis fibres are pure. Every pair of quotient labels determines the third. The same three half-cut counts as in §3 give (1) of §2 on every triple of compatible fibres. Hence all fibres on the other two axes are pure as well. Balance makes each assignment a permutation and (1) makes the three labels sum to zero. This proves the rigidity lemma, with the usual subsequence argument if the permutations varied.

Choose a first-axis and a second-axis fibre with different pure labels. Their product fibre has the remaining label. The three cosets give a Latin subsquare isotopic to the multiplication table of $\ker\chi$ by writing the first two letters as $x_0 h,k y_0$, so the output is $x_0 hk y_0$. The half cut gives retained density $1/2+o(1)$ there. Its order is $|L|/3$. The combined result of averaged flips §4 contradicts subcubic count on the prescribed block. This disposes of the balanced case. The pure-base case uses that result on the whole group table and the block selection of §4. Since the number of selected blocks is fixed we may pass to subsequences for their two possible host classes. The proof does not give a strict third gap on arbitrary Steiner systems or on arbitrary crossing tables.


The independently developed [group gap §§4–5](../group-gap.md) also obtains this rigidity. It averages (3) and its third analogue against ternary phases to force degree one. The argument using translations of the three conditional matrices here gives a different last step.

## 9. A group times a second table in the same crossing

[PROOF, provisional] Let $G$ be any finite group and $T$ any full Latin table in a family satisfying the uniform square bound separately at each pivot. This means that every positive fixed density gives a uniform positive probability of four hits in that convention, allowing repetitions. Then $G\times T$ has the strict tripartite half gap, with the three orientations available. For the balanced crossing also suppose the following single-vertex property in one ordering $B_T(p,q)=r$.

* For every $\eta>0$ there is $M<\infty$ such that if $|h|\le1$ and the scalar kernel $h(B_T(p,q))$ has operator norm at least $\eta$, there is a uniform Latin quotient of $T$ of order at most $M$ with $|\mathbb E[h\mid r\text{ in one specified output fibre}]|\ge1/M$.

Here a uniform Latin quotient means separate vertex maps with equal-size fibres and deterministic completion according to the quotient Latin table in each direction. The trivial quotient is allowed. Under this additional assumption, in §1 each prescribed crossing may be an isotope of a subfamily of $G\times T$. One example for $T$ is an arbitrary product of Latin factors of bounded order for which the uniform square property is known, including factors covered in all three orientations by [cyclic subsquares §1](cyclic-subsquares.md). For those products the single-vertex property follows from [mixed Latin §§2–3](mixed-latin.md), independently of any hypothesis (P). A large scalar norm gives a projection of norm at least $\eta$ on a product of one-dimensional character lines outside a bounded number of raw coordinates, with arbitrary functions on the raw list. The raw list together with the joint product character is a uniform bounded quotient containing that projection. The character order is bounded by the least common multiple of the bounded local orders of the images. The quotient uses the full joint image, with the raw coordinates removed from the product character. Therefore the conditional mean has norm at least $\eta$ and some fibre has the required mean.

**Tripartite step.** For a contrary sequence with subcubic count, first fix a random rectangle of $G$ in each respective orientation. The intersection of the four corresponding sets on $T$ has mean density tending to zero. Otherwise a positive fraction of the $G$ rectangles has a positive intersection density and the uniform square bound on this intersection gives a contradiction. Equivalently, on average over a single uniform cell of $T$, the induced marking on $G$ has vanishing four-hit probability in all three orientations. This contradicts the strict group gap at density $1/2-o(1)$: there is a positive fraction of sections above a fixed threshold strictly between the group threshold and $1/2$. For bounded group order use the positive probability of repeated rectangles in any such section. This step uses no quotient property.

**Finding a quotient for the balanced step.** Work in the ordered product $(x,p),(y,q),(xy,B_T(p,q))$. Let $h(z,r)$ be the third-axis class-two indicator centered by its global mean. As in §8, the product kernel built from $h$ has norm at least $1/100$ for large orders. Invert the group row variable only and decompose right translations on the group. Some irreducible $\pi$ gives a block of at least that norm, with matrix kernel on $T$
$$
                C(B_T(p,q)),\qquad C(r)=\mathbb E_z h(z,r)\pi(z).
$$
The degree $d$ is at most $10^4$, since each matrix has operator norm at most $d^{-1/2}$ by orthogonality and scalar domination bounds the block norm by this number. Some scalar entry kernel has norm at least $1/(100d)$ by the triangle inequality on components and Cauchy. Apply the single-vertex property to that entry. We obtain a bounded quotient $Q$ of $T$ and an output fibre on which the average matrix $C$ has norm bounded below. Pass to subsequences fixing the quotient table, the output tag and the limiting three class proportions in every quotient fibre of the product (retaining no group tag yet).

**Dichotomy on the quotient.** Every compatible triple of quotient tags satisfies (1) of §2 on its class proportions. This follows by the three shadow counts, since every two quotient fibres on two axes have all completions in the indicated third fibre and all pair masses are equal. As in §3 the proportions are either all pure or all uniform. In the pure case there is a rainbow triple of quotient tags. Its table is the full product of $G$ and the subsquare of $T$ on those three fibres. On that subsquare each fixed-density four-hit probability is bounded below, since the mark has a fixed positive density even in the full $T$ when extended by zero, and uniform rectangles wholly inside correspond to the ordinary subsquare samples with the ratio of cubed orders. The pure tags give half density by the shadow cut. The tripartite step rules this out.

In the uniform case $\pi$ is nontrivial, since otherwise the chosen output average would tend to zero. Fix any compatible triple of tags using that output. Define $A_i,B_j,C_k$ as in §8 by averaging $\pi$ on the **group coordinate**, conditioned also on the corresponding fixed $T$ tag. Again $C_2$ has norm bounded below. The matrices obey exactly the asymptotic equations (3) on this triple. The cut tests use just the group representation entries times individual class and tag indicators, and the prefactors now include the common quotient pair mass. The zero sums hold since an unconditioned group coordinate inside any given tag is uniform. Thus (4) holds on almost all rows $(x,p)$ of the chosen row tag, with $i$ the label there. For each $g\in G$ select a good pair $(x,p),(gx,p)$ there. The separation argument gives the same homomorphism $\chi:G\to\mathbb F_3$ for all such choices. To compare two good rows $(x,p),(x',p')$ with potentially different outside letters, (4) still gives the identical shift test on $C_k$ with $g=x'x^{-1}$, so the difference of their labels is $\chi(g)$. Hence the row tag splits into three pure fibres on adding $\chi$, and balance in that tag forces surjectivity.

Refine the finite quotient to $\mathbb F_3\times Q$ using $\chi$ on the group coordinates. One pure fibre suffices to force purity everywhere by §2. A rainbow triple now gives the product of a coset copy of $\ker\chi$ and a fixed-relative-order subsquare of $T$. The tripartite step again contradicts the half density. This proves the balanced step and the claimed extension by §4.

The two assumptions on $T$ have different uses. For example, the inverse for arbitrary bounded-order Latin products supplies the single-vertex property, but a fixed-palette theorem on $T$ alone cannot replace the intersection count in the tripartite step.


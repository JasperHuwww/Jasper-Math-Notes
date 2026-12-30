# Finite palettes on nilpotent multiplication tables

[PROOF, provisional hand proof using a published partition theorem] This is a finite colouring result. It gives cubic counts at arbitrary fixed nilpotency class, with no bound on exponent, rank or order. It does not assert the density version of [product steps (2)](product-steps.md) for all these groups. The common notation is $L(x,y)=yx^{-1}$. The three parts are disjoint.

## 1. Statement

Fix a nilpotency class bound $c\ge1$, palette size $q$ and an integer $k\ge4$. For every sufficiently large finite nilpotent group $G$ of class at most $c$ and order $n$, any $q$-colouring of all but at most $\eta n^2$ cells has one colour giving all the following, for some $\eta>0$ depending only on the fixed parameters.

* For each $4\le h\le k$, there are $\Omega(n^3)$ distinct sets of $h$ cells on at most $h+3$ vertices.
* For each $2\le h\le k$ there are $\Omega(n^3)$ distinct sets of $h$ cells on at most $4\lceil\sqrt h\rceil-1$ vertices.
* For each $h\ge2$ and $l\ge0$ with $h+l\le k$ and $4\lceil\sqrt h\rceil-1+3l\le h+l+3$, there are $\Omega(n^{3+2l})$ distinct sets of $h+l$ cells on at most $h+l+3$ vertices. For large fixed sizes $k$ this allows the exponent $2k/3-O(\sqrt k)$, e.g. by taking $l=\lfloor(k+4-4\lceil\sqrt k\rceil)/3\rfloor$ and $h=k-l$.

The small-span count and the last extension resemble [the approximate commuting argument](commuting.tex). Here the group itself may be highly noncommutative. The use of a large abelian subgroup occurs **after** forcing a finite monochromatic family of words that includes a prescribed random element.

## 2. Simultaneous random word evaluations

For $d$ formal generators let $\mathcal W$ be any finite list of pairs $(U,V)$ of words, including the pair of identities. If $x,y,g_1,\ldots,g_d$ are independent uniform elements of $G$, then
$$
 \Pr\big\{(xU(g),yV(g))\text{ for }(U,V)\in\mathcal W
                         \text{ all have the same colour}\big\}
                           \ge \tau(c,q,\mathcal W)>0.             \tag{1}
$$
First take a full colouring. Use [Bergelson–Leibman, Topological multiple recurrence for polynomial configurations in nilpotent groups, Theorem 0.22, p. 5](https://people.math.osu.edu/bergelson.1/NilGPHJ.pdf#page=5). The relevant statement is that in any fixed infinite nilpotent group, for a finite set of words in $m$ generators, prescribed linear orders on the index set and a fixed number of colours, a sufficiently long list of increments for each generator permits a common nonempty index subset such that all the resulting word values have a monochromatic common left translate. Only existence of one such translate will be used.

To make this uniform in our finite groups, take $\Gamma$ free nilpotent of class at most $c$ on the countably many symbols $z_{ij}$ for $1\le i\le d,j\ge1$. It can be defined as the ordinary free group modulo the $(c+1)$st lower central subgroup. Thus it is infinite by its abelian quotient and arbitrary substitutions into $G$ extend to homomorphisms. Use the fixed group $\Gamma\times\Gamma$, $m=2d$, all orders increasing, and increments $(z_{ij},1)$ for the first $d$ sequences and $(1,z_{ij})$ for the last $d$. Take the word corresponding to $(U,V)$ to be $U$ on the first $d$ generators followed by $V$ on the other $d$. The theorem supplies a fixed $N$. Put $z_{i,I}=\prod_{j\in I}^{\uparrow} z_{ij}$. For every colouring of $\Gamma^2$, some nonempty $I\subseteq [N]$ and $w\in\Gamma^2$ give one colour on
$$
                 w\big(U(z_{\cdot,I}), V(z_{\cdot,I})\big)
                           \quad ((U,V)\in\mathcal W).
$$
A finite set $P$ of translators $w$ suffices for **all** the colourings. These conditions are open cylinder conditions covering the compact product of the finite colour sets. Equivalently a failure gives a sequence avoiding every initial list of translators and a pointwise convergent subsequence, contradicting the theorem.

Sample a homomorphism $\phi:\Gamma\to G$ by independent uniform images of the generators occurring in the lists and the translators, filling in the rest arbitrarily. Pull the given colouring back by
$(u,v)\mapsto(x_0\phi(u),y_0\phi(v))$ with fresh independent uniform $x_0,y_0$. For fixed $w,I$, the tuple
$$
    \big(x_0\phi(w_1),y_0\phi(w_2),
                          \phi(z_{1,I}),\ldots,\phi(z_{d,I})\big)
$$
has exactly the independent uniform law: $I$ is nonempty, products for different generators use disjoint lists, and the fresh translations absorb all dependences on $w$. The union bound gives (1) with $\tau=1/(|P|(2^N-1))$. One must fix the translator and index set when identifying this law, before taking the union bound.

For holes extend the colouring arbitrarily. Each sampled cell individually is uniform on $G^2$. Thus the probability cost is at most $|\mathcal W|\eta$, even when the words overlap. We can retain probability at least $3\tau/4$ of a monochromatic evaluation entirely in the original cells.

## 3. Short words in a large abelian subgroup containing a specified letter

Given $s\ge2,c\ge1$, there exist $d,R$ such that for every tuple of $d$ distinct nonidentity elements $g_1,\ldots,g_d$ in a group of class at most $c$, there are distinct elements $p_0,\ldots,p_{s-1}$ represented by words of length at most $R$ in the tuple and its inverses, with $p_0=1$, $p_1=g_1$, commuting pairwise, and
$$
  |P_t P_t|\le 2t-1\quad (1\le t\le s),\qquad
                   P_t=\{p_0,\ldots,p_{t-1}\}.                    \tag{2}
$$
In addition the list begins with the powers of $g_1$ until it finishes or exhausts that cyclic subgroup. In the latter case the rest comes in successive disjoint cosets of that subgroup in the same cyclic order, allowing an incomplete final coset.

Here is a size argument to avoid estimates for general finite-group abelian subgroups. In any group $D$ of class at most $c$ with an element $a$ whose centralizer has finite order $b$, one has $|D|\le b^c$. In the upper central series $Z_0=1,\ldots,Z_c=D$, the conjugates of $a$ by $Z_j$ lie in $a Z_{j-1}$ and each fibre has size at most $b$. Thus $|Z_j|\le b|Z_{j-1}|$, proving the claim also when testing an infinite ambient group. For example $d>s^{c^{s+1}}$ suffices. Apply the bound inside the subgroup generated by the tuple, first centralizing $g_1$, then centralizing one new element at a time in the previous common centralizer, chosen outside the current abelian subgroup if its size is still below $s$. Through $s$ steps the common centralizer remains of size greater than $s$. We obtain an abelian subgroup of order at least $s$ containing $g_1$, within the generated group.

In that abelian subgroup start with $1,g_1,g_1^2,\ldots$. Whenever the current list exhausts a subgroup $A$ of order $a<s$, take $u$ outside it and concatenate the lists for $A,uA,u^2A,\ldots$ in the old order until reaching the desired length or exhausting the larger subgroup. Cosets are disjoint until the first return. For an initial segment of length $t=ba+r$ with $0\le r<a$, when $r=0$ the product set has size at most $(2b-1)a$. For $r>0$ the products using at least one full block are in at most $2b$ cosets, and the products within the incomplete block use at most $2r-1$ points by induction. This proves (2). Wraparound can only reduce the bound.

For uniform word length, suppose success were impossible for bounds tending to infinity. Pass to a diagonal subsequence on which every equality of two fixed words eventually has a constant truth value. The eventual identity words form a normal subgroup of the free group on $d$ symbols. The quotient has class at most $c$ since the defining commutator identities persist, and its generators are still distinct nonidentity elements. The preceding argument there supplies a finite list of words. The equalities and inequalities of these words, their products and the prescribed coset pattern are all finite tests. For the initial powers it suffices to check coincidences up to exponent $s$, and any incomplete last coset uses only a bounded prefix. All these conditions therefore hold eventually along the sequence, a contradiction. This compactness step estimates no effective length.

## 4. Recovering three free parameters

Choose $s\ge\max(2,\lceil k/2\rceil,\lceil\sqrt k\rceil)$ and take all pairs of words of length at most $R$ from §3, enlarging $R$ to at least one. With probability $1-O_d(1/n)$ the independent $g_i$ are distinct nonidentity elements. Intersect with the event from §2 and pigeonhole the colour. Some colour has probability at least $\tau/(2q)$ of success, including the distinctness requirements. This fixes the colour for **all** subsequent tests. It has density at least $\tau/(2q)$ by the identity-word position. Since $x,y,g_1$ are independent uniform, there are $\gg n^3$ distinct triples $(x,y,g_1)$ admitting the entire monochromatic array. Use just one completion of each triple.

For the compact sets use rows $x p_i^{-1}$ and columns $y p_j$ for $0\le i,j<t=\lceil\sqrt h\rceil$. The entries are $y p_j p_i x^{-1}$. By (2) there are at most $2t-1$ distinct entries. Take any $h$ cells including $(x,y)$ and $(x,y g_1)$. Their ordered positions recover $x,y,g_1$ with at most $h(h-1)$ choices from the unordered set. Thus the cubic count persists even though the other generators and the chosen words need not be recoverable.

For the $h+3$ bound take the same first two rows and $t=\lceil h/2\rceil$ columns. In each complete coset the two rows together give as many entries as columns. In an incomplete last coset they give one extra entry. For even $h$ this gives at most $2+t+(t+1)=h+3$ points. For odd $h$ remove the second-row cell of the last column. In the incomplete case it carried the unique extra entry. In the complete case the count was already at most $2+2t=h+3$. The two designated first-row cells remain. This proves the first assertion. At $h=4$ the repeated entries at the two off-diagonal positions give the usual matched box.

Finally add $l$ arbitrary further distinct cells of the chosen colour to each compact $h$-set, using the density lower bound. This costs at most $3l$ more vertices, gives $\gg n^{2l}$ options per compact set, and duplicates each final set at most $\binom{h+l}{h}$ times. No connectedness claim is made for this final augmentation.

## 5. Range

The same counting conclusions apply to any bounded-index nilpotent subgroup of bounded class in a larger group table by restricting both inputs to suitably chosen left cosets. For a Steiner link with an almost complete projected table of this kind and group order comparable to $n$, the lifting of [product steps §6](product-steps.md) applies with $h$ blocks. On $\Omega(n^{t-2})$ such links pick one common colour by pigeonholing the link colours. The exponents in §1 increase by $t-2$ with the point bound $(r-t)h+t+1$ for $h$ blocks. This requires nearly complete coverage of the relevant table on each such link, in contrast to the arbitrary fixed positive density allowed in product steps.

The partition input is topological. We do not use a measurable IP recurrence assertion for a group of transformations generated by arbitrarily many independent increments. In particular closure under all constant conjugations in a finitely generated group of polynomial expressions, as in [Zorin-Kranich, §4 and Theorem 5.32](https://arxiv.org/pdf/1206.0287), would need separate verification. The bound for a punctured colouring in (1) is only the finite union bound displayed there.

## 6. Finite tests and a product consequence

[DATA] [check_nilpotent_palettes.py](check_nilpotent_palettes.py), seed 1157765, used eight groups including quaternion, dihedral and unitriangular examples. It checked the centralizer bound on 146 nonidentity elements, 2,196 initial segments, 3,954 two-row selections (3,064 spanning more than one cyclic coset), and 2,050 compact arrays. In the odd case the last removed position carried an extra entry in 1,368 tests. On the quaternion group the distribution test used 786,432 samples with a translator depending on all four increments and each of the three nonempty index choices. These are finite checks of the structural steps. They do not prove the partition theorem or the compactness bounds.

At size four [product steps §7](product-steps.md) transfers the palette bound to a setwise factorization with one additional subgroup satisfying the uniform density bound. In particular a semidirect product with a product of simple groups on the other side qualifies even without an index bound.


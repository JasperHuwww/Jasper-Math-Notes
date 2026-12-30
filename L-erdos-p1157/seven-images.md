# Single-pivot square supersaturation under bounded-index abelianization

[PROOF mod LIT, provisional hand proof] The statement concerns an arbitrary family $\mathcal G$ of finite groups satisfying
$$
       \forall j\ge1,\qquad
       B(j)=\sup_{G\in\mathcal G,\,[G:H]\le j}|H/H'|<\infty.      \tag{1}
$$
This is the uniform FAb condition of [small images](small-images.md). No restriction on recurring finite quotients beyond (1) is imposed.

## 1. Statement

There are $c,\epsilon>0$ depending only on the bounds (1) such that in every sufficiently large $G\in\mathcal G$, in **any one prescribed orientation**, the following hold.

* Any two-colouring of the multiplication table gives at least $c|G|^3$ monochromatic matched rectangles.
* Any mark of density at least $1/2-\epsilon$ gives at least $c|G|^3$ matched rectangles entirely in that mark.

These count distinct unordered four-cell sets on at most seven points. The proof uses [local flips §5](local-flips.md) and [quotient vectors §4](quotient-vectors.md), including the spectral input from [group crossing](ramsey/group-crossing.md). The group-theoretic result needed here is that the simultaneous image through degree **seven** has a bounded-index subgroup which is a quotient of a direct product of groups of bounded order. This implies the all-densities input on the simultaneous image by [product steps §§2–3](ramsey/product-steps.md). It does not assert such an all-densities input on $G$.

## 2. A small projective image lemma

Let $P$ be a finite perfect group acting irreducibly and unitarily on $\mathbb C^d$, $1\le d\le7$. Its image in $PU(d)$ is a direct product of finite perfect groups each with a soluble normal subgroup and nonabelian simple quotient. The empty product is allowed.

Write $B$ for this projective image, and $P_0$ for the image in $U(d)$. If $B$ is trivial there is nothing to prove. Choose a minimal nontrivial normal subgroup $A$ of $B$. We use the elementary structure of finite minimal normal subgroups as products of isomorphic simple groups. Indeed, take the conjugates under the ambient group of a minimal nontrivial normal subgroup of $A$ and select successively those not contained in the product so far. Each intersects the previous product trivially by minimality and centralizes it. The resulting product equals $A$ by normality, and the factors are simple since the other factors centralize them.

**Several isotypic components.** The isotypic components for the inverse image $\widetilde A$ in $P_0$ are permuted transitively by $P_0$, since their sum on each orbit is invariant. If there is more than one, there are at least five, since $P_0$ is perfect and $S_4$ is soluble. Hence all components are one-dimensional. The kernel of the permutation representation is diagonal and abelian, and the permutation image lies in $A_7$ by perfectness. It has at most one nonabelian composition factor since $|A_7|=2520<60^2$, using the minimum order 60 for a nonabelian finite simple group verified in §5. Thus $B$ has exactly one such factor. Any nontrivial perfect finite group with this property has the required form, by taking a maximal proper normal subgroup. Its quotient is nonabelian simple and the kernel is soluble.

In the rest the restriction is isotypic, consisting of a degree-$e$ irreducible repeated $l=d/e$ times, and $e\ge2$ because $A$ is projectively nontrivial.

**An abelian minimal normal subgroup.** Now $A$ is elementary abelian of prime exponent $p$. Commuting its lifts produces a well-defined alternating bicharacter into the scalar $p$th roots of unity. The radical is trivial, since any lift of a radical element is central in $\widetilde A$ and hence scalar on the isotypic restriction. Thus $|A|=p^{2r}$ and $e=p^r$. Indeed on the irreducible summand the character vanishes off the scalar preimage of the identity, by conjugating by a lift with nontrivial commutator. Character orthogonality then gives $e^2=|A|$.

Conjugation on $A$ gives a perfect image in $\operatorname{Sp}_{2r}(p)$. It cannot be trivial, since a central $A$ would have lifts commuting with $P_0$ up to scalar, and each resulting scalar character of $P_0$ is trivial. The cases $e=2,3$ are impossible since $\operatorname{SL}_2(2),\operatorname{SL}_2(3)$ are soluble. For the latter use the action on the four projective points with scalar kernel. The remaining possibilities $e=4,5,7$ all give $l=1$. The kernel of this conjugation action in $B$ is exactly $A$. In fact any lift in the centralizer commutes up to a character on $A$ with its lifts. By nondegeneracy that character is realized by conjugation by an element of $\widetilde A$. Removing it leaves an operator commuting with the irreducible restriction, hence scalar. The orders of the three symplectic groups are $720,120,336$ respectively, by counting symplectic bases. For the first this is $15\cdot8\cdot3\cdot2$, and the other two give $p(p^2-1)$. Again at most one nonabelian composition factor is possible.

**A nonabelian minimal normal subgroup.** Write $A=S^k$ for a nonabelian simple $S$. The preimages of distinct factors commute, since the scalar commutators would give characters on the perfect factors. Their irreducible tensor factors each have dimension at least two by faithfulness of the projective action of each factor. More explicitly the product of those preimages maps onto $\widetilde A$ by multiplication, so pull the irreducible representation back to the product. A one-dimensional tensor factor would give only scalars on its simple factor. Thus $2^k\le e\le7$. Since $B$ is perfect it cannot permute these at most two factors nontrivially. Minimality implies $k=1$.

Here we invoke the Schreier theorem, a consequence of the classification of finite simple groups, in the form [S. D. Smith, Theorem 1.5.1, p. 23](https://homepages.math.uic.edu/~smiths/book.pdf#page=35). The image of $B$ in $\operatorname{Out}(S)$ is trivial by perfectness. Hence
$$
                         B=S\times C_B(S).
$$
Indeed every action can be corrected by an inner one and the intersection is the trivial centre of $S$. The centralizer is perfect. Its lifts centralize $\widetilde A$ exactly, since a scalar commutator descends to a character on $S$. In the tensor product of the irreducible and multiplicity spaces they therefore act on the latter alone. This embeds the centralizer projectively in degree $l<d$, irreducibly since the two subgroups generate $B$. The inverse image of that finite projective group in $SU(l)$ is finite and its terminal derived group is perfect and still maps onto the centralizer. It acts irreducibly, since passing to the same projective image does not change invariant subspaces. Induction on $d$ now proves the lemma.

## 3. Combining all the images

Let $Q$ be the simultaneous image of the representations of $G$ of degrees at most seven, allowing the linear ones. Every individual image has order at most a fixed $M$ by [independent groups §2](independent-groups.md). For that bound take a small ball about identity in the unitary image. Its elements generate an abelian subgroup of bounded index by the commutator-distance argument there. The preimage has abelianization bounded by (1).

Every fixed derived subgroup $G^{(a)}$ has bounded index. If the current index is at most $j$ the next one is at most $jB(j)$. Thus $H=G^{(M)}$ has bounded index, and its image in each individual representation is perfect, since each proper derived step decreases order. We make **no** assertion that $H$ itself is perfect.

Restrict all representations to $H$ and take all irreducible constituents. For each constituent apply §2 to its perfect image and use every resulting projective factor. This is a list of surjections
$$
          H\longrightarrow P_i\longrightarrow S_i,
$$
where $P_i$ is perfect of order at most $M$, $S_i$ is nonabelian simple and the second kernel is soluble. The intersection of the first kernels consists of elements acting as scalars on each constituent. Its image in $Q$ is therefore central in the image of $H$.

Group these maps according to the **kernel** $N$ of the composite onto $S_i$, as subgroups of $H$. For one such kernel the joint image $B_N$ has bounded order. Indeed $N$ has bounded index in $G$, and $N^{(M)}$ is in every first kernel of the group, since each image of $N$ is soluble of order at most $M$. The index of $N^{(M)}$ in $G$ is uniformly bounded by (1). Also $B_N$ maps onto $H/N$ with soluble kernel, as the image of $N$ embeds in the product of those soluble kernels.

Take a fixed further derived step $K=H^{(a)}$ with $a$ at least the common bound on $|B_N|$. All images $C_N$ of $K$ in $B_N$ are perfect. Each maps onto $H/N$, still with soluble kernel. This is its unique simple quotient up to isomorphism of quotient maps, since any such quotient is nonabelian and kills the soluble kernel. Distinct kernels $N_1,N_2$ give distinct simple quotient kernels even on $K$. Indeed their joint simple image on $H$ is the full product by the two-factor subdirect product lemma. Passing to any derived step preserves this full product.

Consequently $K$ maps onto $\prod_N C_N$. Induct on the factors. If the next factor does not split off in the joint image, it and the preceding direct product have a common nontrivial quotient. This follows by quotienting each side by the subgroup embedded with trivial other coordinate, since the subdirect relation then becomes the graph of an isomorphism. Take a simple quotient of that common quotient. As the groups are perfect it is nonabelian, so the map from the earlier product factors through a single factor, by commutation of the images. This contradicts the preceding paragraph.

## 4. Central kernels and the density conclusion

Write $E$ for the image of $K$ in $Q$. We have shown that $E$ is a central extension of the direct product in §3. The projection is well-defined on $E$ because its defining projective maps factor through the original representation images. Write $Z$ for its central kernel. For each $N$ let $E_N$ be the preimage in $E$ of the individual factor $C_N$ embedded with all other coordinates trivial.

Then $E_N=Z E_N'$ since $C_N$ is perfect, so $E_N'$ is perfect too. Distinct $E_N,E_L$ commute since their commutators are central and hence give homomorphisms to $Z$ in each variable, trivial on both $Z$ and the derived subgroup. Thus $E'$ is a quotient of $\prod_N E_N'$, including the case of an empty product.

Each $E_N'$ has bounded order. To see the elementary central bound, let $D$ be perfect and $Z_0$ central of index $b$. For coset representatives $t_u$, the map
$$
                x\mapsto\prod_{u\in D/Z_0} t_u x t_{u\bar x}^{-1}
$$
is a homomorphism to $Z_0$ by reindexing at a product. Hence $z^b=1$ on $Z_0$. The group $D$ is generated by at most $b^2$ commutators of coset representatives, a set closed under inverses. Taking $t_1=1$ and telescoping along a word in these generators shows that $Z_0$ is generated by the at most $b^3$ elements $t_u x t_{u\bar x}^{-1}$ with $x$ one generator. Thus $|D|\le b^{1+b^3}$. Apply this with $D=E_N'$ and $Z_0=Z\cap E_N'$, so $b=|C_N|$.

Finally $E'$ has bounded index in $Q$ since it is the image of $K'$, one more fixed derived step. By [product steps §§2–3](ramsey/product-steps.md) a direct product of bounded-order groups has the uniform positive-density square bound. This uses the abelian comparison via [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6). Quotients inherit the bound by pulling back the set and mapping uniform independent parameters to uniform independent parameters. To pass to a bounded-index overgroup, use the common right step convention on $(x,y)$ with entry $xy^{-1}$. Restrict the step to the subgroup and take a dense pair of left cosets for the two starts. This costs a bounded factor. Thus $Q$ has the required bound. The same holds for the quotient forgetting the linear characters.

This proves §1 by [quotient vectors §4](quotient-vectors.md). The argument on $Q$ used all fixed densities, because we needed to restrict to one of the compact vector bins. It is the conclusion on $G$ which is restricted to two colours or to marks near density one half.

## 5. Low-order details and finite checks

For the order bound in §2 let $n<60$ be the order of a putative nonabelian simple group. For every $p^a\Vert n$ the number of Sylow subgroups divides $n/p^a$, is $1\bmod p$ and is at least five. The action on a nontrivial orbit of at most four points would embed the group into a soluble group. The [finite sieve](code/check_codex_seven_images.py) leaves only 30 and 56. At order 30 there are six subgroups of order five and ten of order three, already accounting for 44 nonidentity elements. At order 56 the eight subgroups of order seven account for 48 nonidentity elements, leaving room for only one subgroup of order eight, impossible.

[DATA] The script counted symplectic bases recursively, obtaining $6,24,720,120,336$ for the five cases of §2. It also checked the following noncentral example. Let $V$ be the even-weight subspace of $\mathbb F_2^5$ and let $A_5$ permute coordinates. The action on $V$ is faithful and each nonzero orbit spans $V$. Thus $V\rtimes A_5$ is perfect and centreless with unique minimal normal subgroup $V$, since a normal subgroup disjoint from $V$ centralizes it. The signed permutation representation in degree five has distinct characters of $V$ on its coordinate lines, permuted transitively, and has trivial projective kernel. Two copies over the same simple quotient give $(V\oplus V)\rtimes A_5$. Its order is $15360$ and the script found eleven commutators generating it. Each projection has order $960$. This illustrates why the decomposition in §3 groups the maps by kernel before applying the direct product argument. The script checks finite examples only.

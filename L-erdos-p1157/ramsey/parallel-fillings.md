# Arbitrary palettes on products of binary projective Steiner systems

[PROOF, provisional hand proof for independent audit] This removes the alignment hypothesis of [binary factors §§7–9](binary-factors.md) for a fixed palette. It does not use the false density statement for the nine-cell law in §2 there.

## 1. Statement

Let $P_d=\mathbb F_2^d\setminus\{0\}$, with blocks $\{x,y,x+y\}$ for $x\ne y$. Its table is $B(x,x)=x$ and $B(x,y)=x+y$ for $x\ne y$. Take the coordinatewise product of any finite sequence of these tables, with no bound on either the dimensions or the number of factors. Singleton factors can be omitted. Write $n$ for the product order.

For every fixed $q$ every $q$-colouring of the whole table has a colour giving at least $c_q n^3$ ordered matched rectangles, including trivial choices. For all sufficiently large $n$, every $q$-colouring of the **unordered blocks of the single product Steiner triple system** has one colour giving at least $c'_q n^3$ different four-block sets on at most seven points. The constants are strictly positive. Both results allow deletion of a sufficiently small fixed fraction depending only on $q$ before colouring. The colours may depend arbitrarily on the full alignments of vertices. Nothing here gives the same conclusion for an arbitrary positive-density uncoloured subset.

We use the convention
$$
     (x,y),\ (u,y),\ (x,v),\ (u,v),\qquad B(u,y)=B(x,v).
$$
In a nontrivial matched rectangle on one three-point block exactly one of the following patterns occurs.

| Pattern | Diagonal positions | One choice of $(x,u,y,v)$ using distinct $a,b$ and $c=B(a,b)$ |
| --- | --- | --- |
| $A$ | first and fourth | $(a,b,a,b)$ |
| $D$ | second | $(b,a,a,c)$ |
| $C$ | third | $(a,c,b,a)$ |

Each row of the table parametrizes all outcomes of its type by the ordered distinct pair $(a,b)$. In particular the $A$ pattern needs two different singleton values at the same coordinate. A fourth type $O$ is a trivial rectangle at an off-diagonal cell.

The proof first finds a finite family of four-word patterns with equal numbers of $A,C,D$ coordinates and only $O$ elsewhere. Every colouring has a monochromatic member. A random substitution then gives **each fixed member** exactly the reduced distribution on the large factors from [binary factors §2](binary-factors.md), with an extra branch for all-diagonal trivial cells. No lower bound is needed on the probability that a random four-word pattern is monochromatic in the finite family.

## 2. A fixed number of active positions

We detail the combinatorial ingredient so the proof can be checked without treating a recent preprint as a black box. The fixed-degree group property is the uniform Hales–Jewett method of [Kanellopoulos and Karamanlis, Theorems 1.4–1.5](https://arxiv.org/pdf/1905.04892#page=4) for solvable groups and its extension by [Pálvölgyi, Lemma 3.1, Theorem 3.2 and Corollary 3.3](https://hexagonmath.org/pdf/2611.00890v1#page=4). The latter is a preprint whose author notes incomplete review. The split of a multiplicity into two letters below follows its proof. We give a direct colour-profile induction instead of using a solvable group of position permutations. Only the finite word assertions are relevant here.

**Filling lemma.** Let $G$ be a finite group acting on a finite nonempty set $X$. There is an integer $h>0$ depending only on this action. For each number $r$ of colours there is a length $L$ such that every $r$-colouring of $X^L$ admits a word $W(x)$ with exactly $h$ active positions, each of the form $\gamma x$ for fixed $\gamma\in G$, and all other letters fixed in $X$. The colour of $W(x)$ is constant on each orbit in $X$. We do not require equal numbers of the different multipliers.

**Profiles.** Whenever such a property holds for a single word, it can be used in $s$ separate intervals so the colour is insensitive to the permitted changes in any one input, with all the others fixed arbitrarily. In more detail, suppose the permitted change at interval $j$ is an equivalence on a finite input set $U_j$ and its output is in $X_j^{L_j}$. Choose lengths from $j=s$ down to 1, using as the number of colours at $j$ at most
$$
            r^{\,\prod_{i<j}|U_i|\ \prod_{i>j}|X_i|^{L_i}} .
$$
Choose words from $j=1$ up to $s$. The profile of an output at $j$ is the list of colours over all earlier input choices for the already chosen words and all later raw output strings. This gives the required insensitivity and all earlier agreements persist. The construction also works if the rule extends to further inputs on which **no** agreement is required, by counting those earlier inputs and taking later raw alphabets large enough to include their outputs. The single-word assertion is only applied to the original input and output alphabets. The number of active positions in each interval is unchanged because it was independent of the number of colours. The same profile argument applies to ordinary substitutions with a fixed number of occurrences of each variable.

**From the regular action to all actions.** Assume the lemma on $G$ acting on itself on the left. To handle one orbit of $x_0$, pull back by the coordinatewise map $g\mapsto g x_0$. Map the resulting constants by the same map, and use the same multipliers on $x$. This gives the conclusion on that orbit and defines a word for every $x$. To add a new orbit to those already treated, take a single-orbit word length $s$ for the new orbit and first use the earlier result in $s$ intervals by profiles. Regard the resulting colouring on $X^s$ as the input for the new orbit. Substitute the newly chosen word in those $s$ inputs. On the new orbit this works by construction. On an earlier orbit, each input to an interval is fixed or changes inside that orbit. The number of active positions is the product of the two fixed numbers. This proves the assertion for all actions of $G$ whenever it holds for its regular action.

**Two elementary operations.** For the group of order two acting regularly, colour the $r+1$ binary strings of length $r+1$ with exactly one 1. Two have the same colour. They are the two values of a word with two active positions, one using the identity and one interchanging the letters. Also, suppose the assertion holds for a subgroup $H$ acting by left translation on a finite group $G$. Then one can first collapse the inputs to their left-translation orbits $H\gamma$ in as many separate intervals as desired, by profiles. We use this specifically for a point stabilizer below.

**Induction on symmetric groups.** For $S_1$ take one active position. Assume the assertion for $S_{m-1}$, set $k=m-1$ and fix a finite alphabet $E$. The action on $E^k$ permuting positions gives an ordinary substitution on $k$ inputs over $E$, by expanding the letters of the filling. The outputs of any two inputs of the same content (the same multiplicity of each letter) have the same colour. Each input variable is used equally often, a fixed positive number independent of the colouring and its size.

There is also a substitution on two $k$-tuples with colour depending only on their **unordered pair** of contents. To see this, take the length $s$ supplied by the order-two group acting by exchange on the alphabet of pairs of contents. In $2s$ successive intervals first apply the preceding $k$-tuple construction by profiles. Colour now depends only on the list of $2s$ contents. Use the exchange filling on the $s$ pairs, lifting fixed contents to fixed representative words and active positions to the two input tuples in the prescribed order. Every original variable occurs the same fixed positive number of times.

We next show that for a template $w$ of length $m$ one can make an ordinary substitution, with every variable repeated the same fixed positive number of times, such that the resulting colour is constant on all rearrangements of $w$. Only the templates going from $0^m$ to $0^{m-1}1$ to $0^{m-2}12$ and so on to $01\cdots(m-1)$ are needed. Take the identity substitution at the first template. At a later template let $\eta$ merge the two letters $a,b$ whose identification gives the preceding template, and let $v$ be the word left after deleting one of each from $w$. For an input tuple $z$ put
$$
                    L_j(z)=(z_{\ne j},\,z_j v),                  \tag{1}
$$
where the first tuple retains its original order and both have length $k$. For a rearrangement of $w$ the unordered pair of contents in (1) is determined by $\eta(z_j)$. Indeed at $a,b$ the two contents are precisely those of $av,bv$ in some order. For each merged letter fix a representative pair of tuples with the required contents.

Take the output length prescribed by the preceding template for $r$ colours. In that many intervals use the two-tuple construction by profiles, so that each input pair can be replaced by its representative without changing colour. On representative pairs this induces an $r$-colouring of strings on the merged alphabet. Apply the preceding template substitution. Lift its fixed letters to their representatives and replace each variable $z_j$ there by (1). Thus all rearrangements of $w$ give the same colour. Each variable slot of the preceding substitution uses **every** original input position exactly once in (1), before the two-tuple repetition. The number of such slots and the repetition number are fixed, even though the lengths of the intervals may differ. This proves the induction on templates.

Finally let $H\le S_m$ fix $m$ and write $s_j=(j\,m)$ with $s_m=1$. The orbits for the left $H$-action on $S_m$ are indexed by $\gamma^{-1}(m)$, with representatives $s_j$. Take the output length of the distinct-letter template above. Use the induction hypothesis for $H$ in that many intervals by profiles, obtaining an induced colouring of strings of orbit indices. Apply the distinct-letter substitution. Replace its fixed letters $j$ by $s_j$ and its variables $z_j$ by $s_j\pi$ for $\pi\in S_m$. Their orbit indices are $j$ and $\pi^{-1}(j)$ respectively. The latter inputs run through rearrangements of the distinct letters. The final colour is constant, and the number of active positions is fixed and positive. This proves the regular case for $S_m$.

For an arbitrary finite group list its elements as $g_1,\ldots,g_m$. Apply the distinct-letter template substitution on inputs $(g_1g,\ldots,g_mg)$. These are rearrangements, and each variable position is a fixed left multiple of $g$. This proves the regular case for $G$ and finishes the filling lemma.

## 3. Three disjoint sets of active positions

Fix an auxiliary binary projective system $P=P_d$ of size $>q$, with $d\ge2$. The group $G=\mathrm{GL}(d,2)$ acts transitively on the alphabet
$$
                      X=\{(a,b)\in P^2:a\ne b\}
$$
because distinct nonzero vectors are independent. It preserves the Steiner operation. Take $h$ from §2 for this action and use $s=2q+1$ intervals. The extended input and raw output alphabets are $P^2$. A filling extends to diagonal inputs $(a,a)$ by precisely its existing multipliers and constants.

There is a fixed $N=\sum_j L_j$ with the following property. For every $q$-colouring of $(P^2)^N$ there are four words of the same colour, whose coordinatewise types in the table of §1 are
$$
            \#A=\#D=\#C=h,\qquad \#O=N-3h.                        \tag{2}
$$
Indeed use profiles as in §2. At interval $j$ the current variable word is chosen using only $X$ in all its output positions. Thus constants **cannot** be diagonal. When all interval inputs except the one at $j$ are off-diagonal and the input there is $(a,a)$, the resulting colour $\kappa_j(a)$ depends on no other input. This follows by varying those inputs one at a time, since $X$ is a single orbit and the previously allowed extensions include the diagonal input.

For each $j$ choose distinct $a_j,b_j$ of the same $\kappa_j$-colour. Three different intervals have the same chosen colour. For the four input strings place an $A$ pattern from the table at the first of these, a $D$ pattern at the second, and a $C$ pattern at the third, always using the corresponding pair $a_j,b_j$. Use identical off-diagonal inputs for all four strings at each remaining interval. Each string has just one diagonal input, of the prescribed colour. Each active multiplier preserves the chosen pattern, because it preserves all equalities and the table operation. All constant output positions have type $O$. This proves (2). Equal active counts are used across the three intervals even though the lengths and the numbers of profile colours need not be equal.

## 4. The law of a fixed four-word pattern

Choose $M\ge7$ large enough that for each binary order $b=2^e-1\ge M$ we have $e\ge d$ and $N/(h(b+1))\le1$. First simplify the original product law of matched rectangles as follows.

1. For the factors of size $<M$ use [cyclic subsquares §§2–5](cyclic-subsquares.md) to end at independent uniform common cells. Their number of rounds is bounded solely in terms of $M$.
2. On the other factors use the three comparisons of [binary factors §1](binary-factors.md). The resulting coordinates are independent. In each factor the law is the uniform matched-rectangle law with the weights modified as in §2 there, in units of $b^{-3}$. Its diagonal trivial cells have weight one each. The off-diagonal trivial cells have weight $b-2$ each. The nontrivial rectangles on three-point blocks have weight one each. Nothing else remains.

We show a monochromatic lower bound for this last law. Make a random map from the entire word set $(P^2)^N$ to product cells, using independent choices at each target coordinate. In the small factors use one common uniform cell for every word. For a large factor of size $b$ use these choices.

* With probability $1/b^2$ output a common uniform diagonal cell.
* Otherwise, with conditional probability $N/(h(b+1))$, pick one uniform index in $[N]$ and one independent uniform injective linear map $\mathbb F_2^d\to\mathbb F_2^e$. Apply it to both members of the pair at that index for each word, using the same index and map across all words.
* On the remaining branch use one common uniform off-diagonal cell.

For **each fixed ordered quadruple** satisfying (2), its images have exactly the desired joint law. A fixed ordered distinct pair in the auxiliary system has uniform ordered distinct image by transitivity in the target. For a nontrivial type this determines a uniform rectangle of that type, by the table in §1 and linearity. On the second and third branches combined, conditional on avoiding the first, the probability of each nontrivial type is
$$
                       \frac{N}{h(b+1)}\,\frac hN=\frac1{b+1}.
$$
Thus the absolute probabilities of the three types are each $(b-1)/b^2$. The off-diagonal trivial type has probability $(b-1)(b-2)/b^2$. Dividing by $b(b-1)$ choices for each of those four types and by $b$ for the diagonal trivial type gives exactly the rectangle weights in step 2. This calculation is unchanged if some template positions are never used by a particular draw of the map.

Pull back a full colouring through this random map. On every draw §3 gives at least one monochromatic ordered quadruple satisfying (2). There are at most $|P|^{8N}$ candidates, fixed before the draw. Each has the same success probability under the simplified law just verified. By the union bound this probability is at least $|P|^{-8N}$. The selected quadruple is not assumed to be independent of the map. Degenerate images are allowed at this stage.

## 5. Returning to the original law

One of the $q$ colours has probability at least $q^{-1}|P|^{-8N}$ in the simplified law. Apply the comparisons [product steps (3)–(4)](product-steps.md) backwards through the bounded list of rounds for this one colour. Each round uses an abelian product on the selected coordinates, with the remaining data frozen. The tests after freezing can be different at the four slots. The required abelian density bound follows from partite tetrahedron removal as proved in [product steps §2](product-steps.md). This gives some $c_q>0$ depending only on the fixed palette. It is the density estimate for the **comparison input** that permits this last step even though (2) used only a partition theorem.

For a partial colouring extend arbitrarily and lose at most four times the uncoloured fraction since each original slot is uniform. Given coloured unordered blocks, use all six orientations for each and fill the diagonal arbitrarily. Discarding rectangles touching the diagonal costs at most $4n^2$ and trivial rectangles at most $n^2$. Every surviving rectangle gives four different blocks on at most seven points, with at most $4!6^4$ descriptions by [cyclic subsquares §5](cyclic-subsquares.md). This proves §1, including the small fixed deletion assertion.

A link consequence holds for a partial $S(t,r,n)$ on the hypotheses of [product steps §6](product-steps.md), replacing the dense group projections by almost complete copies of these product tables of order comparable to $n$. Specifically, on $\Omega(n^{t-2})$ links at $(t-2)$-sets assume one can select distinct link blocks projecting onto all but an allowed small fraction of a table, using disjoint vertex parts for the three coordinates. Alternatively use distinct link blocks projecting to the unordered blocks of the single product system, with one common injection of its points. Four projected blocks lift to at most $(t-2)+7+4(r-t-1)=4(r-t)+t+1$ vertices. Pigeonhole the colour across links and divide by at most $\binom{r}{t-2}$ link descriptions per output. The count is $\Omega(n^{t+1})$. These projection hypotheses are additional structure.

## 6. Finite checks

[DATA] [check_parallel_fillings.py](check_parallel_fillings.py), seed 1157777, covered 69,245 uses of (1) and 40,318 stabilizer orbit indices through length seven. The tests of the last selection used 18 planted choices of words with equal active counts and unequal lengths, and 216 type probabilities. The program enumerated 28,728 injective linear maps from dimension three to dimensions three through five, checked 1,206,576 images of ordered distinct pairs and 4,781 individual rectangle probabilities in the random substitution. It also checked the formulas of the nine-cell counterexample in [binary factors §2](binary-factors.md) by exact counting at five orders. A preliminary test wrongly expected three distinct inputs in pattern $A$ instead of two. The formulas of §1 passed the corrected check. These tests do not construct the general colour-profile lengths, certify their bounds or prove the removal lemma.

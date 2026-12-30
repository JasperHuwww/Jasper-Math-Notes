# Explicit free cancellation for regular actions

[PROOF, provisional hand proof] The six-slot application needs just a 36-letter word. In particular **all** results of [grid entropy](grid-entropy.md) have a proof independent of the homology in [triple joins](triple-joins.md) and of the four-slot lifting input. The analytic input remains [pinned transfer §§1–3](pinned-transfer.md). Section 4 gives a reduction for the general lifting question, not a proof of it.

## 1. Cyclic and dihedral words

For a finite group $L$ use formal clauses $E_g,D_g$ for $g\in L$. At a slot $h$ their projections to the free letter group on $L$ are
$$
                 p_h(E_g)=x_{gh},\qquad p_h(D_g)=x_g.
$$
Write $\rho_a$ for relabelling $x_g\mapsto x_{ga}$. Thus $\rho_b\rho_a=\rho_{ab}$. We seek a freely cancelling word at every slot with signed counts a positive multiple of
$$
                     \sum_{g\in L} (E_g-D_g).                    \tag{1}
$$
In a cyclically ordered list of group elements, if the involution $a\mapsto c-a$ pairs inverse elements and each fixed entry is the identity, the product is the identity. To see this, rotate the starting point to a fixed entry or to the cut between a pair interchanged by the reflection, then the remaining two halves are inverse in reverse order, omitting a possible second fixed entry. Changing the cut only conjugates the product.

For an element $r$ of order $m$ put
$$
             W=\prod_{a=0}^{m-1} E_{r^a}D_{r^{-a}}^{-1}.           \tag{2}
$$
At $h=r^j$ the factors $x_{r^{a+j}} x_{r^{-a}}^{-1}$ are paired inversely by $a\mapsto-j-a$ with trivial fixed factors. Thus this solves the cyclic problem integrally.

Let $L$ now be dihedral of order $2m$ with $s^2=1$ and $srs=r^{-1}$. On clauses let $\tau$ swap $E,D$ and right multiply indices by $s$. Put $V=W\tau(W)^{-1}$. Write $\alpha_a$ for right multiplication of both sorts of indices by $r^{-a}$. The word is
$$
                        Z=\prod_{a=0}^{m-1}\alpha_a(V).            \tag{3}
$$
For rotations $h=r^j$, $p_h\tau=\rho_{sh} p_{s h^{-1}s}=\rho_{sh}p_h$. Also $p_h\alpha_a=\rho_{r^{-a}}p_h$, so every block cancels. Put $U_i=p_{s r^i}W$ with indices read modulo $m$. At the reflection $h=s r^j$ we have
$$
 p_h\alpha_a(V)
       =\rho_{r^{-a}}U_{j+2a}
                        \big(\rho_{r^{j+a}}U_{-j-2a}\big)^{-1}.
$$
Indeed $r^{-a}h r^a=s r^{j+2a}$ and $p_{s r^i}\tau=\rho_{r^i} p_{s r^{-i}}$. Now the **blocks** are paired inversely by $a\mapsto-j-a$ with trivial fixed blocks. Equation (3) cancels everywhere. Its length before any reduction is $4m^2$, and each $E_g$ occurs $m$ times positively and each $D_g$ occurs $m$ times negatively. This also covers even $m$.

## 2. Transfer to actual arrays

Suppose a finite law on slots indexed by $L$ is invariant under the slot action taking a tuple $f$ to $(f(gh))_{h\in L}$ for each $g\in L$. Its common marginal is $\pi$. Assume that each letter of positive marginal has its diagonal in the support. Given a solution of (1), the law minus its diagonal is in the real span of freely cancelling words on its actual support.

Indeed average the following substitution over a tuple $f$ from the law. Replace $E_g$ by the actual tuple $(f(gh))_h$, and $D_g$ by the constant tuple $f(g)$. Every cancellation survives under the letter map $x_u\mapsto f(u)$. Divide the signed counts by the multiplier and $|L|$. The positive part averages to the original law by invariance and the subtracted part to the diagonal with marginal $\pi$. Coincidences among the substituted clauses do not matter. This argument also applies to a transitive action by using slots indexed by group elements, with identical slots on fibres of the orbit map $h\mapsto h\cdot o$. Erase the duplicates after cancellation. For the probability conclusion use pinned transfer, including its finite-menu construction by telescoping the law differences.

For the six descriptions in grid entropy (3), the simultaneous shift and the interchange $P_i\leftrightarrow Q_{-i}$ generate a regular dihedral action of order six. Identify slot $h$ with $h\cdot P_0$, where $r$ shifts indices forward. Both the uniform law on all descriptions and the uniform law on the degeneracies are invariant. So is the maximum entropy law with uniform margins, by uniqueness. All have positive diagonals. Thus (3) at $m=3$ proves the needed real span in each case directly. Under the slot enumeration $r^i\mapsto P_i$, $s r^i\mapsto Q_{-i}$, left multiplication by $r$ shifts both indices forward. This fixes the handedness of the regular action.

## 3. A recursive extension

We can in fact use any group with a subnormal series starting at a cyclic subgroup and having successive quotients of order two. In particular all finite $2$-groups qualify. Here is a stronger inductive property. For a subgroup $H$ build an operation on **arbitrary input words** $W$ whose output cancels at every $h\in H$ even when the input uses indices of a larger ambient group. The operation is a finite concatenation of copies of $W$ with substitutions
$$
   E_g\mapsto E_{gu},\ D_g\mapsto D_{gv}
   \quad\text{or}\quad
   E_g\mapsto D_{gu},\ D_g\mapsto E_{gv},\qquad u,v\in H.           \tag{4}
$$
The second kind of copy is inverted as a word. Thus the difference of total signed $E$ and $D$ counts is multiplied by the number of copies. These operations are closed under composition, allowing reversal of the list of blocks when taking an inverse.

For cyclic $H=\langle r\rangle$ first form $V=W\tau_1(W)^{-1}$ with $\tau_1$ swapping the two sorts without changing indices. Concatenate the $m$ copies of $V$ sending $E_g$ to $E_{g r^a}$ and $D_g$ to $D_{g r^{-a}}$ in cyclic order. At $h=r^j$ the same displayed formula as in §1 holds with $U_i=p_{r^i}W$. This follows from $p_h\tau_1=\rho_h p_{h^{-1}}$. The inverse pairs prove the stronger starting property.

Let $H$ be normal in $K$ with $K/H$ elementary abelian of exponent two. For $q\in K$ write $T_q$ for the substitution $E_g\mapsto E_{gq}$ fixing $D_g$, so $p_hT_q=p_{qh}$. If $\mathcal O_H$ has the property, the operation
$$
                  T_{q^{-1}}\,\mathcal O_H\, T_q
$$
kills all slots in $qH$. Moreover, it preserves vanishing on each other whole coset of $H$ in $K$. Indeed each transformation (4) reads at slot $h$ from the slot $uhv^{-1}$ or $u h^{-1}v^{-1}$ followed by a common relabelling, respectively. Both slots belong to $hH$ because the quotient has exponent two. The pre- and post-translations simply shift the coset and shift it back. Compose the operations over the cosets. This proves the induction, with substitutions of the allowed form inside $K$. Every finite $2$-group has such a chain by successively using a central involution and induction on the quotient.

Apply the resulting operation for $L$ to $E_1$. Its signed total difference is positive. Since it cancels at the identity, the signed counts of $E_g,D_g$ sum to zero at each $g$. Concatenating all simultaneous **left** translates of its indices preserves the free cancellations and equalizes the counts, giving (1).

## 4. Reduction for general rational lifting

For an integral balanced vector on arbitrary finite clauses, label the positive copies and negative copies separately by $1,\ldots,M$, expanding multiplicity. For each slot $i$ match each positive copy to a negative one with identical letter at $i$. This gives permutations $\sigma_i$ from positive labels to negative labels. A simultaneous initial renumbering of the negative side allows one to have $\sigma_1=1$. Suppose the group $L$ generated by the permutations admits (1).

In each orbit choose $o$. Replace $E_g$ by the positive clause with label $g^{-1}o$, and $D_g$ by the negative clause with label $g^{-1}o$. At slot $i$ this substitution is the projection $p_{\sigma_i^{-1}}$ followed by mapping $x_u$ to the letter at slot $i$ of the negative clause $u^{-1}o$. This is because $(g\sigma_i^{-1})^{-1}o=\sigma_i g^{-1}o$. Thus the word projects trivially in every slot. The multiplicity multiplier on that orbit is the multiplier in (1) times its stabilizer size. Take common multiples and concatenate over the orbits. This proves rational lifting for any vector admitting such matchings.

Conversely unrestricted rational lifting implies (1) on the regular-action clauses, since the direction there has zero margins. Hence the unrestricted question about **rational lifting of all margin directions** reduces exactly to (1) for all finite groups, or even all finite symmetric groups by using $S_M$ above. The same-set hitting problem only needs certain directions, so failure of this stronger property would not refute hitting. No solution of (1) in general is asserted here.

## 5. Checks and scope

[DATA] [check_dihedral_words.py](check_dihedral_words.py), seed 1157837, used stack reduction in the original free alphabet. It checked the cyclic and dihedral words up through rotation order 21, the recursive construction on quaternion, dihedral and product examples with arbitrary input words, 53,202 actual slot words on 8,867 grid descriptions in five tables, and 1,200 slots of permutation matching tests including two orbits with different stabilizers. The tests do not establish the analytic input.

[CAUTION] A cyclic orbit average of an arbitrary law is invariant, but using this average independently in each column is not equivalent to a global row permutation of the original power. For instance, take three binary slots uniform on $000,111,001,110$. Every marginal is uniform. For two columns and the test $\{00,11\}$ the all-hit probability is the collision probability of the column law. It is $1/4$ before symmetrizing and $2(1/4)^2+6(1/12)^2=1/6$ after independent cyclic symmetrization. The reverse change is also possible. Take the uniform law on $111,222,333,112,231,323$ with three equal uniform marginals, and test the two-letter words $\{12,23,31\}$. The second column must be the cyclic successor of the first letter by letter. Only the three diagonals work initially, giving $3/36$. After symmetrizing, the three rotations of $231$ also work, giving $3/36+3/324$. Thus a probability comparison by independent cyclic symmetrization in either direction would need extra hypotheses.

## 6. The shortest possible length

A regular-action certificate for (1) has length at least $2m$ for $m=|L|$. Equality is possible **if and only if $L$ is cyclic**. This concerns the raw length, not whether multiplier one is possible at a longer length.

Indeed assume equality with $m\ge2$. The circular word consists of each positive $E_g$ and each negative $D_g^{-1}$ once. For each slot $h$ the unique possible cancellation pairs are $E_g$ with $D_{gh}^{-1}$, and they must be noncrossing in this circle because the projected word reduces to the identity. Over all $h$ these matchings partition the complete bipartite graph. Every chord of a noncrossing perfect matching joins positions of opposite parity, since its interior on either side is perfectly matched. Thus all $E$ positions have one parity and all $D$ positions the other.

Each noncrossing perfect matching has at least two boundary edges. For instance, the regions cut out by the non-boundary chords have a tree as their adjacency graph, and each leaf contains a boundary pair unless its defining chord is itself a boundary edge. More directly, choose a matched pair and take an innermost edge on each nonempty side, counting the original pair itself on an empty side. For $m\ge2$ this gives two distinct boundary edges. The $m$ matchings partition all $2m$ boundary edges, so each has exactly two. This forces a reflection matching. Starting at one boundary pair, the two positions immediately outside it must be paired to each other if at least four positions remain. Otherwise the remaining linearly ordered interval splits at the partner of its first position into two nonempty internally matched intervals, each providing a new boundary pair. Remove the forced pair and repeat, with the same argument on the remaining interval. Hence all pairs are symmetric around the same cut.

Label even positions by $i\in\mathbb Z/m$ and odd positions by $j\in\mathbb Z/m$ in order. Each matching has the form $j=c_h-i$. The composition of one matching with the inverse of the matching at the identity is a translation on the even positions. These $m$ translations realize the whole right regular action, so $L$ is cyclic. The converse is (2) of §1, including the trivial group. This explains why a single copy of each shift and diagonal cannot give the 12-letter version of the six-slot argument.

For the relationship to the hitting problem without any algebraic lifting hypothesis see [permutation masks](permutation-masks.md).

[DATA] [check_permutation_masks.py](check_permutation_masks.py) exhausts alternating candidates of length $2|L|$ with $E_1$ first. It obtained 6, 8, 0, 12, 0 words respectively for $C_3,C_4,C_2^2,C_6,S_3$. In particular the 36-letter construction for $S_3$ cannot be replaced by a 12-letter one. These checks do not determine the minimum above 12.

# Arbitrary actions in a bounded tower of nilpotent factors

[PROOF mod LIT, provisional hand proof] We prove a palette statement for word patterns. It supplies the quotient input to [nilpotent pivot](nilpotent-pivot.md). The word statement itself is independent of the spectral arguments, the seven-dimensional cutoff and the inverse translation estimate.

## 1. Families

Start with groups $L$ nilpotent of class at most $c$. One may instead start with the groups of [normal factors §1](normal-factors.md), with the corresponding fixed bounds. Apply a bounded number of operations
$$
                         L\ \mapsto\ N\rtimes L                    \tag{1}
$$
where $N$ is any finite nilpotent group of class at most $c$ and the action is **arbitrary**. Allow quotients, including at intermediate stages. All constants may depend on the fixed bounds and the height. The groups need not have bounded nilpotency class or bounded exponent.

For each fixed finite palette and each fixed list of pairs $(u_j,v_j)$ of words in $d$ letters, the probability of one common colour on
$$
                        (x u_j(g),y v_j(g))_{j}                  \tag{2}
$$
is bounded below by a positive constant for arbitrary colourings on $L^2$. The starts $x,y$ and the $d$ entries of $g$ are independent uniform on $L$. In particular this gives cubic matched rectangles in any one prescribed orientation. Taking a bounded number of initial or intermediate quotients allows set products $N L$ with $N$ normalized by $L$ and no requirement on $N\cap L$, since the multiplication map from (1) is onto.

For example this applies to any fixed number of iterated regular wreath products of abelian groups of unrestricted finite orders. Their bases are direct powers of the last abelian group. More generally the groups used in such wreath products may be nilpotent of uniformly bounded class. The statement concerns the whole palette and remains true after deletion of a sufficiently small fixed fraction by the uniform marginal of each slot. There is no claim of recurrence inside an arbitrary positive-density mark.

## 2. A finite list of random tests

We use the following stronger form. There are at most $C$ random tuples of starts and directions called candidates. Each fixed tuple has the desired independent uniform law. For every realization **every** colouring has a candidate that works in (2). In particular summation over the candidates gives the probability bound $1/C$. Such lists descend through quotients, by pulling back colourings. They can be padded to constant length by duplicating a test.

Here is a version for the kernel $N$. Fix any finite list of pairs of expressions in $d$ variables in $N$, each expression a product of letters
$$
                          \theta(g_i)^{\pm1}
$$
with an arbitrary prescribed automorphism for each occurrence. The empty product is allowed. Then for any palette size there is a candidate list of bounded size for these two-coordinate patterns after common left translations in $N^2$. The bound is uniform over the chosen automorphisms.

To verify this version directly, use [Bergelson–Leibman, Theorem 0.22, p. 5](https://people.math.osu.edu/bergelson.1/NilGPHJ.pdf#page=5) in the square of a countably generated free nilpotent group of class at most $c$. Take a separate formal letter for each occurrence, with its sign in the word, and all orders increasing. At every occurrence and index take a separate free increment in the corresponding coordinate. For every colouring there is a common nonempty subset of the fixed finite index interval and a common left translator giving a monochromatic evaluation. A finite list of possible translators suffices simultaneously by compactness, as in [nilpotent palettes §2](ramsey/nilpotent-palettes.md). The formal expressions, including the distinction between occurrences, are fixed before the theorem is applied.

Draw independent uniform $g_{i,k}\in N$ for the original variables $i$ and indices $k$. Evaluate the free increment at occurrence $(i,\theta)$ and index $k$ at $\theta(g_{i,k})$. The substitutions for different occurrences need not be independent. Complete the evaluation arbitrarily on unused generators. Multiply the two translator coordinates on the left by fresh independent uniform starts. For each fixed nonempty common subset $I$ and translator, the actual arguments are
$$
                     g_i^*=\prod_{k\in I}^{\uparrow} g_{i,k}.
$$
They are independent uniform. Each occurrence reads the prescribed automorphic image of this same $g_i^*$, or its inverse, since the orders are common and the maps are homomorphisms. The translated starts are still independent uniform conditional on all increments. Pulling back every colouring under this evaluation proves the simultaneous assertion. The case without occurrences is immediate.

In particular the untwisted base case holds. For the other permitted base in §1, [normal factors §3](normal-factors.md) uses the finite random map of [dense fillings §§1–3](ramsey/dense-fillings.md). To retain the full candidate form, for each fixed template line sample the internal starts and direction entries conditionally on the entire internal output array for that line, with the frozen outside environment. This disintegration is on finite sets and the array has the correct law for each line. Thus for each fixed pair of an outside candidate and a line the inputs have the required unconditional law. For every colouring the working line and candidate exist as in that proof. Unused probability-zero realizations can be deleted.

## 3. Induction

Suppose the stronger form holds on $L$ and consider (1). First sample the list on $L$, of size $D$. Freeze the entire list. Write the two starts of any new candidate as $(a,x),(b,y)$ and its arguments as $(h_i,g_i)$ in $N\rtimes L$. With $(x,y,g)$ taken from the frozen list, the internal slots are
$$
                     (a U_j(h),b V_j(h)).
$$
The expressions $U_j,V_j$ have exactly the form of §2. In fact for a positive occurrence the automorphism is given by the accumulated outside prefix, including the appropriate start. For an inverse occurrence multiply that prefix by the inverse of the current outside argument before applying its action to $h_i^{-1}$. This follows from $(h,g)^{-1}=(g^{-1}\cdot h^{-1},g^{-1})$. There are no additional internal constants. Include **all** slot expressions of all $D$ outside candidates in the list for $N$.

Given any colouring of the new group table, at each fixed pair of internal coordinates choose a working outside candidate for that section and record its index and common colour. This gives a colouring of $N^2$ with at most $D$ times the original number of colours. In §2 use this number of colours. One internal candidate gives the same recorded pair at **all** internal outputs in the combined list. Take the outside index named by that pair. For this outside choice every one of its slots then has the named original colour.

The candidate list consists of every pair of indices. Conditional on the entire outside list, each fixed internal candidate has independent uniform inputs by §2, so every fixed combined candidate has the correct full joint law. The simultaneous success argument uses no conditioning on a successful index. This closes the induction. Using a different automorphism at every occurrence is essential here.

## 4. A kernel below the tower

Let $G_n/K_n$ belong to §1 and assume [nilpotent pivot (1)](nilpotent-pivot.md). Then $G_n$ has the one-pivot cubic two-colour and strict half-gap conclusions there. The proof of nilpotent pivot needs the word assertion in §1 and a single auxiliary countable group $W$ permitting every substitution, with the invariant mean and estimate of [nilpotent mean §§1,5](nilpotent-mean.md).

To construct it one can move all quotients to the end. Indeed if $\widetilde L$ covers $L$, an $L$-action on $N$ lifts along that map, and $N\rtimes\widetilde L$ covers $N\rtimes L$. Use the bounded-factor covers of normal factors §2 at the base when needed. Take the image of the free group on countably many letters under every evaluation into all these finite covers. It is countable. Projection to the preceding stage has kernel contained in a product of nilpotent groups of the given class, so this kernel is nilpotent of that class at most. Use the same evaluations projected successively to each stage. The first projection has a locally finite normal subgroup and nilpotent quotient by [normal factors §4](normal-factors.md). The lower central series of each nilpotent layer refines this into a finite series of abelian or locally finite factors, normal in $W$ by characteristicity. The hypotheses on $W$ follow. Evaluating through each cover gives every substitution into the desired quotient. Now apply the indicated argument with no change in the order of the means.

The restriction in (1) on the normal factor still matters. For a general nonsplit extension of two abelian groups the internal expressions can contain displacements depending on all the outside variables, even when every $h_i$ is the identity. No elimination of those displacements is proved here.

## 5. Checks on the finite identities

[DATA] [Local checker](code/check_codex_word_towers.py) verified 30000 signed slot evaluations with 82815 inverse occurrences. The normal group was the nonabelian Heisenberg group over the field of three elements, in coordinates with alternating cocycle. Signed permutations of the two axes act with the determinant on the centre. The checker also tested 612 inverse-shift multipliers for [nilpotent mean §§4–5](nilpotent-mean.md), of which 270 reject the reversed conjugation.

For a nonsplit example take the central product of the dihedral group of order eight and a cyclic group of order eight identifying their central involutions, times the symmetric group of degree three. The dihedral factor, the squares of the cyclic factor and the order-three subgroup of the last factor give commuting normal subgroups of sizes $8,4,3$. The first two overlap in order two. A minimal supplement is the cyclic factor times one reflection of the symmetric factor, of order sixteen. No element above the nonidentity first coordinate of the elementary abelian quotient of order four has order two. The external semidirect cover in [normal factors (1)](normal-factors.md) had exactly eight preimages at each of the 192 elements. These tests do not address infinite means or uniformity of the word theorem.

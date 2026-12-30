# Products of joint laws with a common marginal

[PROOF, provisional hand proof for independent audit] We give the probability argument in §§1–3. The finite word input is a direct case of [Hubička, Konečný, Sokić and Todorčević, Theorem 1](https://arxiv.org/pdf/2612.30251#page=2) with empty prefix, a transitive orbit and prescribed rational active fraction $1-t$. It also follows from two preprints of Pálvölgyi. In §4 we check the part we need using the induction in [parallel fillings §2](parallel-fillings.md) and only the ordinary Kneser graph theorem as an external input. The word theorem concerns the fraction of active positions in a partition theorem. It does **not** assume that a single set has positive density. No priority claim is intended for the word result or the probability application.

## 1. A uniform palette assertion

Fix integers $a,l,q\ge1$ and a real $\tau>0$. Consider arbitrary finite products indexed by $i$. Factor $i$ consists of a joint law $\lambda_i$ on $l$ letters from an alphabet $E_i$ of size at most $a$. The letters can be dependent. Assume all $l$ single-position marginal laws coincide, say with $\rho_i$, and
$$
          \lambda_i(z,\ldots,z)\ge \tau\rho_i(z)
                              \quad(z\in E_i).                    \tag{1}
$$
Sample independently across $i$ and call the resulting $l$ vectors $Z_1,\ldots,Z_l$. For every $q$-colouring of $\prod_i E_i$,
$$
             \Pr\{\text{all }Z_j\text{ have one colour}\}
                        \ge c(a,l,q,\tau)>0.                     \tag{2}
$$
This includes arbitrarily many factors and arbitrary skew or zero probabilities. The palette and the alignment of the colours across factors are unrestricted subject to the fixed value of $q$. The proof will give a finite set $V$ and a nonempty finite family $\mathcal D\subseteq V^l$ depending only on the indicated constants, such that

* every $q$-colouring of $V$ has a monochromatic tuple in $\mathcal D$,
* there is a random map $V\to\prod_i E_i$ under which the image of **each fixed** tuple of $\mathcal D$ has precisely the target product law.

The second property must hold before any choice based on the colouring. Given both properties, pull the colouring back and use the union bound with $c=1/|\mathcal D|$. A small removal of marginal mass $\epsilon$ costs at most $l\epsilon$.

## 2. A finite common source

Pad to one alphabet of size $a$. Write $\mathrm{diag}(\rho)$ for the joint law of $l$ identical copies of one letter of law $\rho$. Choose a rational $0<t<\min(1,\tau)$. Then
$$
           \lambda_i=t\,\mathrm{diag}(\rho_i)+(1-t)\mu_i
$$
for a probability law $\mu_i$ with the same $l$ marginals $\rho_i$. Every equal-marginal law is a mixture of a **fixed finite list** $\mu^{(1)},\ldots,\mu^{(s)}$ of rational equal-marginal laws on this alphabet. Indeed the equations on the atoms are rational, including total mass one. On any support, either the linear system has a unique solution, necessarily rational, or one can move in both directions along a nonzero homogeneous vector until a mass hits zero. Such a vector has both signs. The original law is a convex combination of the two shorter-support laws. There are finitely many supports.

Use as source alphabet $E$ the product of the alphabets of the list. Put $\mu=\bigotimes_j\mu^{(j)}$ with the $l$ slots synchronized and denote its common marginal by $\rho$. There is a random projection $\psi_i:E\to E_i$ taking the joint law $\mu$ to $\mu_i$, by sampling the component index with the mixture weights. If padding was used, assign arbitrary actual symbols on unused letters. A chosen component of positive weight assigns zero mass to every padded symbol, by nonnegativity. The projection takes $\mathrm{diag}(\rho)$ to $\mathrm{diag}(\rho_i)$ as well. In applications to a fixed finite list of rational laws one can take their residual laws directly without solving any linear systems.

## 3. Exact sampling from a word pattern

List the atoms of $\mu$ with common denominator $m$, so a uniform column of the $l$-by-$m$ array has that law. Each of its $l$ rows has exactly the same histogram $m\rho$. Let $X$ be the set of all rearrangements of this row content. The symmetric group $S_m$ acts transitively on $X$ by permuting positions.

Use the following word property proved in §4. There are $L,H$ with $H/L=\alpha\ge1-t$, chosen **before** the colouring, so that every $q$-colouring of $X^L$ is constant over the values of some filling with exactly $H$ active positions, each active letter a fixed coordinate permutation of the input in $X$, and all other letters fixed in $X$. Set $V=X^L$. Use as $\mathcal D$ all ordered images of the $l$ template rows under all such fillings of these sizes. This proves the first property of §1.

Expand each output to $mL$ scalar positions. For a fixed tuple, a uniform scalar position has law
$$
                    \alpha\mu+(1-\alpha)\mathrm{diag}(\rho).     \tag{3}
$$
Indeed at an active macroposition we use the **same permutation** on the $l$ rows. At a fixed macroposition the common word itself has content $m\rho$. In particular no bias in the frequencies of fixed letters has to be estimated.

To define the random map, at factor $i$ choose a uniform scalar position with probability $(1-t)/\alpha$ and otherwise a common independent letter of law $\rho$. Then apply $\psi_i$. All choices are made once for that factor across all inputs to the map, independently across factors. By (3) the law on a fixed tuple before projection is $(1-t)\mu+t\,\mathrm{diag}(\rho)$. Thus it is exactly $\lambda_i$ after projection. This proves the second property of §1.

**An outside coordinate.** Suppose another family of laws on $l$ slots has a monochromatic bound like (2) for every fixed palette size, without hypotheses on the alphabet size or diagonal. Its independent product with the laws here also has that property. Sample the random map above. For each outside letter record the entire colour profile on $V$, with at most $q^{|V|}$ possible values. Conditional on the map there is a fixed positive probability of an identical profile on all outside slots. That common profile has a monochromatic tuple in $\mathcal D$. Sum over the fixed list before averaging over the map, using independence from the outside law and the second property for each tuple.

## 4. Checking the word input

**Sources.** The active fraction assertion follows from [Pálvölgyi, A nearcircumsphere-Ramsey theorem for solvable transitive configurations, Definition 9 and Theorem 11](https://arxiv.org/pdf/2608.10865#page=12) together with the passage to general groups by [Pálvölgyi, Transitive sets and Graham's radius conjecture, Lemma 3.1 and Proposition 3.4](https://hexagonmath.org/pdf/2611.00890v1#page=5). For that deduction first take a nearly fully active filling on the input orbit certified by a solvable group of position permutations. Then apply the solvable dense block theorem with one variable to that orbit of words. Concatenation multiplies active fractions, and the lengths and active counts are fixed by the theorems. Below is a direct check using the colour-profile proof of [parallel fillings §2](parallel-fillings.md), which itself uses the splitting idea of the second preprint. The amplification below follows its Proposition 3.4. This proof only invokes the [Kneser graph chromatic number, as proved combinatorially by Matoušek](https://kam.mff.cuni.cz/~ksemweb/clanky/Matousek-Kneser_comb_proof.pdf#page=1).

**Positive uniform fraction.** First change the induction goal of parallel fillings §2. For each fixed action we ask for a constant $\beta>0$ such that at every number of colours $r$ the length $L$ and active count $H$ are predetermined with $H\ge\beta L$. Here $H$ may depend on $r$. For ordinary substitutions on $k$ variables require a predetermined common multiplicity $d$ and $kd\ge\beta L$.

The order-two group acting regularly has this property. In strings of length $3r$ with exactly $r$ ones, the Kneser graph of their supports has chromatic number $r+2$. Two disjoint supports have the same colour. This gives $2r$ active positions, including both orientations of the interchange.

Here is the only change needed to run profiles with possibly different prescribed counts at different numbers of colours. Suppose $s$ intervals all use the same property with positive fraction $\beta$, on $k$ inputs with $d_j$ occurrences of each in interval $j$ of length $L_j$ (one input for a group filling). Choose the raw lengths and multiplicities backwards by the ordinary profile counts. Take a common multiple $D$ of the $d_j$. Repeat each raw word $D/d_j$ times and pad to the common length
$$
                    B=\max_j L_jD/d_j\le kD/\beta
$$
with fixed letters. These are deterministic expansions of the raw words. Pull back the colouring by the expansions before making the choices forwards. The profiles are still indexed by raw strings in future intervals and by inputs in earlier intervals. Thus every interval has the same number $D$ per variable and fraction at least $\beta$ independent of **both** $r$ and $s$.

For precision, the following checks follow the induction of parallel fillings §2.

* Pullback to an orbit preserves the fraction. Adding an orbit by composition multiplies the two lower bounds, since each inner interval now has identical length and active count. The number of orbits depends only on the action.
* Expanding permuted $k$-tuples preserves the fraction. Pairing two such tuples by the order-two exchange multiplies the fraction by at least the exchange fraction, since both tuples are used at each active exchange position.
* In the split (1) there with $k=m-1$ the new fraction is at least the product of the preceding-template and two-tuple fractions times $m/(2k)$. An active preceding slot uses all $m$ variables among its $2k$ inputs, once each, and every such input has the same multiplicity. There are only $m-1$ splits at that length.
* Passing from a point stabilizer to $S_m$ multiplies the two fractions. Specializing the distinct-letter substitution to the regular action of any finite group preserves its active fraction.

All lengths and counts in these operations were fixed before the input colouring. This proves the positive uniform fraction for each regular group action with no lower bound depending on $r$.

**Amplification.** Work in the regular action on a finite group $G$. Suppose a fraction $\gamma>0$ has been achieved for every number of colours. For an $r$-colouring reserve the length $s$ and active count $a$ for that assertion. In $s$ equal intervals first use the positive fraction $\beta$ by the expanded profiles above, with an extra right multiplier for each interval. More explicitly the inner words $Y_j(z)$ have length $B$ and degree $D$ with $D/B\ge\beta$. The colour on the concatenation of the words $Y_j(z_j)b_j$ is independent of every $z_j$ for arbitrary $b_j\in G$. This uses the profile over all $|G|^s$ right multiplier lists, applying right translation **after** expansion and padding. No group identity between the multipliers is needed.

Colour an outer string $(b_j)$ by the colour of the concatenation of $Y_j(1)b_j$. Take the promised outer filling in $g$. If its $j$th entry is $h_jg$, use $Y_j(1)h_jg$ throughout the corresponding inner interval. Every position there is active. If its entry is fixed at $b_j$, use $Y_j(g b_j^{-1})b_j$. This has the same effect on colour by the profile condition, and all its $D$ active slots are again left multiples of $g$. The active fraction is
$$
                \frac{aB+(s-a)D}{sB}
                       \ge\gamma+(1-\gamma)\beta.
$$
Iterating from $\gamma=\beta$ brings the fraction arbitrarily close to one with predetermined counts. Pull back to any transitive action by $g\mapsto g x_0$ as in parallel fillings. This proves the word input of §3.

## 5. The stronger density question

The corresponding assertion with all $l$ positions in any one set of marginal measure at least $\delta$ is a same-set hitting question. See [Hązła, Conjecture 4](https://arxiv.org/pdf/1811.09947#page=3) for powers with uniform marginals. [Costa, Theorem 1.1 and Corollary 1.2, v2](https://arxiv.org/pdf/2612.39308#page=2) gives the three-position result for general fixed marginals and an application to group translations in selected coordinates. This is not a four-position theorem. Nor can the sufficient maximal correlation condition quoted there be used directly on the matched-rectangle law, since the remaining three positions determine a missing position.

Here is a precise reduction of the density question in §1. It is enough for each finite group $G$, rational $0<p<1$, and $a_1,\ldots,a_l\in G$ to have same-set hitting on powers of
$$
                (U a_1^D,\ldots,U a_l^D),                        \tag{4}
$$
where $U$ is uniform in $G$ and $D$ is an independent bit of mean $p$. One can set $a_1=1$ by absorbing $a_1^D$ in $U$ and changing the remaining letters to $a_1^{-1}a_j$. Even just symmetric groups suffice.

In fact take the array of §3 with rows $w_j$. Use $G=S_m$ and $a_j w_1=w_j$ by position permutations. Evaluate $g\mapsto (g w_1)_1$. With $p=1-t$ the projected law (4) is exactly $(1-t)\mu+t\,\mathrm{diag}(\rho)$. Independently choose the maps $\psi_i$ of §2 on the outputs. Conditional on the chosen maps we have a common test on powers of $G$. Its density has mean the original test density, so the positive lower bound transfers by restricting to maps giving density at least $\delta/2$. Conversely (4) is itself an instance of the density question. In particular Costa's theorem yields the uniform version over varying factors and arbitrary skew marginals for three positions with (1), by using just one fixed law (4).

### A restriction to finite groups of order a power of two

[REDUCTION, provisional] The same sufficiency holds with only finite **2-groups** in (4), with no increase of the number of tested positions. We spell out the dependence on the certified substitutions of [Pálvölgyi, Lemma 3.1 and Proposition 3.4](https://hexagonmath.org/pdf/2611.00890v1#page=4). A certificate here is one group of position permutations sending the output strings on equivalent inputs to one another. We need the 2-group assertion about this group, not just solvability.

First, the finite group filling in parallel fillings §2 has a positive-activity certified analogue for each finite group. Make the following replacements in that induction, as in the cited proof.

* Use identity groups at length one. For the interchange use the two-letter list $(x,\sigma x)$ where $\sigma$ is that interchange. Its two positions can be exchanged.
* An orbit pullback commutes with position permutations. Under composition an outer certificate permutes equal-length inner intervals, and each aligned pair of inner intervals can be matched independently by its own copy of the inner certificate. On the earlier orbits match the inner intervals without moving the outer slots. On the added orbit the outer matches give identical inner input letters. In each case use the full wreath product of the inner and outer groups.
* Expand the symmetric action on $k$-tuples to ordinary letters, permuting whole intervals of length $k$. For a pair of tuples use the two copies of that substitution and permit their exchange. Equal unordered contents therefore have matched outputs.
* In the split (1) of parallel fillings, use the same paired substitution at all positions of the preceding certified substitution. Matching the preceding merged symbols matches the unordered contents, so all aligned pairs can then be matched internally. Each variable still occurs the same number of times. In the stabilizer step the outer certificate matches the orbit indices, after which the inner certificates match actual words. The regular case for a general group follows by using its list of elements in the distinct-letter substitution.

This proves the assertion with no reference to a colouring. All groups used are built from the trivial group and $C_2$ by finite direct products, subgroups, permutation images and wreath products, so have order a power of two. In particular one need not include the group of the input action within the certificate.

To raise the activity of a certified regular filling, fix an initial one $Y$ with activity $\beta>0$ and write $y=Y(1)$. In any certified regular filling of activity $\gamma$ replace an active output $a=h g$ by $ya$, and a fixed output $a$ by $Y(g a^{-1})a$. In the second case the block can be matched to $ya$ by the inner certificate, since right multiplication commutes with position permutations. Hence the wreath product matches the expanded strings and their activity is $\gamma+(1-\gamma)\beta$. Iterate and pull back to the transitive orbit of the row $w_1$ among rearrangements in §3. There is a filling of activity $\alpha>1-t$ with outputs $v_j$ on $w_j$ matched by a fixed 2-group $K$ acting on macropositions. View this also as permuting scalar positions in whole intervals. Write $a_j v_1=v_j$ with $a_j\in K$.

Use (4) for $K$ with $p=(1-t)/\alpha$. Evaluate $g\mapsto(gv_1)_I$ with a fresh uniform scalar index $I$ for each factor, shared over all $l$ positions there. No transitivity on scalar indices is needed. Conditional on $D=1$, averaging over $I$ yields (3) because the same $U$ permutes the positions in all rows. For $D=0$ the joint law is $\mathrm{diag}(\rho)$. This gives the required mixture. Condition on all the indices and projections when applying the putative density conclusion on $K$, using the same mean density argument as before.

This restriction is not a proof of same-set hitting for those groups. It isolates a sufficient input for $l=4$ and the other fixed lengths. In particular the palette proof of §3 cannot be used to replace that input.

## 6. Finite checks

[DATA] [check_dense_fillings.py](check_dense_fillings.py), seed 1157778, checked 728 padded inputs, 14,552 local words and 300 amplified fillings, including noncommutative examples where the order of right multiplication matters. The incorrect alternative failed in 11,244 tests. The program also checked 1,054 scalar atoms and 5,120 orbit samples in the reductions. It does not construct general certificates or settle the four-position density question.

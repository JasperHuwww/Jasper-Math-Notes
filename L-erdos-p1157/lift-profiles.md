# Coloured square statistics on Latin lifts

[PROOF, provisional hand proof for independent audit] This is a Latin-table consequence of the modelling part of [square profiles §§4–6](square-profiles.md). It requires no group structure and no supersaturation hypothesis on the base. We also obtain a sufficient randomization for the no-aspect-ratio result in [mixed lifts](mixed-lifts.md), using distributions with uniform ordered pairs instead of all permutations. The upper and lower profile comparisons are both uniform over all colourings, including after the random table is exposed.

## 1. Statement

Let $Q$ be any partial Latin table of order $m\to\infty$ and replace each cell by a prescribed **full** order-$r$ Latin table on copies of the three base vertices. In each block independently relabel one prescribed vertex class by a random permutation. Both the choice of class and the law may vary by block. Assume either of the following.

1. For distinct inputs the ordered images are uniform among all distinct pairs. For $r=1$ use the identity. There is no bound on $r$. If $r\to\infty$, independence across blocks can be weakened to twenty-wise by §8.
2. Each individual image is uniform and $\log r=o(m^2)$.

Fix a finite palette. Record the colour densities in units of $(mr)^2$ and the counts in each orientation of the ordered colour patterns on four cells of a matched square, normalized by $(mr)^3$. Include only actual complete squares. Repetitions may be included. Consider the following experiment entirely on $Q$.

* Assign to each base cell $e$ and each triple in $[r]^3$ any distribution $A_e$ of colours, depending arbitrarily on that triple. For densities take the uniform **independent** triple at each cell and average the resulting colour probabilities in units of $m^2$.
* For every nontrivial ordered complete base square, draw **seven independent** uniform tags in $[r]$. The two endpoints on each side get one each. The two matched cells use one common pivot tag. The two crosses use two more independent pivot tags **even if their base labels are equal**. Use the incident three tags in each cell and the corresponding $A_e$, drawing colours independently given the tags. Sum the resulting probabilities in units of $m^3$.

With probability tending to one the two sets of vectors, from all actual colourings and from all choices of $A$, are at distance $o(1)$ in both directions in the maximum norm. All limits and probabilities are uniform in the indicated deterministic data. Thus every fixed linear optimization, including any selection of the orientations, has the same value up to $o(1)$. The independent experiment has a bounded description at fixed accuracy when the tag sets are replaced by the classes used in §3. There is no needed lower bound on $|Q|/m^2$, where $|Q|$ denotes the occupied area.

The endpoint tags above are shared between the two cells using each endpoint. At the pivot it is essential to use the indicated rule. In a base intercalate the two crossed tags may differ. A deterministic colouring of the base has no such distinction.

## 2. Deterministic upper comparison

Use the following two tests of [transitive lifts §2](transitive-lifts.md) for all orientations.

* The diagonal estimate (2), allowing any fixed modulus tending to zero with the cut test $\mathcal C$. This cut test permits a product of an arbitrary global function on each endpoint with an arbitrary weight on the quotient cell. For the two diagonal inputs the other three tests may be arbitrary unit-bounded functions of their respective actual cells.
* The weighted discrepancy (4) there against every fixed product of the dual tests and vertex tests. Equivalently for three global vertex indicators, use the discrepancy of their joint mass above each occupied block from the product of their three separate frequencies. One may use the stronger absolute mean over blocks instead. All block averages here are in units of $m^2$.

The conclusion under these hypotheses is the direction from actual colourings to the independent experiment. We give details, since the argument does not require the base to be a group and does not have a collision error from intercalates.

For each indicator in each orientation take the diagonal projection onto the quotient cell and boundedly many endpoint colours, one colour per full endpoint. To do so start with no colours and average on those atoms. If the residual has $\mathcal C$ above $\epsilon$, a test using signs on the two endpoints and an arbitrary base weight witnesses the failure, by linearity in the three factors. Split by the signs. This gives an increase of squared energy at least $\epsilon^2$ in full units, with zero extension outside existing cells. The partitions are bounded since the energy is at most one. Under further refinements at the endpoints the residual has $\mathcal C$ at most $2\epsilon$: the refined residual is the old residual minus its projection on the refinement, and the projection preserves the test class by separate conditional expectations of the two unary tests. The diagonal estimate thus gives an arbitrarily accurate replacement stable on finer partitions as well.

At each stage use the conditional means at its starting endpoint classes. Apply the label partition procedure of [square profiles §4](square-profiles.md) separately at each base pivot vertex to all colours and pairs of the starting classes. Missing matched blocks give zero functions. In that proof the list-average absolute error bounds the error after further restriction to complete base squares, since their multipliers are in $[0,1]$. Each orientation refines just its pivot part. Omit the base-trivial squares of weight at most $1/m$ per orientation. A base pair with either cross missing carries no count.

For the bounded final partitions, apply the simplex separation argument of [square profiles (4)](square-profiles.md) with the tests from the second hypothesis. Extra products of vertex functions are allowed by multiplying individual generators. This gives nonnegative model colour masses adding up to the product of the three frequencies in every block and class triple. Use the telescope (5) there. At a fixed base cell the other three cells contribute the actual single-slot dual test, with missing positions already giving zero. Each cell has at most $m$ descriptions when fixed at one specified slot, so the frequency losses in (5) hold unchanged. The bounds for every stage can be applied to one model aggregated from the finest stage.

As in [square profiles §6](square-profiles.md), choose one common step with small change in model conditional diagonal means for every colour and orientation. For partial bases the averages of squared changes are in units of $m^2$, or equivalently include a null outcome for missing cells. Use the stage-end classes with their actual frequencies. They can be realized by a map on $[r]$ separately at every vertex since the frequencies are multiples of $1/r$. Given the incident classes, set the colour probability to the ratio of the model colour mass to the product frequency. For this choice of $A$ the fresh crossed label tags integrate to the two diagonal means. Replacing these by the starting means costs at most $2\sqrt{3q/s}$ per statistic for $q$ colours and $s$ steps, by Cauchy and the bound of $m$ descriptions. The remaining integrations give exactly the aggregated model calculation with the shared pivot. Choose the errors and the stage count as there. This proves the claimed upper comparison.

## 3. Random lower comparison

This direction only needs the independent one-point marginals, and no restriction on $r$. Fix a choice of $A$ independently of the relabellings. After lifting, colour each actual cell independently using its actual three tags in $A$. Each single slot has the uniform independent law on three tags in expectation over the relabelling and the sampled cell. Indeed given any two tags the missing tag in a random block is uniform for fixed choices of the other two. If the relabelled class is a prescribed input, use the inverse permutation and the Latin property. This proves the density identity in expectation.

At any nontrivial complete base square the four blocks are distinct. Sample the common pivot tag and two row tags independently. The two resulting column tags in the matched cells are independent uniform conditionally on these three tags by the same reasoning. Given those five, use the two as yet unexposed blocks at the crosses to get independent uniform pivot tags, even above a repeated base label. Thus every statistic in expectation is the specified one, up to base-trivial mass at most $1/m$.

For concentration, randomness may be grouped into independent units by quotient cell, including all the cell-colouring seeds in each unit. A base square uses four such units. Two independently sampled descriptions have intersecting sets of units with probability at most $16/m^2$ in full units by the slot bound. Hence each normalized variance is $O(m^{-2})$. The corresponding density bound follows directly. For fixed tolerance use a finite grid in the space of statistic vectors and select one deterministic choice of $A$ per occupied bin **before** randomization. The number of bins depends only on the palette and accuracy. Chebyshev and a finite union bound give simultaneous realizability to the indicated accuracy with high probability. Equivalently one can project the successful joint experiments down to the table randomness. This does not require a separate high-probability statement for every possible choice of $A$.

## 4. Two directions for a random internal matching

For case 2 of §1, [block moments §§1–3](block-moments.md) and [transitive lifts §§6–8](transitive-lifts.md) give the two hypotheses of §2. Those estimates are on the walks and discrepancies themselves and use no base square bound. This also handles case 1 with $r$ bounded, or on any subsequence with the indicated growth restriction. It remains to treat case 1 with both $r,m$ tending to infinity. We give an argument using two directions of each move.

Fix a pivot orientation. Use the partial walk of [mixed lifts §2](mixed-lifts.md) on ordered rectangles. At a base rectangle $B$ and base pivot $s$, let $P_{B,s}$ be the average of the tensor of the four matching permutations at a common uniform internal pivot value, as a pushforward from the source rectangle to its target $B^s$. Undefined moves give zero. Its adjoint is the reverse move. We ignore repeated-side rectangles of total mass at most $2/m$, and at most four pivots per remaining rectangle where two of the four blocks repeat. These exceptions are symmetric under reversal. For a fixed $B$ the remaining moves use disjoint sets of blocks as $s$ varies.

Fix a tensor type, with each internal coordinate constant or centred, and at least one centred coordinate. Mark one centred coordinate, consistently transported to the target by the swap. In its block the coordinate is carried from a source vertex to a target vertex by a matching with the pivot as parameter. Assign the move to the forward test if this block randomizes the source or the pivot. Otherwise it randomizes the target, so assign the move to the reverse test. The assignments are deterministic. For every move tested in its assigned direction, on its input type,
$$
             0\le P^*P\le I,\qquad
             \mathbb E(P^*P)\preceq (2/r)I.                        \tag{1}
$$
In the product of the two matching tensors let the internal pivot values be $a,a'$. Equality gives the identity with weight $1/r$. For distinct values the chosen component of the composition is a uniform conjugation in ordered-pair marginals of a fixed derangement if the source is randomized. Its expected matrix is $(\mathbf J-I)/(r-1)$ where $\mathbf J$ is all ones. This follows by fixing a source point and a distinct possible return point and summing the ordered-pair probabilities. If the pivot is randomized, the two inverse images of $a,a'$ are uniform distinct. For each fixed first image, the other matching then sends it back uniformly to another point by the Latin property. This gives the same expected matrix. The other three factors are independent of this block and have norm at most one. The chosen mean-zero coordinate therefore gives norm at most $1/(r-1)$ in that term. This proves (1).

In either assigned direction, at a fixed source state the sum of the tested $P^*P$ on the relevant sublist is a sum of independent contractions. In the reverse test this follows by indexing by the new source, because the reversed sublist is still deterministic. By the elementary trace estimate of [mixed lifts §4](mixed-lifts.md), its norm divided by $m$ has upper tail at $\delta$ at most
$$
     r^4\exp\{-t\delta m+(2m/r)(e^t-1)\}.
$$
Taking $t=\tfrac12\log r$ shows that the mean over source states of the normalized norms tends to zero in expectation, hence in probability. No union bound over the states is needed.

For any fields $u_B,v_B$ of the paired types with all internal norms at most one, the forward contribution to $\mathbb E_{B,s}\langle P_{B,s}u_B,v_{B^s}\rangle$ is bounded by the square root of that mean, by Cauchy. For the reverse moves interchange the fields and use the same estimate. This proves a simultaneous $o(1)$ bound, allowing arbitrary scalar weights of magnitude at most one inside the absolute-value bound. There are finitely many types and orientations.

For $h=\Box f$ with $|f|\le1$ all type projections have internal norms at most one and so does their image under the walk at each state. Test on that image. All nonconstant types thus have squared output norm $o(1)$ in total, by orthogonality under the swap. The constant type costs at most $\mathcal C(f)$ in squared norm by the sign insertion of [mixed lifts §2](mixed-lifts.md). Equivalently insert the sign of the internal mean of $h_B$, fix the second row and column, and separate the three other cell tests. This gives the diagonal hypothesis of §2 by [Theorem Q, Lemma 2](theorem-Q.md), valid also for partial matching input by zero extension.

## 5. The trilinear estimate using ordered pairs only

Keep the same hypothesis of two uniform distinct images, with $m,r\to\infty$. Let $U_y,V_z,J_s$ be arbitrary unit-bounded internal vectors at the three base vertices. We can centre $U_y$ since the remaining pair has uniform product law above each block. This costs a factor two. With $H_{s,y,a}$ the pushforward of the internal row at label $a$ to the internal column, it suffices to show
$$
      \sup_{\psi,U,V,J}
      \left|\mathbb E_{s,y,a}
          \psi_{sy} J_s(a)
          \langle H_{s,y,a} U_y, V_{Q_s(y)}\rangle\right|=o(1),   \tag{2}
$$
where $Q_s(y)$ is the base column and $\psi$ is any unit-bounded block weight, zero off the table. Square by Cauchy against $J$. On writing $z=Q_s(y),z'=Q_s(y')$, the result is bounded by the mean over $s,y,y'$ of
$$
       \left|\left\langle
          \mathbb E_a (H_{s,y,a}\otimes H_{s,y',a})
                (U_y\otimes U_{y'}),\, V_z\otimes V_{z'}
                                      \right\rangle\right|.       \tag{3}
$$
The diagonal $y=y'$ costs at most $1/m$. Otherwise both input coordinates are centred, so both output tests can be centred by projection without increasing their internal norms. Apply §4 to the two-coordinate walk from $(y,y')$ to $(z,z')$, marking the first coordinate. At either source, the blocks used at distinct $s$ are disjoint, and the same is true with the direction reversed. The trace dimension is at most $r^2$. The conclusion applies to (3) including the absolute value. Thus (2) holds even for the block weights chosen after exposure. This proves the second hypothesis of §2 and completes §1. In case 2 of §1 at bounded $r$ the earlier weaker statement for products of dual tests suffices. We have not asserted (2) of this section in that regime.

## 6. Consequences for four sets

**Supersaturation.** The conclusion for all fixed positive densities on the quotient, in any specified sum of pivot orientations, passes to the lift. Here is a direct proof in the model. For a fixed mark of density at least $\delta$ in the experiment let $P_e^i$ be its probability on averaging just the pivot tag in orientation $i$ at fixed endpoint tags. Trim the mark by requiring $P_e^i\ge\delta/6$ in each requested orientation. The total loss is at most $\delta/2$, by averaging on each pair of endpoints first. Independently sample one tag at each base vertex. The trimmed weights have expected density at least $\delta/2$, so with probability at least $\delta/4$ their density is at least $\delta/4$. Threshold them at $\delta/8$ and apply the assumed base bound. In each resulting ordered product replace both crossed weights by the corresponding threshold indicators $1_{\{P_e^i\ge\delta/6\}}$. This increases the product and removes any dependence on their pivot tags. The remaining five tags are independent even at an intercalate. In the experiment with seven tags, keep the same two trimmed arms and integrate each crossed tag afresh. This gives at least $(\delta/6)^2$ times that bound. Base repetitions cost at most $3/m$. Use §1 with a small density buffer.

**Which counts are recovered.** For a subtable let $N_7$ be the number of unordered four-sets on exactly seven vertices and $P$ that on six. The sum of the three ordered marked counts divided by two is $N_7+6P$ up to $O((mr)^2)$ for repetitions, since the seven-point multiplicity is two and the six-point multiplicity is twelve. If $r\to\infty$, the latter term is $o((mr)^3)$ with high probability, uniformly over marks. Indeed in the full lift above every nontrivial base square the fresh pivot tags agree with probability at most $1/r$ in the unconditioned experiment of §3, and base repetitions cost $1/m$. Markov on the total suffices. The same conclusion holds with arbitrary $r$ if the base has $o(m^3)$ intercalates. In these regimes the model captures the normalized seven-point count itself.

If the base has $o(m^3)$ intercalates, the profile of §1 also equals, up to $o(1)$, the set of profiles of actual base colourings. Sample one tag per base vertex and colours conditionally independently per cell as in [square profiles §5](square-profiles.md). Apart from the exceptional squares the seven tags are independent, and the same second moment argument applies. The other inclusion uses constant tag functions at each cell.

**A contrast at repeated labels.** If the base is the additive table on a Boolean group of growing order then *all* its nontrivial squares are intercalates. The base has $N_7=0$. In a lift as in §1 with $r\to\infty$, $N_7=(3/2+o(1))(mr)^3$ for the whole table, and every fixed positive-density mark has $\Omega_\delta((mr)^3)$ seven-point sets by the abelian input of [product steps §2](ramsey/product-steps.md) and the preceding estimates. This also distinguishes the ordered colour experiments. On the base, in each orientation the joint law is invariant under exchange of the matched and crossed pairs, by the other diagonal of the same rectangle. In the independent experiment, colour a cell by whether the pivot tag of one specified orientation is in the first half of $[r]$. The matched colours always agree in that orientation, while the two crosses disagree with probability tending to $1/2$. This gives a fixed discrepancy from every base colouring. The splitting of the two crossed tags cannot in general be omitted.

## 7. A deterministic limit independent of the block size

Suppose now that $r\to\infty$ as well as $m\to\infty$ and that the two deterministic hypotheses of §2 hold along the sequence. Then both directions of the profile assertion hold deterministically. Moreover we may use the union of the seven-tag models at **all finite tag sizes**, with no relation to the actual block size.

To see this, the diagonal estimate alone implies $o((mr)^3)$ actual intercalates. Take independent uniform signs on the actual pivot vertices and let $f$ on endpoint pairs read the sign of their label, with zero at holes. For a fixed block the expected normalized bipartite box fourth power is at most $4/r$. A product of four independent signs on distinct labels has mean zero. Repeated rows or columns cost at most $2/r$, and each of two possible diagonal equalities at most $1/r$ by fixing three endpoints. Thus the expected cut test $\mathcal C(f)$ is at most $(4/r)^{1/4}$, even allowing separate arbitrary unary factors in each block. Test $f$ on both diagonals and one on the actual matched cells. The expectation of this normalized count equals the mass of ordered squares with equal crossed labels. By the diagonal hypothesis this tends to zero (use Markov and boundedness for a general modulus). This proves the assertion, including when many base squares are intercalates.

For the converse to §2 take **any** model with any finite tag size. Independently sample a tag at each actual lifted vertex and a colour conditionally independently on each actual cell using that model at its base cell. Above each nontrivial complete base square there are exactly $r^3$ ordered lifts for the prescribed matching. Apart from the actual intercalates, the seven actual vertices are distinct, so their sampled tags are independent even if the two crossed labels belong to one base fibre. The expected statistics therefore differ by $o(1)$ from those of the model, with the same error at every tag size. Two sampled squares meet a common actual vertex at cost $O(1/(mr))$ by fixing that vertex, so the normalized variances tend to zero uniformly in the chosen model. This proves existence separately for every model, with uniform errors and no random host. Together with §2 this proves equality up to $o(1)$ with the union of the model families. In particular two such sequences over the very same bases have asymptotically identical profile sets even with arbitrarily different growing block sizes.

[DATA] [Local exact checks](code/check_codex_lift_profiles.py) include 4,944 centred return distributions using affine permutations at orders $3,5,7$. At base and block orders two, all 81 choices of the relabelled vertex classes give all 128 seven-tag words equally often in each orientation over the 16 relabellings. There are 124,416 sampled descriptions in these checks. Direct enumeration of unordered four-sets agrees on the 16 tested tables with one mixed prescription. These checks do not prove the uniform asymptotic statements.

## 8. Only twenty-wise independence at growing block size

The no-aspect-ratio assertion in case 1 with $r\to\infty$ holds when the permutations are only **twenty-wise independent across the blocks**. Retain the uniform ordered-pair marginal within a block. This proof replaces the exponential trace estimate in §4 by a fixed product estimate. In particular it applies when the random choices have dependencies on larger sets of blocks.

For a fixed state, direction and marked coordinate type let $G_i$ be the assigned $P^*P$ on its input type, with zeros elsewhere in its list of $m$ pivots. These are positive contractions on dimension at most $r^4$. For each five distinct indices they are independent, since the four underlying blocks at each of these moves are disjoint, and the five means are bounded by $(2/r)I$. For such indices
$$
     \mathbb E\|G_{i_1}\cdots G_{i_5}\|_{\rm HS}^2
                         \le r^4(2/r)^5=32/r .                    \tag{4}
$$
Indeed square in the unnormalized Hilbert–Schmidt norm and integrate the first matrix using $G_{i_1}^2\preceq G_{i_1}$, then the second and so on. For tuples with repeated indices use the operator norm bound one **before** any trace estimate. Expand the ordinary fifth power of the average. Its norm is the fifth power of the norm since the average is positive. Thus
$$
     \mathbb E\|m^{-1}\textstyle\sum_i G_i\|_{\rm op}^5
                           \le 10/m+\sqrt{32/r}.                   \tag{5}
$$
This suffices after averaging the states. Section 5 uses at most two blocks per move and the same proof applies. No net is needed for either test. Section 7 supplies the converse deterministically, or §3 uses at most eight blocks in a second moment.

The same calculation permits a mean upper bound $\lambda_r I$ in place of (1) when $r^4\lambda_r^5\to0$, or generally $r^4\lambda_r^d\to0$ with $4d$-wise independence and fixed $d$. For this variant both the four-coordinate and two-coordinate assigned comparisons are required. No claim is made for just twenty-wise independence if $r$ stays bounded.

## 9. Almost minimal support with one-point uniformity

There is a universal choice of laws on every prime-power order $r$ with **no** aspect-ratio restriction and support $r^{1+o(1)}$ as $r,m\to\infty$. The laws are fixed before the input tables, the axes to randomize or the marks. Here use independence between blocks. For every fixed $\alpha>0$ the support can instead be bounded by $O_\alpha(r^{1+\alpha})$ with a law independent of $m$ and only bounded-wise independence between blocks at growing orders. Uniform one-point marginals alone already require at least $r$ permutations in the support. We are measuring the support exponent, without a claim about a sharp multiplicative constant.

Identify each list with a field of size $r$. Take
$$
          \pi(u)=a u+b
$$
where $b$ is uniform and independent and $a$ is drawn from a fixed multiset of nonzero slopes. Require, for all nontrivial additive characters $\xi$,
$$
          \max\{|\mathbb E\xi(a)|,|\mathbb E\xi(a^{-1})|\}\le\eta .
                                                                    \tag{6}
$$
This suffices to replace $2/r$ in §4 (1) by $\lambda=1/r+\eta$. Indeed, condition on two different internal pivots in the product $P^*P$. In a source-randomized block the composition is $\pi D\pi^{-1}$ for a fixed derangement $D$. Given the actual input $x$, the old coordinate $z=\pi^{-1}x$ is uniform independent of $a$. The new coordinate is $x+a(Dz-z)$. The expected matrix is a mixture over $z$ of translation averages of norm at most $\eta$ on mean-zero functions by the first bias condition. The same holds for the reverse test when the target was randomized.

For pivot randomization, write $M_u$ for the original matching pushforward at $u$ in the tested direction. The two old pivot values are $u$ and $u+d/a$ with $u$ uniform independent of $a$ and fixed $d\ne0$. Against unit centred vectors $f,g$ the mean composition is tested by
$$
                   \mathbb E_{u,a}\langle M_u f,M_{u+d/a}g\rangle .
$$
Each vector field has zero mean in $u$ by the Latin property, and unit second norm. The second bias condition gives absolute value at most $\eta$ by applying the scalar translation estimate in each component and using Cauchy. These two arguments work with arbitrary prescribed Latin operations, including the inverse matching conventions, and require no relation between the operations and the field. This proves the claimed mean estimate. The concentration in §4 uses $\lambda$ instead of $2/r$, so it suffices that
$$
     \lambda\to0,\qquad m\log(1/\lambda)/\log r\to\infty            \tag{7}
$$
when $r,m\to\infty$, by taking $t=\tfrac12\log(1/\lambda)$. Equation (2) follows by the same two-direction proof as before.

Here are explicit sizes. For any length $s$ there is a multiset of that size with
$$
            \eta\le(r-1)^{-1}+C\sqrt{\log(2r)/s}.
$$
Sample independently and uniformly from the nonzero slopes. The two character means have expectation $-1/(r-1)$. For a real variable in $[-1,1]$ the second derivative of its log moment generating function is the variance under the tilted law, at most one. Exponentiating after centring gives two-sided deviation of the sample mean at level $u$ at most $2\exp(-s u^2/2)$. Apply this to both real and imaginary parts and take a union bound over the two lists of characters. Thus
$$
             s=\left\lceil \log^2(2r)\,r^{1/\sqrt m}\right\rceil
$$
satisfies (7) with support of the permutation law at most $rs$. Bounded $r$ with independent draws is covered by case 2 of §1. For the alternative fixed-power version take $s=\lceil r^\alpha\rceil$. For example one can use any fixed integer $d>4/\min(1,\alpha/2)$ and $4d$-wise independence in §8 for both orders growing.

This choice avoids the fixed-character obstruction to pure translations in [block moments §5](block-moments.md). We have not shown that the pure translation law has the same conclusion for unrestricted sizes.

## 10. The same support exponent at all orders

One can keep the uniform cyclic shift at arbitrary order $r$ by first applying a permutation from a short list. This dispenses with the field assumption in §9, with identical support and independence conclusions. For $r\ge2$ identify the lists with $\mathbb Z/r$. Write $L_d$ for translation and take
$$
                        \pi=L_b f,
$$
where $b$ is uniform and independent, and $f$ uniform on a multiset of $s$ permutations. For the associated pushforward matrices use the same letters. Write $1^\perp$ for the mean-zero subspace. The required conditions on the multiset are
$$
 \begin{split}
 \max_{z\ne z',\,\xi\ne1}
        |\mathbb E_f \xi(f(z')-f(z))|&\le\eta,\\
 \max_{d\ne0}
       \big\|\mathbb E_f f^{-1} L_d f\big|_{1^\perp}\big\|_{\rm op}
                                                &\le\eta .         \tag{8}
 \end{split}
$$
In the first maximum $\xi$ ranges over cyclic characters. For a fixed derangement $D$ and input $x$ the return is $x+f(Dz)-f(z)$ with $z$ uniform independent of $f$. Thus the first estimate works in any source-randomized block. In a pivot-randomized block the old pair is $u,f^{-1}L_d f(u)$ with $u$ uniform independent of $f$. The second estimate applies to the two centred fields from §9. Thus the conclusions of §§4–5 hold with the same $\lambda=1/r+\eta$.

For completeness there is a multiset satisfying (8) with $\eta\le 1/(r-1)+C\sqrt{\log(2r)/s}$ at **every** $s$. Take independent uniform permutations in the list. The first estimate follows by the scalar argument of §9 and a union bound over fewer than $r^3$ choices. For the second, the mean of each conjugate on $1^\perp$ is $-I/(r-1)$ by uniform conjugation of a derangement. Subtract the mean, divide by two and use the self-adjoint dilation on the direct sum of two copies of $1^\perp$. Each resulting independent centred contraction $V_i$ satisfies for fixed Hermitian $C_0$ and real $t$
$$
    \mathbb E\operatorname{tr}\exp(C_0+tV_i)
           \le e^{t^2/2}\operatorname{tr}\exp(C_0).
$$
Indeed for a realization the trace on the left before averaging, as a function $h(t)$, has $h''(t)\le h(t)$ by the differentiation and chord argument of [mixed lifts §4](mixed-lifts.md), using $V_i^2\preceq I$. For $t\ge0$, integrate this inequality against $\sinh(t-u)$ over $0\le u\le t$ and average, noting that the first derivative at zero has expectation zero. Use $\cosh(t)\le e^{t^2/2}$ and replace $V_i$ by $-V_i$ for the other sign. Iteration and the largest eigenvalue of the sum of dilations give a tail $2(r-1)\exp(-s u^2/8)$ for the operator deviation of the original average at $u$. A union bound over the shifts, together with the scalar estimates using a sufficiently large $C$, proves existence. There is no union over Latin blocks or even over derangements.

In particular for arbitrary orders $m,r\to\infty$ the randomization can use a uniform cyclic shift with just $o(\log r)$ additional bits of entropy per block. The multiset may be chosen using only $m,r$. The shifts and list choices together can also use the bounded-wise variant with the fixed-power sizes of §9. The multiset existence proof is probabilistic. No efficient deterministic construction of the lists is asserted.

[DATA] The [same checker](code/check_codex_lift_profiles.py) also verifies the two list identities at orders $3,4,5,6,8,9,10$, with 675 source displacement tests and 4,290 pivot pair tests. These check the change of variables, not the existence estimate on the operator norms.

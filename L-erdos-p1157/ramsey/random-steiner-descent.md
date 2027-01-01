# Arbitrary Latin fillings in a randomly relabelled Steiner extension

[PROOF, provisional hand proof for independent challenge.] The seven-tag experiment, rectangular walk and assigned directions come from [BES lift profiles §§1–5,7–8](../lift-profiles.md) and [mixed lifts §2](../mixed-lifts.md). The approximation by a short list uses the ideas of [universal colours §§3–4](../universal-colours.md). Here the base blocks are unordered, with six possible orders of each Latin table dependent. We include the sail profile, keep the same colours across all roles, and control the **mean absolute** error over individual base configurations. A low-description approximation to a spoke test after averaging the transversal block is useful for all three conclusions together. Finite checks are separate from the asymptotic argument.

## 1. Statement

Use the construction in [Steiner descent §1](steiner-descent.md) at $n,m\to\infty$ in any relative sizes. Prescribe **arbitrary** full Latin tables above the base blocks and arbitrary systems inside the point fibres. Choose in advance one of the three parts at each base block, possibly differently for every block. Relabel that part by a uniform permutation of its $m$ elements, independently across the unordered blocks. No condition (Q), (H) or mixed (C) on individual inputs is required.

With probability tending to one the following assertions hold simultaneously for every colouring of the resulting system in any given fixed finite palette. The error bounds are uniform over the deterministic data.

* There is a model of probability vectors $F_e$ on three independent uniform tags in $[m]$ per base block, preserving each block's exact marginal vector. As in Steiner descent draw a tag once at each base point and then draw the base colours independently conditional on these tags.
* For every seven-point set of four base blocks, compare the model's word law with the empirical law among its $m^3$ lifts. For each of the six designated splits of a base Pasch, compare the model **with the two occurrences at the permitted split sampled independently** with the corresponding $m^3$ lifts. The sum of all these unhalved $\ell^1$ errors divided by $n^3$ tends to zero. The same model works throughout. The number of actual Pasches is $o((nm)^3)$.
* The conclusions of Steiner descent §§4–5 hold, including (6) with only seven-point configurations upstairs, for arbitrary forbidden lists per base set, even ones chosen after the experiment. Complete fixed-palette subcubic avoidance is equivalent in both directions. The assertion includes density objectives on partial colourings with blanks. No assumption is made on the base counts.
* Conversely the profile comparison in mean absolute error is attainable from any such family of probability vectors, even on arbitrary finite tag spaces with one law per base vertex, by colouring the actual system. Here the marginal errors too are in mean. This gives an independent description of the attainable profiles with the indicated split convention. The actual statistics need not be the same as those of a colouring of the base itself.

Throughout we only prescribe words above four **different** projected blocks. All other sets have total weight $O(n^2m^3)$ as in Steiner descent. The distinction between one-word frequencies with seven independent tags and the six-tag base law of a Pasch is essential.

## 2. A weighted rectangle estimate

Make three copies of the vertex set and form the partial Latin table of all six orders of transversal blocks, retaining the corresponding base orders. Use uppercase names for full points such as $X=(x,i)$, and lowercase for their base points. A fixed pivot $S=(s,a)$ defines the partial matching $M_S$ from the first to the second copy. Its base movement is the matching $M_s$ of the ordered base table. Use normalized uniform averages and zero extension at holes. Set
$$
 \mathcal C(f)=\sup_{U,V,\psi}
       |\mathbb E_{X,V'} f(X,V')U(X)V(V')\psi(x,v')|,
$$
with all functions real unit-bounded. Here the test $\psi$ depends on the two base points, with no tag dependence.

With probability tending to one the following holds uniformly for all real unit-bounded inputs, including **every** weight $\lambda(x,v,s)$ on base descriptions,
$$
 \left|\mathbb E_{X,V,S}\lambda(x,v,s) f(X,V)
       g(M_S^{-1}V,M_S X) a(X,S)b(V,S)\right|^8
                         \le\mathcal C(g)+o(1).                    \tag{R}
$$
Either crossed position can be used as $g$, since the other base pair is determined by the pivot and this one. This includes excluding repeated projections, selecting an arbitrary sublist of valid diagrams or imposing a sign per diagram. The positions of the other points in the diagram are all determined in the base by $x,v,s$.

Here are details on the stronger weight and the dependence of the six orders. Cauchy in $X,V$ removes $f$, leaving the two-pivot average of a cut test on the product of two moved copies of $g$, **each multiplied by its own copy of $\lambda$**. Bound cut by box norm and use Jensen to the fourth power. Write $h=\Box g$ for the four-corner product, $B=(x_1,x_2,v_1,v_2)$ for the base rectangle, $B^s$ for the moved base rectangle (undefined gives zero), and $P_{B,s}$ for the average over $a$ of the four internal permutation pushforwards, from $B$ to $B^s$. Then the eighth power is at most
$$
   \mathbb E_B\left\|\mathbb E_s
     \left(\prod_{\alpha,\beta=1}^2\lambda(x_\alpha,v_\beta,s)\right)
                                P_{B,s}^*h_{B^s}\right\|_2^2 .     \tag{2}
$$
The two pivot averages in the square are independent. In particular no splitting of the base multiplier into unary tests on $X,V$ was used. Any scalar of absolute value at most one depending on $B,s$ is allowed in the remaining operator bound. The constant component costs at most $\mathbb E_B|\mathbb E_{\rm internal}h_B|$ by contraction and the base partial involution. This is at most $\mathcal C(g)$ by inserting the sign of that mean, then fixing the second full row and column.

For the other components use the orthogonal tensor types constant or centred in each internal coordinate, transported by the fixed swap of the two axes. Drop moves on which the four source or four target base names are not distinct, or the four underlying unordered blocks are not distinct. The cost in averaged absolute bilinear forms is $O(1/n)$. Indeed source repetitions cost $O(1/n)$ and the base moves are partial involutions. At distinct sources, two used blocks can coincide only if $s$ completes a pair of the four base names, costing at most six pivots.

For a nonconstant type designate one centred coordinate at the source, transported to the target. For every remaining move use the forward direction if this block randomizes the source name or pivot. Otherwise use the reverse direction, where its source name is randomized. Fix a direction and index by its source $B$. For a pivot in its assigned list let $G_s=P_{B,s}^*P_{B,s}$ on the corresponding input type, zero otherwise. For the reverse list use the reversed movement as $P$. The choices of direction and all exclusions depend only on the base data. We have
$$
                 0\le G_s\le I,\qquad
                  \mathbb E G_s\preceq (2/m)I.                     \tag{3}
$$
In the product of two moves at internal pivots $a,a'$ equality costs $1/m$. Otherwise in the designated coordinate randomizing the source conjugates a derangement by a uniform permutation. Randomizing the pivot chooses two distinct internal pivot inputs uniformly in order, and by Latin uniqueness the return of a fixed point is uniform off itself. Both give norm $1/(m-1)$ for the expected action on the centred coordinate. The other three factors are independent of this block and have norm at most one. This proves (3).

At a fixed source, two different pivots can reuse an unordered block. Each of the four blocks of a move contains exactly one of the four source names, by the exclusions, and can recur at most once with that source name, with the other non-source name as pivot. Even the cruder bound of three possible pivots per fixed block suffices. Thus among ordered five-tuples of pivot indices an $O(1/n)$ fraction contains a repeated index or shared block between two nonzero moves. The other nonzero terms are independent. As in lift profiles (4), for five disjoint moves
$$
      \mathbb E\|G_{s_1}\cdots G_{s_5}\|_{\rm HS}^2
                      \le m^4(2/m)^5.
$$
Use unnormalized Hilbert–Schmidt norm and integrate from the outside of the squared product, using $G_s^2\preceq G_s$. Take operator norm at most one on the exceptional tuples **before** any dimension cost. Expansion of the fifth power of the positive average gives
$$
         \mathbb E\|\mathbb E_s G_s\|_{\rm op}^5
                           \le O(1/n)+\sqrt{32/m}.                 \tag{4}
$$
Hence the mean over sources of the operator norms tends to zero in probability, for the finitely many direction and type choices. In a bilinear form with fields of internal norm at most one at each state, Cauchy on each assigned direction bounds its contribution by the square root of that mean, even with arbitrary scalars of absolute value at most one. Reindex reverse moves using the partial involution. Test against the output field itself, whose norm is at most one at each state. This proves that the nonconstant terms of (2) are $o(1)$ and proves (R).

## 3. Global unary tests and comparison on the matched diagrams

For a field of triple densities $D_e$ above unordered base blocks use
$$
    \mathcal T(D)=\sup_{\psi,U,V,W}\left|
      n^{-2}\sum_{(x,y,z)}
       \psi(x,y,z)\mathbb E_{i,j,k}
           D_{xyz}(i,j,k) U(x,i)V(y,j)W(z,k)\right|.              \tag{5}
$$
The sum includes all six orders, permuting $D$ accordingly. Every factor is real unit-bounded. Thus $\psi$ may select any order, and the unary factors are global on full vertices. For a colour write $w_e=\nu_e1_{\rm colour}$ and use $F_e$ for its model coordinate. Section 5 will construct a single model with $\mathcal T(w-F)=o(1)$ on all colours and additional spoke tests.

We first show that (R) and (5) with this error suffice on the matched diagrams, with mean absolute error. In (4) of Steiner descent sum over the ordered base diagrams with arbitrary coefficients bounded by one and denominator $n^3$. All base selections and coefficients are allowed in (R). The two crossed pair projections $p(X,V)$ and $q(U,Y)$, actual or model, are bounded by one and their actual-minus-model differences have $\mathcal C=o(1)$ by (5), using the constant unary on the leaf. At holes extend by zero.

Approximate each actual projection to $\mathcal C$ accuracy $t$ by a sum of the form
$$
           \sum_{a,b\le L}c_{ab}(x,v)1_{R_a}(X)1_{S_b}(V),
$$
bounded by one with $L=L(t)$ fixed. Average on the base pair and two global vertex partitions. If the test fails, split by the two witnessing unary signs, gaining at least $t^2$ in squared energy since the base coefficient is already measurable. Apply (R) twice to replace the two actual crosses in the weighted sum by these approximations at cost $O(t^{1/8})+o(1)$, dividing differences by two.

Expand the two sums. For each term, replace the first matched arm using (5). Indeed fix the **base** row $u$ of the second arm. Given $s$, its base column $v$ is then known. Its integral against its two prescribed endpoint classes is one bounded function of $(s,a)$, where $a$ is the pivot tag. All coefficients left are functions of the first base block at this fixed $u$. Its other two tags are tested on their own global classes. There are $n$ choices of $u$, absorbed by the extra factor $1/n$. The second replacement works with the first base row fixed and its model arm integrated. Thus the cost is $o_t(1)$.

For bounded model arms each change at a crossed pair costs at most its $\mathcal C$ error. For example fix the base pivot, its tag and the two tags at the opposite cross. The two remaining free full points determine the base arms separately given that pivot. The opposite cross value and the arbitrary description weight are a scalar on the two free **base** points. Thus undo the step approximations and replace the actual projections by the model projections. Send $t$ to zero. Choosing signs separately on the base descriptions gives the mean absolute conclusion. Every permitted split has a representation of this form. There are boundedly many orders and words. In particular the proof does not treat the designated leaf and the pivot as interchangeable.

The Pasch collision argument of Steiner descent §5 also works with (R). The random sign board at the leaf has expected cut test $\mathcal C$ at most $(3/m)^{1/4}$, by taking a separate cut upper bound within each block and then averaging. Keep only the base descriptions with a possible collision. This proves the claimed $o((nm)^3)$ actual Pasch count, adding the exceptional projections of total weight $O(n^2m^3)$.

## 4. A list for spoke factors at arbitrary aspect ratio

A sail has a transversal at $X,Y,Z$ with base points forming an ordered block $x,y,z$, and hub $H=(h,a)$ outside these three fibres. Each spoke reads its two incident points and the unique leaf supplied by its table. In (3) of Steiner descent average over base transversals and hubs in $n^3$ units with an arbitrary weight $\lambda(h,x,y,z)$ of absolute value at most one, zero off valid diagrams. Every spoke projection depends only on its two full incident points, since the base block and its orientation at the incident pair are known. Any assignment of word slots to the blocks can be made by summing a bounded number of ordered versions. In particular variable orders of a given base block can be absorbed in $\lambda$.

At fixed $H$, replacing the actual transversal by its model costs at most (5) on summing with this weight, since the three spokes give three unary factors. Approximate the bounded model transversal in $\mathcal T$ at tolerance $t$ by a step function $K$ on the ordered base triple and three global vertex partitions of at most $L=L(t)$ parts each, with coefficients in $[0,1]$. The same energy argument as §3 works with three unary signs. This approximation only has to be made in the integral. The cost before and after the spoke changes is at most $2t$ by fixing $H$.

Consider the coefficient at the first spoke after this approximation. With the two other projections $G,J$ arbitrary in $[0,1]$, it is a bounded function of $H,X$ alone,
$$
 D(H,X)=\frac1n\sum_{y:\ z=x*y}
       \lambda(h,x,y,z)
             \mathbb E_{j,k}
                K(X,(y,j),(z,k))G(H,(y,j))J(H,(z,k)).             \tag{6}
$$
Sum only over ordered blocks, so $y\ne x$ and $z$ is the third point. Projections may be extended by zero as needed. For each fixed $L$ and fixed accuracy $\eta>0$, all such functions admit a deterministic list of approximants, bounded by one, of log size
$$
                               o(n^2m),                            \tag{7}
$$
in mean absolute error at most $\eta$ on independent uniform $H,X$. This uniformity includes the base weights. The list depends on the base but does not know the Latin fillings or the random choices.

To see this put $r=\sqrt{\min(n,m)}$ and $\theta=\sqrt{r/n}$. Include base points in two lists $I,J'$ independently with probability $\theta$, using independent coins on each list. In (6) keep $y\in I,z\in J'$ and divide by $\theta^2$. For fixed $x$, the map $y\mapsto z$ is injective, so these pair indicators are independent at different summands, also if the roles of the same two names are reversed. The approximation is unbiased with variance at most $1/(n\theta^2)=1/r$ at each input. There is a sample with both list sizes at most $4n\theta$ and mean absolute error at most $4/\sqrt r$ by Markov. Clip to $[-1,1]$ after approximation.

Besides the two lists and global partitions, store the following numbers to fixed precision.

1. Store the coefficients of $K$ indexed by the base block order and three class indices, $O_L(n^2)$ numbers.
2. For every full $H$, selected $y$ and class $b$, store $\mathbb E_j 1_b(y,j)G(H,(y,j))$ with the indicator of the second partition. Use the same rule for selected $z$ and the third partition with $J$. This costs $O_L(n^2m\theta)$ numbers.
3. For each selected ordered pair $y,z$, $x$ is determined. Store the weights for the $n$ choices of $h$. This costs $O(n^3\theta^2)=O(n^2r)$ numbers.

The partitions need $O_L(nm)$ bits. All four costs are $o(n^2m)$, including the last since $r/m\to0$. To justify fixed precision, after expansion in the two class indices each term is a sum of at most $L^2$ products of four numbers in the unit ball. Rounding to mesh $\delta$ in that ball changes the term by at most $4L^2\delta$. The **average** rescaled number of selected summands is bounded by $|I||J'|/(n^2\theta^2)\le16$ since each ordered pair determines at most one $x$. This gives the required precision depending only on $L,\eta$. Clipping cannot increase the error to the original target. The same list bound holds at the other spokes. In testing a root colour the approximation costs at most $\eta$ on each of the actual and model sides. This is because the actual pair projection of a colour is at most one, as is the corresponding model projection. The error need not be controlled pointwise or on a singular law on all three points.

## 5. One simultaneous choice of all colour models

Here is the only use of full uniform permutations beyond the ordered-pair calculation of §2. For a test $D$ on potential transversal triples, interpreted as a field on the base blocks with the tags in a fixed order, put
$$
    \mu(D)=n^{-2}\sum_e\mathbb E \nu_e D_e,\qquad
    \mu_0(D)=n^{-2}\sum_e\mathbb E D_e ,
$$
where $e$ ranges over **unordered** blocks and the internal coordinates are independent uniform. Each actual triple has mass $1/(n^2m^2)$. At every fixed accuracy form a deterministic list $\mathcal L$ consisting of

* the signs testing (5), adding the six ordered contributions at a single unordered block,
* the lists of §4 pulled back along a spoke's two incident points, summing over the six orders of the root to read hub, hit and leaf.

These tests have absolute bound 6 and log list size $o(n^2m)$. For (5) there are only $O(n^2+nm)$ sign bits. For a spoke each ordered incident pair determines its root block, so the sum over unordered roots of the six terms gives exactly the ordered-pair sum, with no factor of six lost. Include negatives.

For any deterministic bounded test $A$, $\mathbb E\mu(A)=\mu_0(A)$ because each individual tag triple has probability $1/m$ of being occupied. A transposition in a single permutation changes the integral by at most $4\|A\|_\infty/(n^2m)$, since only $2m$ entries can move. Expose successive images in the independent permutations and couple continuations of two possible choices by a transposition. The resulting bounded differences inequality gives
$$
 \Pr(|\mu(A)-\mu_0(A)|>u)\le
             2\exp(-c u^2 n^2m/\|A\|_\infty^2)                    \tag{8}
$$
for nonzero tests. There are at most $n^2m$ exposures. Thus any deterministic list of bounded tests of log size $o(n^2m)$ has uniform discrepancy $o(1)$ in probability.

For completeness, adapt the projection argument of universal colours §4. On all potential transversal triples start with uniform palette probabilities. Given the actual colouring $f_c$, if a current field $F$ has $|\mu((f_c-F_c)D)|>\xi$ for some colour and listed test, add the signed multiple $\xi D/36$ in that colour coordinate to $F$ and project each probability vector to the simplex in Euclidean distance. The sign is that of the discrepancy. The integrated squared distance to $f$ under $\mu$ drops by at least $\xi^2/36$, by projection and $\mu(D^2)\le36$. The initial distance is at most two. All possible terminal fields are therefore a deterministic family with log size $o(n^2m)$ at fixed $\xi$. Apply (8) to their products $F_c D$. On that one high-probability event, **every** actual colouring admits a single field satisfying
$$
                  |\mu(f_c D)-\mu_0(F_c D)|\le \xi+o(1)             \tag{9}
$$
for every listed test and colour. The terminal field may depend on the colouring and all the permutations. No union bound over actual colourings was taken.

By (5) with constant vertex tests and arbitrary base signs, the mean $\ell^1$ error of the marginal vectors in $n^2$ units is $O_q(\xi)+o(1)$. Apply the blockwise coupling correction of Steiner descent §2. The integrated error under $\mu_0$ is at most this much, so (9) holds with error $O_q(\xi)+o(1)$ on the corrected fields. This is the single choice promised in §3.

For the sails, now take $K$ as in §4 from this very field, approximate each of the three completion functions (6) on its own list, and telescope the three spokes by (9). The total error in $n^3$ units is at most $2t+6\eta+O_q(\xi)+o(1)$, including the first transversal change. This holds uniformly over $\lambda$, giving mean absolute error. All tolerances can be fixed before taking a size limit. In §3 choose the required cross accuracy first, and in §4 choose $t$ and hence $L(t)$ before $\eta$. Then choose $\xi$ small enough for both arguments and let the orders grow. Slow diagonalization gives the simultaneous $o(1)$ statement. In particular there is no dependence of the needed number of classes in (6) on the complexity of the final field $F$.

## 6. Consequences and the reverse direction

Apply [Steiner descent (5)–(6)](steiner-descent.md) to the resulting field. For every base Pasch all six split descriptions enter, which is why the mean absolute comparison and the sum over the six splits are sufficient. The lifted all-colour Pasch count is negligible by §3. Hence the lower bound on the lifted **seven-point** count applies even if the only available lower bound in the base is on the weighted count. Pullback and concentration of the rounded base colouring are unchanged.

Conversely, fix the actual system with a negligible total collision count and prescribe an arbitrary model on finite vertex spaces. Sample the model tag of every actual point independently using its base vertex's law. At each actual transversal block sample a colour independently given the point tags using its base probability vector. For any one diagram without collisions the expected word is the desired independent experiment. A collision costs at most its frequency. Among two independent uniform lifts of the same prescribed diagram, the chance of any shared actual point is at most $49/m$, because each of the seven positions has uniform individual marginal on its fibre by Latin uniqueness. For a sail choose the hub and a uniform transversal. For the other diagram choose the pivot and one endpoint of each arm uniformly, then use that the two inputs at each cross are independent uniform. Thus the variance of each empirical word probability is $O(1/m)$, since disjoint lifts use independent variables. The same argument for one block gives $O(1/m)$ variance. Average the absolute errors by Cauchy and sum over the fixed palette. Some realization has mean absolute error $o(1)$, uniformly in the chosen model spaces and laws. This last assertion needs no uniform event over the prescriptions once the host has the stated collision bound.

The argument establishes an aggregate law. It does not assert small error on each prescribed base set for arbitrary fillings. For full uniform permutations the concentration in (8) is sufficient. Mere pairwise uniform images do not supply that estimate by the argument here. No unrestricted BES or fixed-palette Steiner theorem follows without the corresponding base bound.

## 7. A different argument for bounded fibres

Suppose now that $m$ is fixed, including $m=1$. The permutations can be independent with just **uniform single images**. The following weaker comparison suffices. For any fixed bounded number of predetermined bounded additive statistics of the word laws in §1, arbitrary weights per base description are allowed but these weights must be fixed **before** the random choices. Each statistic sums in $n^3$ units. One may also prescribe any bounded number of analogous marginal statistics, in $n^2$ units. In a split description one may insert the indicator that the two tags at the designated point are equal, or the indicator that they differ. These indicators refer to the **physical tags in $[m]$** on both sides. The actual and independent attainable statistic sets have distance $o(1)$ in both directions in probability, uniformly over the prescribed data. This does not claim the mean absolute conclusion of §1 at bounded $m$.

Here is a short proof, related to [thinned profiles §§1–3](../thinned-profiles.md). Treat each base block as one object with $m^3$ potential internal triples. For every coordinate of this list its random density $\nu_e$ has mean one, the entries within one object may be dependent and the different objects are independent. In each statistic the summands use four distinct objects and are multilinear in the fields $w_{e,c}$, bounded by the fixed constant $m$. In detail, integrate the product of four such densities under the seven independent uniform tags with any indicated equality filter. Every valid assignment contributes $m^4/m^7=1/m^3$, the correct weight per actual lift. The independent statistic instead uses $F_{e,c}$ in these four slots. In particular a designated split conditioned to differ is counted with its original probability, with no division by $1-1/m$.

There are $O(n)$ completions at each root block and $O(1)$ with any second specified block. For the matched diagram two arms determine the two crossed pairs. The two crosses also determine the arms by pairs, and an arm and a cross give the pivot and one endpoint of the other arm. For a sail the transversal and one spoke determine the whole diagram for each assignment of roles. Two spokes determine the hub and their two hits, hence the transversal. These bounds include the bounded number of possible splits, orders and placements. The one-root bound also follows by choosing the hub or one more hit in a sail, or one more endpoint or pivot in the other diagram.

At a distinguished slot write its dual coefficient as $1/n$ times the sum over completions, leaving the three root tags fixed. The remaining integrations and all scalar weights are bounded in terms of $m$ and the tests. The resulting fields on potential root triples have a deterministic bounded list of approximants at any fixed mean absolute accuracy in $\mu_0$, with log size $o(n^2)$. Indeed in each of the three remaining roles sample objects independently with probability $p=n^{-1/4}$. Retain terms with all three samples present, dividing by $p^3$. For fixed root and tags the estimator is unbiased with variance $O_m(1/(np^3))$. Each summand shares a sampled object with $O(1)$ other terms there, by the two-object bound, and the inflated joint moment is at most a constant times $p^{-3}$. Thus average absolute error tends to zero. A choice with $O(pn^2)$ sampled objects and small average error exists by Markov. Store the sampled object names and their boundedly many values per internal triple. For telescoping between actual colours and arbitrary probabilities, round the fields to a fixed mesh **before** the sampling, at arbitrarily small original cost. Clamp the output to the bound of the original coefficient. All rules defining the base summands, including any equality filters, are predetermined. This proves the list bound. The error under $\mu$ is at most $m$ times the error under $\mu_0$. Include prescribed linear tests as well.

Use §5 with this list and concentration from independent blocks of contribution $O_m(1/n^2)$, giving exponential tails with speed $n^2$ at fixed accuracy. In (9) the tests are now indexed on unordered roots with their physical tags. By telescoping one slot at a time this gives the upper direction with a single field for all listed statistics. No marginal correction per individual base block is claimed in this argument.

For the other direction, for a prescribed field $F$ colour each actual triple independently conditional on the fillings according to its $F$ at the physical tags. Independence across blocks and $\mathbb E\nu_e=1$ give the exact expected values. In a normalized statistic each base block affects at most $O_m(1/n^2)$, grouping its colouring seeds into the same unit, hence the variance is $O_m(1/n^2)$. A fixed mesh in the bounded-dimensional statistic space and one representative per nonempty bin, chosen before the randomness, suffice for the uniform existence assertion. Let the mesh decay slowly. This proof includes deterministic tag rules without any rounding.

## 8. Checks

[Exact tests](check_random_steiner_descent.py) verified the signed weights inside the eighth-power calculation for 64 arrays, the possible overlap of pivot lists for 6,869 source-pivot choices, both forms of the centred return on 34 pivot pairs, and the variance for 114,688 samples of the two independent selectors. A binary internal Latin experiment over both shapes, all $3^4$ chosen-coordinate lists and all $2^4$ relabellings gave 20,736 lifts and exactly the seven-tag law in expectation. The last experiment is for the Latin incidence calculation only, without an order-two Steiner system. These are finite checks of inputs, not a proof of uniform approximation.

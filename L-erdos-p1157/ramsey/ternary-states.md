# Arbitrary three-colour tables with bounded state complexity

[Local proof modulo finite vector Ramsey and multidimensional density Hales–Jewett, provisional, priority independent review]

## 1. Statement

Take the full binary projective Latin lift of [ternary repetitions §1](ternary-repetitions.md). There are at most $q$ states per fibre for fixed $q$. Within each state, one shared ternary reading per incident base line has uniform pair marginals on every two distinct lines. Predict the block colour from the two input states and their respective readings for the joining line. Allow **arbitrary** three-colour tables for all pairs of distinct fibres and states, including absent colours. Write $e$ for the mean error on uniform ordered distinct base points and independent actual inputs, and $s$ for the probability of a monochromatic sail with a uniform external base centre in the sample of that note. Then for sufficiently large base dimension
$$
                              s+3e\ge\eta_q>0 .                         \tag{1}
$$
This drops every entry-count hypothesis of [ternary prices](ternary-prices.md) at the cost of the state bound. The same proof allows uniformly tight lists of states as in §6.

## 2. External readings after fixing the three states and colour

Argue along a sequence with $s+3e=o(1)$ and growing base dimensions. As before, choose the more accurate of two orientations at each pair of states and use its transpose in reverse. Order any base line $B$ by its reduced binary basis and then their sum. For a uniform actual block above $B$ write $U_1,U_2,U_3$ for its states, $C$ for its colour. For a base point $h$ outside $B$ let $X_i(h)$ be the reading at the actual hit in position $i$ for its spoke to $h$.

Fix two positions $i,j$, two of their states, and use as reference the conditional law given those two states only. The actual inputs are independent and uniform in their respective states by the full Latin table. For each $(a,b)\in\mathbb F_3^2$ the functions
$$
         Z_h=1_{\{X_i(h)=a,\ X_j(h)=b\}}-1/9
$$
are centred, bounded by one and orthogonal for any two centres $h,h'$ except possibly when $h'=h,h+p_i,h+p_j$, where $p_i,p_j$ denote the corresponding base hits. Indeed outside these coincidences the two underlying lines differ at each hit. In the reference law this suffices for independence of the two pairs. For any event $E$ on the actual transversal,
$$
        \sum_{h\notin B} |\mathbb E[1_E Z_h]|\le\sqrt{3(M-3)}.          \tag{2}
$$
Use the signs of the summands' correlations and bound the squared norm of the signed sum by $3(M-3)$.

Take $E$ to prescribe the third state and the actual colour. Multiply back by the two fixed state probabilities. In the original law, for any fixed tuple $u,v,z,c$ and pair of positions, the difference
$$
 \Pr(U_1=u,U_2=v,U_3=z,C=c,\ X_i(h)=a,X_j(h)=b)
           -\tfrac19\Pr(U_1=u,U_2=v,U_3=z,C=c)                         \tag{3}
$$
therefore tends to zero in mean absolute value over $h$, uniformly in $B$. Null states make no contribution. We only divide by the probability of a tuple after obtaining a positive limit. There is no assertion of conditional independence at every centre.

## 3. A homogeneous Fano plane

Round state proportions to a fine fixed mesh as records on points and record the three role-pair prediction tables for every state pair on each line. Label states consistently within each fibre, padding by null states. Take all coordinates relative to reduced bases. By [Graham–Leeb–Rothschild](https://fanchung.ucsd.edu/ron/papers/72_09_ramsey_categories.pdf#page=1) in dimensions one and two, a positive fraction of three-spaces have both records homogeneous. As in [heavy transversals §2](heavy-transversals.md), find one in a sufficiently large fixed space and average over embeddings. Reduced basis coordinates compose.

At any fixed mesh the following further requirements exclude a vanishing fraction of three-spaces at any fixed positive error tolerance.

* Every transversal and external centre in the space has small sail probability and small deviations (3) for all listed tests. Every role pair on every line has small prediction error.
* For every such transversal and centre, the law of the centre readings on the three spokes is good in the sense of [ternary changes (1)](ternary-changes.md) in each listed nonempty centre state.

For the first assertion average over all incidences within a uniform three-space, using (2) and the original means. Each incidence $B,h$ spans its unique three-space. For the second, at each base centre the directions are the nonzero binary vectors modulo its span. Each direction line has four lifts $B$ avoiding that centre. The uniform exceptional fraction of ternary changes applies within each state. There are boundedly many tests. Taking meshes and tolerances tending to zero sufficiently slowly gives a sequence of selected three-spaces with all the stated properties. Keep limiting state weights $\pi$, common across points, discard zero limiting weights, and pass to fixed prediction tables and limiting laws on these spaces.

In particular the limiting true colour distribution given just two transversal states is the histogram of their prediction table divided by nine. The two transversal states are independent with law $\pi$. Given a **positive-mass** tuple of three states and true colour, the external hit readings have uniform pair marginals by (3). The law of the centre readings in each positive state is independent of the hit draws and good. All three predicted spoke colours cannot equal the true colour with positive conditional probability, since the total true sail probability and the three errors tend to zero. This last assertion is by restriction of vanishing errors to positive-mass events.

## 4. Two external centres on the same Fano plane

Use binary notation $1=e_1,2=e_2,4=e_3$ and bitwise addition. Take $B=(1,6,7)$ and the two centres $5,3$ in the selected space. These realize rows $a,b$ of [grouped transversals (2)](grouped-transversals.md) on the same transversal. For centre 5 the three ordered spoke lines are $(1,4,5),(5,6,3),(5,2,7)$, so the hit-to-centre directions are $13,21,31$. For centre 3 the lines are $(1,2,3),(5,6,3),(3,4,7)$, giving $13,23,31$. Thus the position of each hit on its spoke agrees with its position on $B$ in both tests.

Write $T_{ab}(u,v)$ for the common limiting table on roles $a,b$ with those states, indexed by role $a$ on rows. For a tuple of transversal states $(u,v,z)$ and true colour $c$ of positive limiting mass, at centre 5 use state **$u$**. With the hit reading on rows and the required centre reading on columns, the three masks of colour $c$ are those of
$$
                 T_{13}(u,u),\quad T_{12}(u,v)^\top,\quad
                 T_{13}(u,z)^\top.                                    \tag{4}
$$
At centre 3 use state **$z$**, giving instead
$
                 T_{13}(u,z),\quad T_{23}(v,z),\quad
                 T_{13}(z,z)^\top.                                    \tag{4b}
$
In each test the two masks from actual transversal pairs are nonempty because those pairs have actual colour $c$ with positive probability. For mask $i$ write $n_i$ for the number of occupied rows and $r_i$ for the number of rows with at least two entries in the mask. If all three are nonempty, we must have
$$
                 r_i>0\quad\Longrightarrow\quad n_j+n_k\le3
                   \quad (\{i,j,k\}=\{1,2,3\}).                        \tag{5}
$$
Indeed conditional on a prescribed repeated row at $i$, the other two row readings are each uniform by (3). Their occupied rows occur simultaneously with probability at least $(n_j+n_k-3)/3$. If this is positive, the resulting box has centre probability at least $\kappa$ by the atom estimate in ternary changes. This contradicts zero predicted success.

## 5. The forced tables

Fix any positive state $u$.

**The diagonal.** If a colour occurs at least four times in $T_{13}(u,u)$, take both outside states equal to $u$ and choose a middle state giving that colour with positive mass. This is possible by the two-state law. Both outside masks repeat and their occupied row counts are the occupied row and column counts of the same matrix. If one count is three, (5) at the other side fails since $n_2\ge1$. Otherwise both counts must be two, with the whole two-by-two rectangle filled. Conditional on any occupied row at position 2, the two outside row readings individually remain uniform and therefore both hit with probability at least $1/3$. Every hit in the rectangle has two choices of centre reading, again impossible. Consequently each colour has exactly three entries.

For three entries, if an axis has three occupied indices and the other fewer, (5) again fails at the repeating side. Thus each colour on the diagonal is either a permutation or three corners of a two-by-two rectangle.

**The other outside state.** Fix any positive $z$. No colour can occur at least four times in $T_{13}(u,z)$. Otherwise choose $v$ as above. If the first mask is a permutation then $n_1=3$ and $r_3>0$, impossible. Otherwise $n_1=2$ and $r_1>0$, excluding $n_3=3$. Thus at most two columns of $T_{13}(u,z)$ are occupied by this colour. Applying the same argument to (4b), using the diagonal at $z$ in the third position, shows at most two **rows** are occupied as well. This second test rules out row sizes $3,1$ that would not be handled by the first count alone. Now we have a full two-by-two rectangle. In (4) condition on an occupied row at position 2. At positions 1 and 3 there are at least two occupied rows each, so both hit with positive probability. The third mask always gives at least two choices when hit. This is impossible by the good centre estimate.

Consequently $T_{13}(u,z)$ has exactly three occurrences of each colour for **every** $u,z$ of positive weight. In particular with $m_{12}^c(u,v)$ the corresponding count in $T_{12}$, the two generating laws at position 1 give
$$
                      \sum_v\pi(v)m_{12}^c(u,v)=3.                    \tag{6}
$$

**Excluding three corners.** Suppose some diagonal colour at $u$ is three corners. In (4) then $n_1=2$ and $r_1=1$. For any $v$ with $m_{12}^c(u,v)>0$ take a positive tuple with this colour and some $z$. If $n_2\ge2$ then $n_3\le1$ by (5) at position 1. But the third mask has three entries, so with only one occupied row it repeats there. Applying (5) at position 3 contradicts $n_1+n_2\ge4$. Hence $n_2=1$ whenever this colour occurs. In particular $m_{12}^c(u,v)\le3$ for all $v$, and (6) forces equality everywhere on the support. Now take a positive tuple with both outside states $u$ and this colour. The second mask repeats, while $n_1=n_3=2$, contradicting (5).

**The final contradiction.** All diagonal colours are permutations. In (4), $n_1=3$ thus excludes repetitions at positions 2 and 3 for every positive tuple. Since the third mask has three entries it has one per row. Since every positive count in $T_{12}(u,v)$ occurs in some such tuple, the absence of a repeated row of its transpose gives $m_{12}^c(u,v)\le3$. By (6) all these counts are three. Hence all three masks have one entry per row.

Under a positive tuple, each required centre reading is now a function of its own hit reading and the first function is bijective. By (3) the required readings are pairwise independent, the first with full support. Their law is disjoint from the centre law. This is impossible by the support argument of [ternary repetitions §4](ternary-repetitions.md). In detail the centre law has at most one zero on each axis line. Fixing a supported second value and varying the first forces three different third values in the required law. Fixing a third and varying the first likewise forces three second values. Its support is therefore a Latin square. This is a signed plane, contradicting the plane lower bound at the centre. This proves (1).

## 6. Uniformly tight lists

Order the states in each fibre by decreasing probability. The result holds with a constant depending on a common tail bound $\varepsilon_L\downarrow0$ if
$$
             \sup_p\Pr(U_p>L)\le\varepsilon_L
$$
for the uniform point in each fibre. In §3 record tables, proportions and tests only for the first $L$ states, taking $L\to\infty$ sufficiently slowly. Along a further diagonal subsequence each fixed label has a limiting proportion common across the selected points and all fixed table entries stabilize. Uniform tightness ensures the limiting weights sum to one. The three-state laws have the same tightness by a union bound, so every pair with positive colour mass still has some third state with a positive tuple. Each step in §§4–5 uses fixed positive tuples, except (6) which follows by the same tail bound. This proves the claim without requiring a positive lower bound on the smallest weight. In particular a uniform entropy bound $H$ suffices by $\varepsilon_L\le H/\log(L+1)$, since each weight after the first $L$ is at most $1/(L+1)$.

[Ternary dense](ternary-dense.md) and [ternary cells](ternary-cells.md) extend the result by different arguments. Here the tail bound is uniform over fibres. A positive-density set of fibres can fail to contain a base line, so selecting only the fibres with a prescribed bound by Markov's inequality would not justify the same conclusion for an averaged bound.

## 7. A predictor with the whole opposite input

The result applies also to the one-sided observation rule of [grouped transversals §9](grouped-transversals.md) with the pairwise uniform ternary readings above. That is, predict from one endpoint's state and reading on the joining line and the entire opposite actual point. Give such a rule for each ordered pair. For mean error $e$ this gives
$$
                              s+9e\ge\eta_q .
$$
Indeed use the projection in [Round 6, track 4 §4](../literature/round6/04-private.md). Given both endpoint states and readings, the actual endpoints in the input law are still independent, so the two orientation guesses are conditionally independent. The mode of the first guess has conditional disagreement with it at most the disagreement of the two guesses. The latter is at most the sum of their errors. Thus the mode is a predictor on the two states and readings with mean error at most $3e$ after averaging orientations. It needs no structural property of its table. Apply (1). The tight-list version transfers unchanged.

## 8. Checks

The [checker](check_ternary_states.py) verified the two arrangements, 684 centre collision tests, 511 nonempty diagonal masks and 1,528 off-diagonal comparisons. In 36 of the latter the first centre alone misses a possible pattern of occupied rows of sizes $3,1$. This is why (4b) was retained. The other finite steps use the support tests in [ternary changes](check_ternary_changes.py). The passage to limiting conditional laws is by hand.

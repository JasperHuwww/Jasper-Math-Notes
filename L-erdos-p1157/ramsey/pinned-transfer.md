# Pinned moments for finitely many positions

**Source update, round 6.** The [full Costa text and comparison](costa-v4-comparison.md) cover arbitrary finite arity in Theorem 1.1 and rational free lifting in Theorem 2.1. References below to a three-position main theorem concern the earlier paper. No priority claim.

[AUDIT and PROOF, provisional] I find no gap in the two complex bounds, the order of the limits or the actual block transfer of [round 5 track 01](../literature/round5/01-four-positions.md) and [the other local audit](../audits/codex/round5-four-hit.md). I record the argument with arbitrary fixed arity, including the hypothesis needed by [five cells](five-lift.md), and a higher moment and change-of-law version. No general free lifting result in arity five is used.

## 1. Analytic input and precise hypotheses

Let $p\ge3$ be fixed. A finite law $\mu$ on $p$ letters has common marginal $\pi$ and positive support $E$ containing the diagonal of every used letter. Write $\Delta$ for the diagonal law. Assume $\mu-\Delta$ lies in the real span of exponent vectors of words in the clause alphabet $E$ cancelling freely under each of the $p$ projections. One may equivalently use labelled clauses with duplicate images, and work with chosen lifts of the two laws of total mass one, provided $\mu$ is positive on the clause set and $\Delta$ is supported over the diagonal.

At every fixed $\delta>0$ the probability of hitting any one set of marginal mass at least $\delta$ in **all** positions of an independent product of $n$ copies is bounded below independently of $n$. I use these external statements:

* [Costa v2, Lemma 3.1 and Proposition 3.2, pp. 6–9](https://arxiv.org/pdf/2612.39308v2#page=6) on separated complex tests. The main theorem there is for three positions. Proposition 3.2 has a general number of projections and requires simultaneous cancellation and zero total sign, the latter already implied here by a single projection. Lemma 3.1 combines a finite basis of such directions.
* For four positions [Belhia, Theorem 2, p. 3](https://hexagonmath.org/pdf/2612.06077v1#page=3) gives the needed span for arbitrary finite surjections. Indeed any integral vector with vanishing margins is realized by a word projecting into the commutator subgroup in each position. Appending the reversal doubles the vector and kills each class-two image, since reversal is inversion followed by generator inversion, the latter acting trivially on the second graded quotient. Theorem 2 supplies a possibly different freely cancelling word with that doubled vector. Rational elimination gives real spanning. This uses only $2K\subseteq O$, not $K=O$. Under these inputs the deduction covers the four-position instance of [Hązła, Conjecture 4](https://arxiv.org/pdf/1811.09947#page=3).
* [Density Hales–Jewett, Theorem 1.4](https://arxiv.org/pdf/0910.3926v2#page=2) and [partite hypergraph removal, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6), both at fixed finite parameters.

Write $\nu_z=\Delta+z(\mu-\Delta)$. On a real interval $(0,b)$ with $b>1$ all clause probabilities are positive. Take the union of the Costa discs about these parameters, obtaining a connected complex neighbourhood $U$ of the interval on which every independent power applied to a product of $p$ one-bounded row tests has modulus at most one. The radius is independent of the word length and tests. The constant-law case is immediate.

For a putative failure take a sequence of sets $A_j$ and write $H_j(z)$ for the all-hit probability, polynomially extended. By normal families take a locally uniform limit $H$ on $U$ with $H(1)=0$. This limit is not identically zero. Take a fixed density Hales–Jewett dimension $m$ for alphabet size $p$ at density $\delta/2$. For each destination column draw independently a clause from $\mu$ and an index uniform in $[m]$. A word of $[p]^m$ selects in that clause the letter in the position read at the index. The expected density in the pullback is at least $\delta$. With probability at least $\delta/2$ it contains a line. Each fixed line with $k$ variable positions has joint image law the appropriate independent power of $\nu_{k/m}$ on letters. Thus the finite sum of $H_j(k/m)$ over lines is at least $\delta/2$, and the bound survives the limit. Write $d$ for the finite vanishing order at one. Then $H(s)\asymp |s-1|^d$ on a small real interval.

## 2. A pinned moment of any fixed order

Independently assign each destination column to a uniform block among $p$. In each column pin the letter at its block index from $\pi$. Conditional on this environment the vertex in block $i$ consists of all clauses in that block, sampled conditionally on the pins. Under real parameter $w$ the vertex law uses $\nu_w$ there, independently over vertices. Let $W$ indicate all row hits. Row $i$ is a test of the face omitting vertex $i$ since the required letters on that vertex are pinned.

Fix $i$ and call the inside block $I$ and the remaining coordinates $O$. Let $P(v)$ be the expectation of $W$ over vertex $i$ alone with parameter $v$, holding all the other vertices and pins fixed. Write $\mathbb E_w$ for the experiment using parameter $w$ outside. Then
$$
              \mathbb E_w P(v)=H_j(((p-1)w+v)/p).                 \tag{1}
$$
This averages the random partition too. Fix any positive integer $q$ and form
$$
              J_j(w;t_1,\ldots,t_q)=\mathbb E_w\prod_a P(t_a).
$$
Two separate complex bounds hold, with no change in the number of row tests.

1. For real $t_a$ in the positivity interval, freeze the partition, the inside pins, and $q$ independent inside completions at these parameters given the same pins. Average all outside pins. At each row, multiply its $q$ indicator functions, each completed with the corresponding frozen inside word. This is a single one-bounded function of that row on $O$. The outside sum therefore has modulus at most one throughout $w\in U$ by §1. The frozen weights are probabilities independent of $w$.
2. With real $w$ and all but one $t_a$ real in the interval, hold the outside array and partition fixed. The product of the other $q-1$ factors is a bounded function $g$ of the **one** inside pin word. For the remaining argument $v$ the sum is exactly
$$
  \sum_{e\in E^I}\nu_v^{\otimes I}(e)\,
       g(x_i(e))\prod_{r=1}^p 1_{A_j}\big(x_r(e)\sqcup x_r(e_O)\big).
$$
Here $x_r$ is projection onto letters at slot $r$ and the union interleaves the two coordinate sets. The pin probabilities cancel the conditional denominators because the marginal is independent of $v$. Absorb $g$ into row $i$ and use §1 on $I$ for modulus at most one on $U$. No independence between $g$ and that row is needed. Both arguments cover empty blocks. Neither gives a bound for joint complex variation of the parameters.

Choose distinct real $t_a$ sufficiently close to one. For each $a$, on the real interval $J_j$ is nonnegative and at most the right hand side of (1) with $v=t_a$. Every holomorphic subsequential limit in $w$ therefore has zeros of order at least $d$ at all $w_a=(p-t_a)/(p-1)$. Choose a closed disc about one of fixed radius $R$ in $U$, with all $w_a$ in its half-disc. Divide the limit by the product of the $q$ factors $(w-w_a)^d$ and bound it on the circle. Taking a convergent subsequence realizing the limsup at any fixed real $s$ near one gives
$$
       \limsup_j J_j(s;t_1,\ldots,t_q)
          \le (2/R)^{qd} \prod_a |s-w_a|^d.
$$
The second bound gives a common Lipschitz bound in each real $t_a$ by Cauchy's estimate with the other arguments real. Thus **after** this limsup let all $t_a$ tend to $s$. We obtain
$$
             \limsup_j \mathbb E_s P(s)^q \le C_q H(s)^q,        \tag{2}
$$
uniform in the choice of fixed $s$ sufficiently near one. Only $q=2$ is needed. A single bound after identifying all the $t_a$ at the start would lose the multiplicity argument.

## 3. Deletion and an additional transfer

Use the partite theorem on the $p$ faces of a simplex, with total deleted face mass at most $\epsilon$ whenever the conditional density is at most $\eta=\eta(\epsilon)>0$. For rational vertex weights use proportional clones, per-face budget $\epsilon/p$, then choose **one** clone independently per original vertex and use this choice for all faces. Any original surviving simplex would survive on these clones, and the expected total deletion mass is within budget. For real weights approximate by positive rational ones with slack in the threshold and take a recurring deletion choice on the fixed finite instance. Environments above threshold cost at most $pH_j(s)/\eta$ in expected total deletions by deleting all faces there.

At fixed environment the deleted face indicator $D_i$ omits vertex $i$. Use the four or five (in general $p$) conditional expectations $P_i$ on their respective opposite faces. By covering and Cauchy,
$$
 H_j(s)^2\le\left(\sum_i\mathbb E_s D_i P_i(s)\right)^2
 \le(\epsilon+pH_j(s)/\eta)\sum_i\mathbb E_s P_i(s)^2 .
$$
Let $j$ tend to infinity with real $s\ne1$ fixed, divide by the positive $H(s)^2$, then send $s$ to one. This contradicts $1\le p C_2\epsilon$ for small enough $\epsilon$.

In fact for **different** row sets, if two laws on the same clause support are both positive there, have identical respective slot margins, and their difference is in the real span above, having hit probability bounded below at one implies a uniform lower bound at the other. Parametrize from one to the other with both endpoints **interior** to the positivity interval. The nonzero limit now follows at the first parameter itself. Pin from the respective slot marginal in each block. Nothing else used a common test or common marginal. The implication is two-way. This does not treat an arbitrary reference coupling on whole words or prove a general deletion theorem for correlated product spaces.

## 4. Four-slot applications checked separately

For products of full Latin factors of orders bounded by $b$ the clause $(x,u,y)$ gives the four cells in rows $x,u$ and columns $y,v$ with $B(x,v)=B(u,y)$. We may take the order in (1) of [five cells](five-lift.md) after dropping $(x,w)$. The law is uniform at each slot, including $(u,v)$ by conditioning on the rows. Each supported diagonal has probability $m^{-3}$ for factor order $m$. Pack one of every labelled law, including all desired orientations, in an independent product and retain the correct component in each column. This finite law has full diagonal and equal marginals. Thus for arbitrary fixed positive cell density the count is $\Omega_{b,\delta}(n^3)$ in **each** prescribed orientation. Discard $n^2$ equal-row descriptions. Any remaining rectangle uses four different cells, two rows, two columns and at most three symbols. Each unordered set has boundedly many descriptions.

For an arbitrary marked subset of unordered blocks of a product Steiner system a direct alternative to checking intra-block collisions is the single random partition of [five cells §4](five-lift.md). Fix one orientation for each block before taking the partition. Each survives with probability $1/27$, so a fixed partition retains a positive fraction. Apply the tripartite argument to this one set, still using the **full** product for the sampling law. The three roles of surviving points are disjoint globally. Forgetting the roles is injective on the retained blocks and preserves the vertex count. There is no need to count ordered cells with diagonal or axis collisions. If applying a prescribed parastrophe, permute the assigned roles consistently.

The [varying-law argument](../audits/codex/round5-four-hit.md) also checks out. At bounded alphabet and diagonal fraction at least $t>0$ per marginal atom, reserve a fixed $0<t_0<\min(t,1)$ of the diagonal law. Express the residual equal-marginal law in the finitely many extreme points of that polytope. Restoring each extreme point's own diagonal with the same coefficient is affine. Use independently sampled indices in the finite source above. Conditional pullback densities average to the original density, so a fixed positive fraction exceed half the required density. This does not allow unbounded Latin orders.

For [plane profiles](plane-profiles.md), at conditional mean above $1/3+\epsilon$ on a set of mass $\delta$, the probability there of at least four ones is at least $3\epsilon/2$. Fix a pattern of mass at least $3\epsilon\delta/1024$ and the comparison forced by [the nine-cell argument](ternary-gap.md). Four hits in the pattern force the specified error. This bounds an **error probability**, not the four-edge count from the both-absent alternative. For the ten-cell law, in a colour of mass at least $t$, each of the three completion probabilities is at least $c_4(t/6)/2$ on the colour except for a set of mass below $t/6$, by applying the four-hit bound to that exceptional set. On the common remainder of mass at least $t/2$ multiply the three lower bounds by conditional independence at the one shared cell.

Finally the second-table assumptions in [sparse fibres §9](sparse-fibres.md) now apply for **every** bounded-order Latin product. The required single-vertex detection still uses the separate quotient argument there. The strict half gap in a product with an unrestricted group still uses its three-pivot group result. For the bounded part alone, the four-hit conclusion supersedes the restriction to special masks for this application.

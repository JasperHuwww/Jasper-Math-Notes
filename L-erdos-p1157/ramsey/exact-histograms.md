# Arbitrary sets of exact histograms and relative palette counts

[PROOF, provisional hand proof for independent audit] The mask in §§1–3 can select any subset of the lattice of **unreduced** counts, varying with the lengths. The colouring can depend on the entire ordered word. We use a partite removal argument for the fluctuations of the counts of maps, including the constant maps. This is different from returning modulo a fixed integer in [phase masks](phase-masks.md). The latter gives a stronger uniformity of the density margin where it applies.

## 1. Palette statement

Fix a finite list of joint probability laws on $l$ letters from finite alphabets, with identical single-letter marginal in all $l$ positions of each law, and positive joint probability on the constant tuple at every letter of positive marginal. Remove letters of zero mass. Work with independent coordinates, split into at most $k$ buckets, with one labelled law throughout each bucket. Bucket sizes are arbitrary. A histogram mask $S$ depends only on the list of **exact letter counts in each bucket** of a single word. There is no bound on the number of admitted histograms or on the number of values taken by a single count. If $\Pr(S)\ge\delta>0$, then for each fixed $q$ and each $q$-colouring of $S$,
$$
      \Pr(Z_1,\ldots,Z_l\text{ all belong to }S
                         \text{ and have a common colour})\ge c>0.       \tag{1}
$$
The constant depends only on the finite list, $k,\delta,q$. Arbitrary permutations of the letters made before specifying the labelled laws and masks are harmless if they are accounted for in the list. We allow a loss of a sufficiently small fixed marginal mass by a union bound.

In fact for **any fixed finite** $V$ and a finite list of laws on maps $V\to E$ such that all evaluations have the same marginal in each law and each constant map has positive probability, the probability of landing in $S$ at **every point** is bounded below. For (1) take the palette template of [dense fillings §§1–4](dense-fillings.md). Reserve a small common uniform-in-the-marginal diagonal branch in each law before forming that template, then put the branch back by a random constant map. Thus the finite map laws have the required property. Restrict $V$ to the union of the candidates, so that each evaluation has the prescribed marginal. If the entire template lands in $S$, some candidate is monochromatic. Each fixed candidate has exactly the original product law before conditioning. Apply a union bound over the fixed family. This last argument requires no assertion about the conditional law of a candidate.

## 2. A lattice observation

Let $\mathcal B$ be an integer box in a fixed number of buckets, with $d_i$ coordinates of scale $L_i\ge1$ in bucket $i$. Use the centered intervals $[-L_i,L_i]$ and integer $L_i$. Let $\mathcal T$ be another such box with $r_i$ coordinates of the same respective scales. Write $M_v$ for a fixed finite nonempty list of bounded integer matrices, each acting separately by bucket from the second coordinate space into the first. Assume $A\subseteq\mathcal B$ has density at least $\beta>0$. There are at least
$$
                c |\mathcal B|\,|\mathcal T|
$$
distinct pairs $(c_0,t)$ with every $c_0+M_vt\in A$ and with $c_0,t$ in constant enlargements of their boxes. Constants can depend on the fixed data and $\beta$, independently of the relative scales. In this count the whole vector $t$ varies, even in directions invisible to some or all of the matrices.

Here is a proof. Write $p$ for the list length, padding to at least three by duplicating a test. Give each of $p$ parts a variable $s_v\in\mathcal T$. For an integer vector $a$ in a sufficiently large fixed enlargement of $\mathcal B$, test the face omitting $s_v$ by
$$
              a+\sum_w (M_v-M_w)s_w \in A.
$$
For $\sum s_v=0$ the tests all agree. There are $\gg|\mathcal T|^{p-1}$ such lists, by choosing the first $p-1$ variables in the box shrunk by $p$ with endpoints rounded inwards. Each list works for $|A|$ values of $a$, by translating $A$ by $\sum M_w s_w$. These translates are in the allowed enlargement since each matrix respects the scales. Thus for a positive fraction of $a$ we have $\gg|\mathcal T|^{p-1}$ successful lists with zero sum. At **fixed** $a$ these are face-disjoint, since all but one variable specify the last. By [Tao, Corollary 1.14, partite hypergraph removal](https://arxiv.org/pdf/math/0503572#page=6) this forces $\gg|\mathcal T|^p$ successful lists without the sum condition, uniformly also at bounded sizes.

Put $t=\sum s_v,\ c_0=a-\sum M_w s_w$. All tests have the claimed form. In counting lists **including** $a$, a given $(c_0,t)$ has at most $|\mathcal T|^{p-1}$ preimages. Indeed the first $p-1$ variables determine the last by $t$, and then $a$ by $c_0$. Division proves the assertion. This argument avoids modular wrap, a full-rank assumption on any $M_v$, and any common growth rate for the buckets.

## 3. Count the maps, not just the observed letters

Prove the stronger assertion of §1 by contradiction. Pass to a subsequence with a fixed bucket list, each size bounded and constant or tending to infinity. In bounded buckets fix a common letter word leaving probability at least $\delta$ in the remaining section of the mask, and force it at all points by the constant maps. This costs a positive constant on this subsequence. Remove singleton alphabets. If no buckets remain the assertion is immediate.

In a growing bucket of length $N$, with marginal $\rho$, choose one reference letter $\ast$. Keep the counts of the other $d=|E|-1$ letters, centered at an integer vector $h$ within $O(1)$ of $N\rho$ on those letters. Use scale $L=\lceil C\sqrt N\rceil$ with fixed $C$ sufficiently large. By the variance bound and the union bound the product of those boxes captures all but $\delta/2$ marginal mass. Every individual histogram in them has probability at most $O(L^{-d})$ per bucket by the multinomial formula. Consequently the allowed centered histograms in the product box form a set $A$ of positive counting density. All positive constants may depend on the fixed marginal laws.

Write $r$ for the number of positive-probability **nonconstant** maps in this bucket. Take as free variables their integer counts and the $d$ counts of constant maps at nonreference letters. The remaining constant map at $\ast$ takes the balance. Round the expected numbers of the nonconstant maps to integers. At these rounded counts, complete the list of counts by using constant maps to give histogram $h$ at one point of $V$. At every other point this gives $h+O(1)$, but in §2 we need **exact** agreement, since $A$ can have holes at unit spacing.

To obtain exact agreement, round instead in the kernel of all evaluation differences on the nonconstant counts. The vector of expectations lies in this real kernel by equality of the marginals, and constant maps contribute zero differences. The matrix of differences has integer entries. Choose a real basis of the kernel consisting of integer vectors by rational elimination and clearing denominators. Round the coefficients in this fixed basis to integers. This incurs $O(1)$ error in each count. Complete by the constant maps as above. The resulting integer counts of **every** map are within $O(1)$ of their expectations, and the histogram is exactly $h$ at every point. No rationality of the probabilities was used.

Vary the $d$ displayed constant counts by $c_0$ and the $r$ nonconstant counts by $t$, adjusting the reference constant count to keep total $N$. The centered histogram at $v$ is
$$
                       c_0+M_v t,
$$
where a column of $M_v$ is the nonreference indicator vector of the corresponding map value at $v$ (zero at $\ast$). Combine across buckets and apply §2. Every successful pair gives a different list of map counts. All counts including the reference one are within $O(\sqrt N)$ of their expectations in each bucket, so are feasible for sufficiently large sizes. By Stirling's bounds in the multinomial formula, each such list has probability at least a constant times $\prod_i L_i^{-(d_i+r_i)}$. Indeed all map probabilities in the support are fixed positive numbers, the entropy cost of bounded square-root displacements is bounded, and the prefactor has exactly $d_i+r_i$ free coordinates. This cancels the box volumes from §2 and proves the assertion. In particular it would in general be insufficient to exhibit a common exact histogram at all points and count only that diagonal.

For four slots of a matched rectangle the alphabet here may be the entire cell, with $l=4$ and $N$ the multiplicity of a local Latin factor. Thus (1) alone gives cubic palette supersaturation in **arbitrary unions of exact cell types** of positive density on products of bounded Latin tables with a bounded number of buckets. A single set of cells depending on the exact counts alone needs only $q=1$. The argument is for fixed $k$ and fixed laws. Taking one bucket per coordinate with unbounded $k$ would require a new estimate.


## 4. A relative gap under a palette hypothesis

[PROOF, provisional, using histogram return] Consider products of full Latin factors of orders at most $b$ with the notation of [histogram return](histogram-return.md). Allow a fixed number of fixed-order cell product phases and a fixed number of arbitrary binary vertex labels on each allowed axis. Let $S$ be any Boolean function of these data, with ambient measure at least $\delta>0$. Use the following two versions.

* **One orientation.** The vertex labels may use the two transverse axes. Assume the four-cell law has (1) on this family of masks at $q=2$.
* **Nine functions.** All three axes are allowed. Assume the ten-cell law of [plane profiles §4](plane-profiles.md) has (1) on the masks at $q=2^9$.

In the respective versions we obtain the conclusions of [phase masks §1](phase-masks.md), now with the margin allowed to depend on the palette lower bound. Write $\gamma$ for that lower bound. Under vanishing four-hit probability, or vanishing of every restricted plane error, the limiting relative deficits satisfy respectively
$$
     \Delta=\tfrac12-\Pr(E\mid S)\ \ge\gamma/2,
       \qquad
     \Delta=\tfrac12-\tfrac19\sum_i\mathbb E[F_i\mid S]\ \ge\gamma/486.
                                                                  \tag{2}
$$
In (2) take convergent subsequences for the displayed statistics. A strict smaller choice of margin gives supersaturation by contradiction. This is a relative assertion for **arbitrary** marks inside $S$. We do not assume the marks have the symmetry or measurability of $S$.

Here are the changes in the proof. Include every prescribed vertex label from the outset in the external lists. The prescribed phases are measurable on one initial cell tag. For one orientation use the zero extension of $1_{E\cap S}$ and obtain $p\le1/2$ by [phase masks (1)](phase-masks.md). The conditional mean vanishes off the mask. For nine functions retain the actual bits. Insert the four membership tests in the matched linear comparison of [histogram return §7](histogram-return.md). At each sufficiently late fixed return the phase part is common. The two matched memberships are then functions of the endpoint labels and the fresh pivot vertex label. The crossed memberships are endpoint tests. Thus (12) there holds whenever all four assembled memberships are one, also in the final coupling. In (13) there, intersect the trigger with membership in $S$, and include the actual membership bit one in the endpoint pattern. The four-corner integral now enforces precisely those four memberships. In detail the integrand uses the two actual endpoint membership bits in $r_h,r_{h'}$ and the two assembled memberships in the trigger functions at the crossed arguments. Single-cell independence given the tag still applies because the actual occurrence of the restricted trigger has positive conditional probability of that trigger over a fresh pivot, for almost every such occurrence. The positive-set selection uses the enlarged pattern with no changes to the common-set bound. This gives
$$
                \max_i |p_i-1/2|\le 9(1/2-\bar p)
                          \quad\text{a.s. on }S                 \tag{3}
$$
by the same plane inequality. One needs the actual endpoint membership here. Merely requiring that all four phase tags agree would not suffice.

For the **unconditioned** four-slot law insert the indicator that all four memberships are one. In a linear matched replacement it expands into finitely many terms consisting of a product phase of the whole rectangle, separated endpoint tests, and an earlier pivot indicator. Indeed the four transverse vertices all occur at the two endpoints, the fresh pivot is common to the matched pair, and the other pivots belong individually to the endpoints. Use [phase masks §2](phase-masks.md) and the residual multiplied by that pivot indicator. In the one-orientation version we also need the replacement at one cross against two matched tests. Freeze the fresh pivot $s$. All transverse labels are separate functions of $x$ and $y$ since $u=P_s^{-1}y$ and $v=P_s x$. Every phase becomes a product phase of the cell $(x,y)$ with $s$ fixed. The residual cut test applies uniformly. At this step an arbitrary vertex label at the **other cross's pivot** would not separate, which is why the first version excludes this extra label.

After the linear replacements estimate the deviations on the original event, without taking absolute values term by term in its expansion. Each slot is uniform, and the event implies membership at that slot. Thus a deviation from $1/2$ costs at most $\Pr(S)\Delta$ for one mark and $9\Pr(S)\Delta$ for an individual plane bit. These statements follow by first using the finite-level conditional means, then their single-cell $L^1$ convergence. The Fourier and vertex expansions have fixed cost only on vanishing errors. For signs in the one-orientation version the eight terms of the complementary difference with coefficients $1/8$ cost at most $2\Delta$ in total, so vanishing four-hit probability and (1) give the first bound of (2). For the ten-slot version the complementary difference of each plane test costs at most $18\Delta$. An identical pattern throughout gives an error of one of the two kinds for some plane comparison. Sum over 27 comparisons, using only the respective four-slot membership restriction on each term. This gives the second bound of (2).

## 5. Concrete applications, with no assumed palette bound

Take at most $k$ buckets of identical labelled Latin factors within each bucket. A vertex bit may be **any** Boolean function of the exact letter counts of that vertex word in these buckets. For instance one may take prescribed intervals varying with length, irregular subsets of the lattice, or comparisons of counts across buckets of unrelated sizes. Impose also a fixed number of fixed-order product phases on full cells. Split each bucket by the local phase functions, giving boundedly many new buckets. All prescribed tests are now functions of the exact histograms of the individual **cells** on the refined buckets. The local laws in both versions of §4 have uniform cell marginals and a common uniform diagonal of probability at least $b^{-3}$. They come from finite lists. Thus (1) applies and (2) holds with a positive lower bound depending on the indicated fixed parameters and $\delta$.

In particular for any row and column sets $U,V$ of densities bounded below and specified by arbitrary exact vertex count conditions in these buckets, an arbitrary subset of $U\times V$ of relative density sufficiently close to half from below forces $\Omega(n^3)$ matched rectangles in that orientation. No closure as a Latin subsquare is required. The nine-function version also allows such restrictions on the third axis when the resulting cell mask still has positive density. The bound for an arbitrary set of **exact cell** histograms in §3 is a palette bound, and does not by itself give (2) with arbitrary further marks there.

For bounded Steiner factors the one-orientation statement transfers to the unordered system whenever the relative mass is measured on the corresponding ordered cells, by marking the off-diagonal cells of selected blocks. A nontrivial matched rectangle on four off-diagonal cells gives four distinct blocks, with bounded multiplicity, by [cyclic subsquares §5](cyclic-subsquares.md). In the three-part version discard at most $n^2$ repeated rectangles. Both conversions retain the cubic scale.


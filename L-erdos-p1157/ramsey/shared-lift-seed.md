# One random index for the entire lift

[Provisional hand proof for independent review.] This is a separate application of [overlapping moves](overlapping-moves.md) §§2–5. It does not need the duplicated-coordinate argument or a group base. It trades exact local permutation marginals for a small universal probability space and deterministic reuse of permutations.

## 1. Statement

For each $h\ge2$ there exists an array of permutations of $[h]$ with $h^2$ columns and
$$
     N_h=2^{\lceil\log_2(h\log^3(2h))\rceil}
$$
rows, with the following property. Take **any** order-$m$ partial Latin base on three named parts $X,Y,Z$, and **any** full order-$h$ Latin fillings. Prescribe one axis to relabel in each occupied cell, arbitrarily varying with that cell. Before sampling, fix balanced maps $c_X,c_Y$ of the first two base parts to $[h]$, with loads at most $\lceil m/h\rceil$. Use a single uniform row index for the whole lift. At every base cell $(x,y,z)$ use the permutation in that row in column $(c_X(x),c_Y(y))$ on the prescribed axis.

As $m,h\to\infty$ at arbitrary relative rates, with probability tending to one the full joint conclusion of overlapping moves §1 holds. In particular at every fixed palette we get the comparison in both directions for all achievable densities and ordered four-cell colour patterns at all three pivots, with two fresh pivot tags for the crosses. Adaptive markings are allowed. The same array can ensure the supersaturation implication for partial fillings using §4 below. No independence of the permutations selected by the single index is asserted.

Thus $\log_2 h+O(\log\log(2h))$ random bits **in total** suffice once the array is supplied. The result is existential. The cost of constructing or storing the array is not counted as random bits for using it. The high-probability error is uniform over the deterministic inputs. The good indices can differ from input to input. The inputs may depend on the array but must be fixed before the index is drawn. Uniform one-point marginals are not asserted, so this is not a matching lower bound on randomness. Compare the different per-cell requirement in [lift profiles §§9–10](../lift-profiles.md).

## 2. A finite collection of local tests

Use just the argument for the **varying-axis** case in overlapping moves. The only probabilistic input needed there is an $o(1)$ expectation for
$$
                     f=\|P_s P_t^*\|_{\rm op},                    \tag{1}
$$
at two different assigned pivots of a state, averaged in the full state and pivot-pair denominator. Here $P_s,P_t$ are two- or four-coordinate Latin moves restricted to a nonconstant type. There is a marked active coordinate in the first move whose cell randomizes its source or pivot. The assignment and reversal choices are made using only the deterministic axes. Each pair of moves uses at most eight cells. Different cells carry different array columns in the local tests of this section.

For a fixed choice of all the Latin fillings and a fixed test, take independent uniform permutations at the participating columns. The proof of [overlapping moves (4)](overlapping-moves.md) gives
$$
        \mathbb E f \le C h^{-1/8}
$$
even conditional on all permutations except the marked one. Changing that permutation by a transposition changes $f$ by at most $4/h$. This last fact is the product estimate for a source or the single-move estimate for a pivot, followed by the reverse triangle inequality.

Choose the entire array initially by independent full uniform permutations. Let $\bar f$ be the mean of (1) over its rows for this fixed test. Condition on all entries except the marked column. Reveal the marked column one row at a time, image by image. A change of a possible next image is coupled by a transposition on the completions in that row. Thus the conditional expectation increments of $\bar f$ have magnitude at most $4/(N_h h)$ over $N_h h$ steps. Consequently
$$
        \Pr(\bar f>C h^{-1/8}+\epsilon)
               \le \exp(-N_h h\epsilon^2/32).                    \tag{2}
$$
For example this follows by bounding each conditional exponential moment by $\cosh(4t/(N_h h))$ by the scalar chord bound and optimizing $t$. Conditioning on the unmarked entries does not change the stated upper bound on the conditional mean.

There are at most $\exp(C_1 h^2\log(2h))$ tests. Indeed there are at most eight Latin tables of order $h$ to specify per test, each with at most $h^{h^2}$ possibilities, a bounded number of orientation and type choices, and at most $(h^2)^8$ column lists. The indices of the actual base states do not occur in (1). Any fixed identifications of the labelled fibres are already part of the Latin data. Use $\epsilon=1/\sqrt{\log(2h)}$ in (2). The union bound tends to zero since the exponent has order $h^2\log^2(2h)$. Hence an array exists simultaneously for all these tests independently of $m$.

## 3. Repeated columns in whole tables

Allow all base states in the denominator, extending by zero on undefined moves. Write $\eta=\lceil m/h\rceil/m\le1/h+1/m$. In a four-coordinate pair of moves the four source names are independent uniform, two in each endpoint part, and the two pivot names are independent uniform before restrictions. A cell in one of the eight slots is determined by its source name and the pivot name. We bound the probability that two specified defined slots have equal array columns.

* For different source slots, even in different moves, fix both pivots and the other source names. As the first source varies, both nonpivot names of its cell vary injectively on the defined set, by partial Latin uniqueness. At least one of those names belongs to $X,Y$. For the corresponding colour to agree with the other cell there are at most $\lceil m/h\rceil$ choices.
* For the same source slot in two different moves, fix its source name and the other pivot. Varying the first pivot now makes the two nonsource names vary injectively. At least one of these belongs to $X,Y$ and gives the same bound.

Thus the collision loss is at most $28\eta$ for a four-coordinate pair, including all restrictions by nonnegativity. The same proof applies to two-coordinate pairs and after reversal. This argument never conditions the random names on being incident or on passing the directional test. At a fixed input, averaging first over the single index and then over states and pivot pairs bounds the off-diagonal term of overlapping moves (6) by
$$
                   C h^{-1/8}+\epsilon+28\eta.
$$
Use the deterministic diagonal cost $1/m$ separately. All remaining arguments in that note are deterministic estimates followed by Markov on finitely many mean errors. This proves §1 for full fillings. No good event simultaneous for all local tests at a **single row** has been used.

## 4. Partial fillings

Add a second finite set of tests to §2. Use full tables of order $2h$ in (1), and in each participating cell extend the selected small permutation independently using the template of overlapping moves §5. For this test use the conditional expectation of (1) over those templates as a function of the selected small permutations. Independently sampled full uniform small permutations give independent uniform large permutations. More specifically the marked large permutation is uniform independently of the unmarked data even after fixing all the other small permutations. Hence the same conditional mean estimate holds. For a fixed template a transposition of the small permutation changes the large permutation by a transposition. The Lipschitz bound is at most $4/(2h)$ and passes to the conditional expectation. The size of this enlarged test family still satisfies the same bound with a new absolute $C_1$. Thus a common array works by (2).

Now choose that array, a random index, and independent auxiliary templates given the index, one per actual base cell. The full lift in twice the order satisfies the required mean estimates by §3. Given the index, any counterexample mark chosen in the small partial lift retains each edge in the larger table with probability $1/2$. With probability at least $1/3$ at least a quarter of its mass survives. The overlap argument of overlapping moves §5 transfers the supersaturation conclusion to the original random index alone. The extra templates serve only in the proof and need not be sampled in the construction. This part does not identify all profiles of partial fillings.

## 5. Checks

[Exact collision tests](check_shared_lift_seed.py) enumerate 3,672 slot pairs on full and partial examples from $C_3,S_3,D_8$ in all six axis orders. All meet the individual bound in §3, with equality in 520 tests. This verifies the finite denominator calculation in the examples. It does not construct an array meeting the simultaneous concentration estimates.

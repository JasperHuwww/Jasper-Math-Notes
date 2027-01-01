# Quadratically many monochromatic nonsails are unavoidable

[Local proof modulo the indicated structural inputs, provisional. Independent review requested.] This is a different scale from the four-colour sail minimum. The lower bound for arbitrary colourings uses only the first structural steps of [four-palette](four-palette.md). The last assertion uses the sharp score and its stability.

## 1. Statement

Use $n=2^d-1$ base points and $N=3n$ actual points in the model of [shifted planes §1](shifted-planes.md). Let $B$ be the number of unordered monochromatic sets of four blocks on exactly seven points with no common hub of three blocks. These are the seven-point nonsails. There is no restriction on the colouring of the $n$ intrafibre blocks. The minimum over all four-colourings satisfies, with high probability,
$$
            (1/432-o(1))N^2\ \le\ \min B\
                            \le (19/504+o(1))N^2.                  \tag{1}
$$
In particular the zero version is impossible in this model. The upper bound works for every choice of the Latin tables. The lower bound uses the independent one-part relabellings with uniform single images. Under independent **uniform permutations** on the designated part, the lower coefficient improves to $1/162$.

With independent **uniform Latin tables** on the base lines, the lower coefficient improves to $5/144$. In this law, among colourings whose monochromatic sail count is $(1895/746496+o(1))N^3$,
$$
                      \min B=(19/504+o(1))N^2.                     \tag{2}
$$
There is no need to assume in advance that $B=o(N^3)$ for the lower bound in (2). The upper example has both counts simultaneously. The laws in the preceding statements are genuinely different. A uniform Latin table can be exposed by first selecting the parity class up to translations and then applying a fresh uniform permutation on one part. The structural reduction is uniform over the predetermined tables, so it applies after conditioning on the first stage.

## 2. Localization and the local counts

The block intersection graph of a nonsail is $K_4$ minus an edge, with the five intersections at distinct points. This follows by counting the five repeated occurrences in a linear system with no degree-three point. Two intrafibre blocks are disjoint, so there can be at most two of them.

With two such blocks, both transversal blocks meet both of them, so the four blocks lie over a common base line. With exactly one intrafibre block $I_x$, if it had degree two in the intersection graph, its two neighbours would meet each other, hence lie on a common base line through $x$. The fourth block would have to meet those two away from $I_x$ and their mutual intersection. The remaining two points are in the same fibre, forcing a second intrafibre block. Thus $I_x$ has degree three and the other blocks form a path. Consecutive transversals on this path must project to the same base line since they meet outside the fibre of $x$. All these configurations are therefore inside the nine-point local system on one unique base line.

Fix a colour. Number each of the three tag sets in its own chart by the letters $1,2,3$ of $G^*=\mathbb F_2^2\setminus\{0\}$. Use the test that their binary sum is a specified letter $b\in G$. For the **Latin table only**, interpret the letters as $0,1,2$ modulo three by subtracting one. The twelve possible tables have the form
$$
           \alpha_1 x_1+\alpha_2 x_2+\alpha_3 x_3=t
                                \quad\text{over }\mathbb F_3,
$$
with signs $\alpha_i=\pm1$ up to common negation, and a shift $t$. Call the signs constant if all three agree. Every numbering change is affine over $\mathbb F_3$, with multiplier the permutation sign.

For a prescribed subset of the intrafibre blocks of this colour, count separately the nonsails using just one specified intrafibre block and those using a specified pair. Under uniform $t$ at fixed signs the expectations are

| Line test | Signs | One specified block | Pair with equal signs | Pair with opposite signs |
|---|---|---:|---:|---:|
| $b=0$ | constant | 2 | 1 | — |
| $b=0$ | mixed | 0 | 1 | 0 |
| $b\ne0$ | constant | 0 | $2/3$ | — |
| $b\ne0$ | mixed | $2/3$ | $2/3$ | 1 |

The [checker](check_fibre_nonsails.py) generates all Latin tables by row permutations and verifies this parametrization. For each of the 48 table and letter choices it takes the three intrafibre blocks and all selected transversal cells, and checks each four-subset by the size of its union and maximum degree. It records the actual intrafibre subset. Including all three intrafibre blocks in this test works since a given four-set only needs the ones it uses.

The uniform-shift law holds even under uniform single images when conditioning on the permutation sign. Indeed a permutation is $x\mapsto ax+b'$ on three letters. At a prescribed input and output exactly one permutation of each sign contributes. Every pair of opposite signs agrees at some input. Thus the sum of their probabilities is always $1/3$, making the probabilities constant within each sign class. Conditional on either sign of positive probability its shift is uniform. A composition with fixed numberings and a relabelling of any one part preserves the conditional uniformity of the table shift.

## 3. Simultaneous use on the actual random system

For a lower bound it suffices to treat sequences with $B=O(N^2)$. In particular the subcubic nonsail hypothesis needed by four-palette §§1–3 holds. On the high-probability comparison events the transversal colouring differs on $o(N^2)$ blocks from the four membership tests, whose point data can be made exact as in four-palette §8. Retain all the actual intrafibre colours. Only $o(N^2)$ base lines then have any transversal error. Each such line carries at most $\binom{12}{4}$ local four-sets, so at most $o(N^2)$ of the **local** count can be lost. This would not be a valid error estimate for an unrestricted count at the quadratic scale.

The expected local statistics for fixed tests and fixed intrafibre colours transfer simultaneously with error $o(N^2)$. Indeed there are $\exp(O(n))$ specifications of point charts, point omissions and intrafibre colours, and $n(n-1)/6$ independently sampled bounded contributions. Apply bounded differences and a union bound, using a slowly decreasing tolerance. This comparison therefore permits all the data to be chosen after seeing the tables.

Use the global normalization of four-palette §8. Each base point has one of two chart patterns. Within the same pattern, for any two colours, the relative parity of their charts is the same at both points. This last assertion is independent of changes of the physical numbering, since those affect both charts at the same point.

## 4. Lower bounds from the local table

Give each base point its intrafibre colour and its chart pattern, at most eight names. On a base line with all three intrafibre colours equal, the expected local contribution is at least one. For a zero letter some pair has equal signs, and for a nonzero letter all three pairs give at least $2/3$ each.

Suppose two points have the same name, of colour $c$, and the remaining colour is $d\ne c$. Condition on the relabelling sign. If the letter for $c$ is nonzero, its pair contributes at least $2/3$. Otherwise the letter for $d$ is nonzero since the line constants are a permutation. If the signs at the two points in colour $c$ agree, the pair costs one. If they differ, the two signs still differ in colour $d$ by the common pattern. Thus the single block of colour $d$ costs $2/3$. This proves a lower bound of $1/3$ times the number of equal-name pairs on the line, including the three-equal case. Summing over the lines counts every point pair once. There are at least $n^2/16-O(n)$ equal-name pairs, giving (1).

Under uniform permutations on one part, every colour with nonzero letter contributes at least $1/3$ in expectation per intrafibre block of that colour, since its chart signs are mixed with probability at least $1/2$. Either such a block occurs on the line or all intrafibre colours agree with its unique zero letter and the first case above gives at least one. This proves the claimed $1/162$ coefficient.

Under uniform Latin tables the four sign patterns are equally likely in every fixed chart. Each specified single block gives $1/2$. An equal-colour pair gives $1/2$ for the zero letter and $5/6$ otherwise. Thus the $n(n-1)/6$ lines contribute $3/2$ each from single blocks, and at least $1/2$ for each of the at least $n^2/8-O(n)$ pairs with equal intrafibre colour. This gives $5/144$ after dividing by $N^2$.


## 5. The sharp coefficient at the sail minimum

Apply [kernel charts](kernel-charts.md) under the joint assumptions of near-minimal sails and $B=O(N^2)$. Only the resulting domination by a single owner on all but $o(n^2)$ lines is needed. It also follows directly from stability of the deterministic omissions and the alignment in four-palette. Name the owner zero. With $p_c$ now the fraction of intrafibre blocks coloured $c$, set $w_0=1/2$ and $w_c=5/6$ for each other colour. Under the uniform Latin law, §§2–3 imply
$$
 \frac{B}{N^2}\ \ge\ \frac{3/2+3\sum_c w_c p_c^2}{54}-o(1)
                 \ \ge\ \frac{19}{504}-o(1).                      \tag{3}
$$
In the last inequality the sum of squares is at least $1/\sum w_c^{-1}=5/28$. Equality requires intrafibre fractions $(5,3,3,3)/14$ up to the distinguished name and $o(1)$. Indeed the gap in the weighted sum is exactly the squared weighted distance from this vector. Nonlocal nonsails must then number $o(N^2)$ too. This proves the lower half of (2) by considering any putative sequence below the constant.

For the converse use the field construction of [shifted planes §5](shifted-planes.md) with common numberings and choose the intrafibre colours in these proportions up to rounding. All transversal-only nonsails are excluded by injective additive vertex labels in each colour. On independent uniform tables, (3) holds with equality up to $o(1)$ by simultaneous concentration, and the same rule attains the sail minimum.

For arbitrary prescribed tables one may instead randomize the common numberings at all base points independently and uniformly. Each fixed base line then sees a uniform Latin table in its readings, because permutations on the three roles act transitively on the twelve possibilities. The same expectation proves the upper half of (1) by averaging. In fact one can obtain both upper counts simultaneously for any prescribed tables. For a fixed potential sail assignment on four distinct projected lines, expose the physical tags at the three transversal hits first. They form an occupied triple with probability $1/3$. Expose the hub next. The three private leaves now supply independent uniform readings in their own fibres, each needed just once. The probability of occupying the whole assignment is therefore $1/3^4$. There is only one possible transversal role in an actual sail. An actual sail projects to such a pattern apart from degeneracies of order $O(N^2)$. For clarity, an intrafibre block costs $O(N)$ completions, and if all blocks are transversal the three hit fibres of the transversal are distinct. The hub lies in none of them, so its three base lines to the hits are distinct, with distinct private fibres outside the transversal. The same score computation therefore gives the expected sail limit. One numbering change alters at most $O(n^2)$ sail assignments and $O(n)$ local nonsails. Bounded differences for the $n$ choices now gives both estimates at once. This last assertion is an upper construction only.

## 6. The comparison without a sail constraint

The follow-up [pair ownership](pair-ownership.md) improves the upper coefficient in (1) to $329/9216$ on arbitrary fillings and the lower coefficient for uniform Latin tables to $121/3456$. In particular the sail constraint in (2) changes the optimum. The table and (3) above still apply with the original hypotheses.

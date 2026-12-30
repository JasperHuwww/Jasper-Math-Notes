# Arbitrary positive marked density by counting each table cell

[Local proof modulo finite vector Ramsey and multidimensional density Hales–Jewett, provisional, priority independent review]

## 1. Statement

Let $M=2^k-1$ and put a full Latin table with fibres of size $b$ over every line of the binary projective Steiner triple system. Give its blocks any three colours. Mark a set $A$ of at least $\delta M b$ actual points with $\delta>0$ fixed. The following conditions concern the marked points only.

* Inside each nonempty $A_p$ the uniform point has ternary readings on the incident base lines, one per line shared across all tests. The readings are jointly uniform on any two different incident lines.
* On an ordered pair of distinct fibres predict the actual block colour from the first input's reading on the joining line and the entire second point. The rule can vary by ordered pair. Measure error $e$ by choosing a uniform marked first point, a uniform other base point and an independent uniform unrestricted second input.

In the original unrestricted sail law let $s_A$ be the probability of monochromatic success with a marked centre and at least two marked transversal hits. Then for all sufficiently large $k$,
$$
                              s_A+e\ge\eta_\delta>0 .                   \tag{1}
$$
In particular for vanishing error there are $\Omega_\delta(M^3 b^3)$ such sails, with the normalization in [ternary repetitions §1](ternary-repetitions.md). There are no assumptions on readings or predictive power at unmarked points. This removes the threshold of [ternary core](ternary-core.md), which used only the aggregate degree of a colour.

Consequently, in a state model it suffices to have a single state of fixed positive mass at each of a positive fraction of the base points. The state and its label can vary from fibre to fibre, with arbitrary behaviour in the other states. In particular a positive mean of the largest state mass suffices, as does a positive mean collision probability of the state at a fibre. For a selected state its label is fixed by the base point, and the original error condition transfers by bounded domination. These conclusions do not cover vanishing largest state mass on average or unrestricted three-colour sails.

## 2. Selecting homogeneous lines and recording a single cell

Suppose $s_A+e=o(1)$ along a sequence with $k\to\infty$. Let $D$ consist of base points with marked proportion at least $\delta/2$, a positive fraction. Restricting the first base point to $D$ and choosing it uniformly there with a uniform marked input has bounded cost. Restricting the opposite base point also to $D$ and its input to marked points still has bounded cost. On such pairs we may use the common projected table depending only on the two readings, with vanishing error by the conditional mode proof of [ternary states §7](ternary-states.md). Both orientations use this table, transposed on reversal. **Keep the original one-sided predictor towards the middle.**

Use the affine selection of [ternary dense §2](ternary-dense.md), based on [masked transversals §2](masked-transversals.md). For completeness, a random affine binary space of fixed dimension $r$ lands in $D$ with probability bounded below: use the cube count by independence of the two face origins conditional on the common directions and induct with Jensen. Remove dependent lists at cost $O_r(1/M)$. In the direction space apply [finite vector Ramsey](https://fanchung.ucsd.edu/ron/papers/72_09_ramsey_categories.pdf#page=1) and add the distinguished affine origin to points of first bit one in the resulting coordinates. This is a linear embedding whose odd points all belong to $D$. On the span of any list including an odd point, the first coefficient in its reduced basis matches the parity mark.

Record the marked proportions at odd points and the projected tables on every line with one even and two odd points, ordered by reduced roles $1,2,3$ (odd, even, odd). There is a common limiting proportion $\alpha\ge\delta/2$ and one common table $T$ on roles 1,3. We also need the following **three-dimensional** records. For each such line $L$ through an even point, colour $c$ and ordered pair of letters $t=(i,j)$, put
$$
 d_{L,t}^c(y)=\Pr\{\text{both outside inputs marked, readings }i,j,
                   \text{ actual colour }c\mid Y=y\}.                  \tag{2}
$$
Here $Y$ is the actual middle input of a uniform block on $L$, and the reading order is roles 1,3. This uses the full fibre denominator. Record the mean of $d_{L,t}^c d_{L',t}^c$ over that unrestricted middle fibre for every pair of different lines through it, separately for each $c,t$. The roles refer to the order on each individual line. These records are finite after rounding, with no bound needed on $b$. They can be made before the parity embedding by recording all parity choices on each direction subspace with the affine origin distinguished.

Take growing selected dimensions, with rounding error tending to zero. At each fixed stage, before the Ramsey selection, impose negligible prediction errors on every applicable pair, negligible marked sail probability on every applicable incidence and both estimates of [ternary changes (1)](ternary-changes.md) at every applicable marked centre and transversal. The costs of the affine selection and the finite union of tests are bounded at each fixed stage. Uniformity of the initial base incidences follows by transitivity, and a quotient direction line has four lifts at a fixed centre. The uniform exceptional fraction of ternary changes thus suffices. Passing sufficiently far along the sequence at each stage proves the required simultaneous selection. This part uses no slice estimate from ternary slices.

## 3. The same line pair retains every occupied cell

In the selected coordinates set
$$
 p_1=e_1,\qquad p_2=e_2,\qquad p_3=e_1+e_2,\qquad B=(p_1,p_2,p_3).
$$
Use $h_j=e_1+e_j$ for $3\le j\le n$ and the lines $D_j=(h_j,p_2,h_j+p_2)$ in role order. At the two outside hits of $B$ the roles towards $h_j$ are $13,31$ respectively. The middle role towards $h_j$ is $21$. All these outside endpoints and centres are odd.

Every two different members of $\{B,D_3,\ldots,D_n\}$ have the same unordered marked type in their three-space. Indeed put $v=0$ or $e_j$, indexing the role-1 partner $e_1+v$. For two indices $v,w$ use reduced rows $e_1+w,e_2,v+w$, taking $w=0$ when available and otherwise the later tail vector. The resulting lines are $(1,2,3)$ and $(5,2,7)$ in binary coordinates. Here ordering the pair does not matter because the **same cell** is tested on both and the product is symmetric. The first role on each line is preserved.

Fix $t$ with $T(t)=c$. Abbreviate (2) to $d_L$. Its mean is $\alpha^2/9+o(1)$ uniformly, since the two outside inputs generate the block independently and the projected error tends to zero. The squared norm of the average of all these degrees is at least the square of its mean. Removing the equal-line terms costs $o(1)$. By the homogeneous three-dimensional records, **for every $j$ and every such $c,t$**
$$
                      \mathbb E_y d_B(y)d_{D_j}(y)
                         \ge \alpha^4/81-o(1).                         \tag{3}
$$
The use of individual records before averaging is important. An average bound separately for each $t$ would not ensure positivity for the same $j$.

For a fixed $c$ of positive count let $E$ be the event of marked outside hits and actual colour $c$ on $B$. For a middle point $y$ let $S_j(y)$ be the set of allowable centre readings according to the original predictor with the marked first input over $h_j$ and opposite point $y$. For $t=(i,l)$ with $T(t)=c$, when $i\notin S_j(y)$ all occurrences counted by $d_{D_j}(y)$ have an erroneous prediction from $h_j$ to the middle. Their unconditional mass is $o(1)$ uniformly by the actual pair law. Hence (3) implies
$$
              \Pr_B(E,\ i\in S_j(Y))
                    \ \ge\ \alpha^4/81-o(1)
                  \quad\text{for every occupied row }i
                  \text{ of colour }c.                                \tag{4}
$$
Indeed $d_B\le\Pr_B(E\mid Y)$ and $d_{D_j}\le1$. Formula (4) does not assert that these rows occur for the same actual $Y$.

## 4. Conditional laws at one external centre

Use the proof of [ternary dense §4](ternary-dense.md) with one state and $E$ as above. Conditional on $E$, for a typical choice of $j$ along a convergent subsequence, the two outside spoke readings $X,Z$ are independent uniform letters in the limit. Each is separately independent of $S=S_j(Y)$.

For the first assertion the pair-letter indicators, centred by $1/9$, are orthogonal across $j$ in the independent marked outside input law, since each outside point sees distinct lines. Test against the true colour. For the second, under independent inputs consisting of just one marked outside hit and the unrestricted middle input $Y$, test the functions
$$
          (1_{\{X=i\}}-1/3)1_{\{S_j(Y)=S_0\}}
$$
against the event of opposite retention and colour $c$. Here $X$ denotes the outside reading for the given $j$. For any fixed $S_0$ these functions are orthogonal by their outside factors. The same applies to $Z$. In each test Cauchy with a signed sum bounds the mean absolute deviation by $O(1/\sqrt n)$ before dividing by the positive event mass. All the tests, including the colours, are finite. Select a single typical $j$ and take limits of the resulting finite laws. For each colour, (4) holds in this same selection.

The independent marked centre has reading law $P$ in the order of the three hits satisfying both estimates of ternary changes. In particular every axis line has mass $1/9$ with at most one zero entry. Under $E$ the first and third masks on the outside readings are the colour masks in $T,T^\top$ respectively, with required centre readings in their columns. The middle requirement is $S$. The three requirements have zero simultaneous probability against $P$, by vanishing true marked count and the three predictor errors. Thus if all three sets are nonempty none of them may have size two or more, since any such box has mass at least $\kappa$.

## 5. The contradiction

If a colour has at least four entries, each outside mask has a repeating row. If either mask has all rows occupied, condition on $S\ne\varnothing$, which has positive probability by (4). The other mask repeats with positive probability, impossible. Otherwise all four entries form a two-by-two rectangle. Conditional on the same event both outside masks are hit with probability at least $1/3$ by the two individual uniform marginals, and each hit repeats. Hence every colour occurs exactly three times. For three entries a full axis and a repeating opposite axis are likewise impossible. Every colour is consequently a permutation or three corners of a two-by-two rectangle.

* **Three corners.** Write $i_1,i_2$ for the two occupied first-axis letters of $T$ in this colour. For each of these letters $i$ separately, condition on $i\in S$, of positive probability by (4). Both outside masks hit with probability at least $1/3$. Neither can repeat on this joint hit, so the two outside readings must be their respective unique singleton rows. Their required centre letters $a,b$ are fixed independently of $i$. Thus $P(a,i_1,b)=P(a,i_2,b)=0$, which violates the axis-line bound.
* **Permutation.** For each of the three letters $i$, condition on $i\in S$. The two outside requirements are uniform individually, so their joint support contains a permutation by the doubly stochastic property. Every such cell has zero $P$-mass in slice $i$. This gives at least nine zeros in $P$. There can be at most one zero per axis line. The nine zeros therefore form a whole Latin square, a signed plane in order three, contradicting the plane estimate. Equivalently [ternary slices §5](ternary-slices.md) already excludes a single such slice.

This proves (1). In particular there is no need to identify the joint law of the two outside readings conditional on the middle's allowed set.


## 6. Checks and dependencies

The [checker](check_ternary_cells.py) passed 5,456 marked line pairs and all binary masks of size at least three. Testing possible permutations of the outside readings conditional on one middle letter leaves precisely 36 three-corner masks and six permutation masks before the multiple-row contradiction. This test is a cross-check on §5. It also checked the separate four-bit independence bound in [ternary slices](ternary-slices.md).

For independent review the direct route is [ternary changes](ternary-changes.md), the conditional mode observation, the affine selection of [masked transversals §2](masked-transversals.md) and §§2–5 above. Neither the integer certificate for diffuse states nor the separate slice result nor the degree size-bias argument is required.


# Image and box requirements for adaptive colour statistics

[PROOF, provisional hand proof] We refine
[lift profiles §§4–8](lift-profiles.md) and use the product
duplications of [duplicated coordinates §§3–5](ramsey/duplicated-coordinates.md).
All estimates below concern actual Latin matchings.

## 1. Sufficient conditions

Use an arbitrary partial Latin base of order $m$ and arbitrary
prescribed full Latin fillings of order $h$, $m,h\to\infty$ at
arbitrary relative growth. Relabel one prescribed axis in each
box. The choices of axes are fixed before sampling. The number
of images in the table requires uniform ordered distinct images
on lists of that size within each permutation. The number of
boxes requires independence on all lists of that many distinct
boxes. These are separate hypotheses.

| Axes and requested pivots | Images | Boxes | Further test |
| --- | ---: | ---: | --- |
| Varying, all | 2 | 16 | mean ordinary octahedron density tends to zero |
| Common, either or both other pivots | 2 | 10 | none |
| Common, either or both other pivots | 2 | 8 | same mean test |
| Varying, all | 4 | 12 | none |
| Varying, all | 6 | 10 | none |
| Common, all | 6 | 8 | none |
| Common, either or both other pivots | 4 | 5 | none |

Each row suffices for **both directions** of the adaptive
seven-tag profile comparison on the requested pivots, jointly
for any fixed palette, with high probability. In particular a
positive-density lower bound on the base in any sum of those
orientations transfers to cubic supersaturation on exactly
seven vertices. No density conclusion is asserted in the absence
of such a base bound. For two images without the mean test on
all pivots see the twenty-box bound of lift profiles §8. For
higher image counts there are other bounds in
[overlapping moves](ramsey/overlapping-moves.md).

For a filling $e$ put $\nu_e=h^{-5}\mathcal N_e$, where $\mathcal N$
counts ordered pairs of rectangles with the same four output labels
in corresponding positions, including repetitions. The mean test is
$m^{-2}\sum_e\nu_e=o(1)$ over occupied boxes. Each $\nu_e\le1$.
It is independent of which axis is called the output. Indeed the
eight occurrences form a cube with one common name per pair of
coordinates, indexed by the two rows, two columns and two copies.
Permuting those three directions and their associated parts is a
bijection even for repeated entries. The additive fillings in the
[three-image obstruction](binary-completion.md) have $\nu_e=1$.

## 2. Operators and the product estimate

We recall the reductions used below. On an ordered rectangle of
endpoint names, a base pivot $s$ moves each of the four names
through its matching to the other side. Discard repeated-side
states and moves repeating one of the four boxes at mean cost
$O(1/m)$ as in lift profiles §4, in both directions. Work on
a nonconstant tensor type with $d$ active (mean-zero) coordinates.
Delete constant factors. With the output order understood, the
move and its Gram matrix are
$$
          P_s=h^{-1}\sum_a\bigotimes_{i=1}^d H_{i,a},\qquad
          G_s=P_s^*P_s .
$$
Here $a$ is the common physical pivot, each $H_{i,a}$ is a
permutation matching and the whole operator acts on the indicated
type. The operators are contractions. For the weighted trilinear
test use the two-coordinate version of lift profiles §5.
At a fixed source state distinct $s$ use disjoint boxes, in
either direction. Absent or unassigned moves give zero and we
always normalize by $m$.

Suppose the $G_s$ are independent on lists of $d+1$ indices
and $\mathbb E G_s\preceq C I/h$. The power estimate of
lift profiles §8 gives
$$
          \mathbb E\|\mathbb E_s G_s\|^{d+1}
           \le {d+1\choose2}/m + C^{(d+1)/2}/\sqrt h.             \tag{1}
$$
In detail, expand the power, paying one in operator norm for any
repeated index. On distinct indices integrate the squared
Hilbert–Schmidt norm of the matrix product from one end using
$G_s^2\preceq G_s$, then take a square root and use dimension
at most $h^d$. The same proof works with any fixed exponent $b_0$
in place of $d+1$, dimension at most $h^d$, and any upper bound
on $\mathbb E G_s^2$ in place of $C I/h$, with last term
$h^{d/2}\|\mathbb E G_s^2\|^{b_0/2}$ using a uniform majorant.

A marked active coordinate shuffled at source or pivot gives
$\mathbb E G_s\preceq 2I/h$ by the two-image argument of lift
profiles (1), conditioning just within that move. If only target
shuffles are available, reverse. At a common randomized endpoint
the target shuffles cancel exactly in $G_s$, so at most two
independent box permutations are used per four-coordinate Gram
and at most two per two-coordinate Gram. There are at most two
input positions on that endpoint side. This already proves the
ten-box estimate for two images, for the two other pivots.

## 3. Starting the product with an ordinary cube bound

Without duplicating any factors, suppose $d\ge2$. For a word
$w=(a_1,a_2,a_3,a_4)$ of physical pivot letters let $L_i(w)$
count fixed points of
$H_{i,a_1}^* H_{i,a_2} H_{i,a_3}^* H_{i,a_4}$ on the full
one-coordinate space. The trace on the active type is bounded
by the trace on the full tensor by positivity of the squared Gram.
Hence for **any realized permutations**
$$
 \operatorname{tr}G_s^2
   \le \mathbb E_w\prod_{i=1}^d L_i(w)
   \le h^{d-2}\sqrt{\mathbb E L_i^2\,\mathbb E L_j^2}
   =h^{d-1}\sqrt{\nu_{e_i}\nu_{e_j}},\qquad i\ne j .              \tag{2}
$$
The last identity follows by choosing the two starting points
of the word, as in [eight count §2](eight-count.md). Relabelling
does not change that integer. For $d=1$ the full matching average
annihilates the active space.

Use only $d$ factors in (1). After integrating the first $d-1$,
use (2) at the last. For a fixed list with distinct indices the
expected squared Hilbert–Schmidt norm is at most
$2^{d-1}\sqrt{\nu_{e_i}\nu_{e_j}}$ for the last move. Averaging
over all states and indices, either specified box in that last
move is dominated by uniform base-box measure with full denominator,
since a pivot and an endpoint determine the box, in both directions.
Thus this upper bound averages to $o(1)$, and Jensen removes the
square. The four-factor cost is at most sixteen boxes, or eight
at a common endpoint. Two-coordinate tests cost at most six boxes
even by (1).

## 4. Four or six uniform images at a pivot

If any active coordinate is relabelled at the pivot, for
$k=2,3$ with $2k$ uniform images we have
$$
                         \mathbb E G_s^k\preceq C_k h^{-k}I.       \tag{3}
$$
Condition on all other permutations in the move. Expand the
alternating product of $2k$ matchings and their adjoints. Only
the marked factor matters for the following cancellation, since
all other matrix products are fixed contractions for the given
physical word.

Group the physical $2k$-tuples by equality pattern with $u$
distinct letters. Their $u$ old letters are uniform distinct
in that factor, also for inverse relabellings. Use inclusion and
exclusion on the $\binom u2$ potential equalities of old letters.
Any term with a free old letter used only once in the entire
word is zero because the sum of those permutation matchings on
a centered space is zero. This uses linearity at that exact
position, even if it is in the middle of a noncommuting product.
At most $k$ freely summed old letters remain in every other term,
so its unnormalized norm is at most $h^k$. For the given equality
pattern the denominator $(h)_u$ cancels the number of physical
words, and $h^{-2k}$ remains. This proves (3), for example with
$C_k$ the Bell number of $2k$ times $2^{\binom{2k}2}$.

At four images apply (1) with three factors and the bound on
$\mathbb E G_s^2$. The squared product cost is $O(h^{d-6})$.
At six images use
$\mathbb E G_s^2\preceq C_3^{2/3}h^{-2}I$ by scalar Jensen in
each vector state, which by itself still needs three factors.
To use just two moves, for independent positive contractions
$G_1,G_2$ estimate the norm of their product via the spectral
projections $D_i=1_{G_i>\epsilon}$. Then
$$
 \|G_1G_2\|\le 2\epsilon+\|D_1D_2\|,\qquad
 \mathbb E\|D_1D_2\|_{\rm HS}^2\le
             h^d C_3^2\epsilon^{-6}h^{-6}.                       \tag{4}
$$
This follows by taking the trace of the product of the two
expected projections, using (3). Use the operator norm bound
one for repeated moves. Let $h,m$ grow and then $\epsilon$
decrease. Thus pivot moves need at most twelve boxes at four
images and eight boxes at six. This includes the two-coordinate
trilinear estimate for active pivot moves.

## 5. A repeated source with four uniform images

Here no active coordinate is relabelled at the pivot. Mark an
active coordinate relabelled at the source, reversing if needed.
In the product duplication below it is used twice with the
identical permutation, matching and physical pivot. On the repeated
pair let $J$ be averaging separately on the diagonal and its
complement. The orthogonal complement of this two-dimensional
space is preserved by simultaneous bijections, identifying source
and target spaces. Restrict the input to this complement on the
marked pair. Any other tensor factors may be unrestricted.

For a fixed derangement $D$ and a permutation $\rho$ with four
uniform images, the operator
$$
                  \mathbb E(\rho D\rho^{-1})^{\otimes2}-J
$$
has norm $O(1/h)$. Indeed each matrix entry has the same expectation
as with a full uniform permutation, by summing prescriptions of
at most four images. On a diagonal input the output index is
uniform off that index. On a distinct pair, the probability of
hitting either of the two inputs is at most $2/(h-1)$, and
conditional on missing both the ordered output is uniform on the
remaining distinct pairs by conjugation symmetry. Thus the
absolute row sums of the difference are $O(1/h)$, and likewise
the absolute column sums using $D^{-1}$. The operator bound
follows by Cauchy. The statement only needs $h\ge4$.

Expand the Gram matrix of this repeated move using pivot values
$a,a'$. For distinct values the marked factor is exactly such
a simultaneous conjugate, since two matchings from one Latin
table have derangement relative permutation. The other active
source shuffles, if any, are independent in this move. The event
$a=a'$ costs $1/h$. On the stated complement we obtain
$\mathbb E G_s\preceq C I/h$. The dimension remains at most
$h^4$. Thus (1) with five factors applies if each such Gram
depends on at most two box permutations and ten are independent,
or one per move and five are independent. Independence is needed
only for the permutations still present after cancellation.

## 6. Which repeated moves are needed

For clarity here are the steps from
[duplicated coordinates (5)–(9)](ramsey/duplicated-coordinates.md)
that use §5. For a list of moves $A_s$ at a source write
$\mathcal E(A,u)=m^{-1}\sum_s\|A_s u\|_2^2$. The input field is
a bounded mixture of box products
$f(x,y)g(x,w)l(z,y)r(z,w)$ projected to the given type.
The active source coordinate to mark is $x$. Keep its centering
to the end, expanding the other centerings and freezing any
averages. Each resulting input up to fixed constants has the form
$v_{y,w}(x)q_{y,w}(z)$, with both factors bounded by one and the
first centered in $x$. For $A'$ formed by duplicating $x$ in
place of $z$,
$$
      \mathcal E(A,vq)^2
            \le \mathcal E(A',v_{y,w}(x)v_{y,w}(x')).              \tag{5}
$$
In the two-pivot expansion of the left energy fix the transformed
and original $y,w$. The correlation factors over $x,z$. Bound
the $z$ correlation by one and apply Cauchy to the other, giving
(5). This also works when $z$ is absent. The squared norm of the
$J$ part on $x,x'$ is at most $1/(h-1)$ since the diagonal mean
is at most one and the off-diagonal mean is its negative divided
by $h-1$. Thus a small averaged Gram norm on the complement
suffices. Mixtures are handled using the triangle inequality for
the square root of the energy.

All target permutations factor out on the left of the move and
cancel in its Gram. If at most one of $y,w$ is a source shuffle,
at most two box permutations remain, including the repeated one.
In the common-endpoint case neither is a source shuffle, so only
one remains. If both are source shuffles first split the product
on the right of (5) into its $y$ average and the residual centered
in $y$. For the average omit $y$, keeping the $J$ estimate by
Jensen. For the residual, expanding the two centerings in $x,x'$
shows it is a bounded mixture of products of a $y$ function and a
$w$ function depending on $x,x'$, with the first centered in $y$.
Apply (5) again, duplicating $y$ in place of $w$ and retaining
$x,x'$. Apply §5 on the $y$ pair only. Again just two source
permutations remain. All choices of lists, directions and marked
coordinates depend only on the base, the axis prescriptions and
the type.

The diagonal estimate uses the squared output norm of the walk
$W$ on a projected box field $u$. In the pairing against $Wu$,
reverse by the bijection on states at each pivot when the assigned
direction is reversed. The reversed input $Wu$ also has the
required mixture form since each individual transport acts by
separate bijections and a swap. Cauchy thus reduces the nonconstant
terms to the mean energies just estimated, with no union bound over
adaptive fields. The constant term costs the global endpoint
cut with base multipliers by the sign insertion of lift profiles §4.
For the trilinear test at five boxes in the common-endpoint case
put that endpoint on the input side of lift profiles §5 (3).
After the first squaring the two centered input functions are a
product, so (5) with no remaining variables reduces it to one
repeated source per move, on dimension at most $h^2$. For the
other rows of §1 the plain two-coordinate estimate with three
factors already costs at most six boxes.

Together these are the two deterministic hypotheses of lift
profiles §2 for the requested orientations. The intercalate
fraction is $o(1)$ in probability. On four distinct base cells,
the relabelling of a single part gives uniform independent
one-cell images across those cells. In particular conditional on
the matched slots, the physical pivot at a crossed slot is uniform
for given endpoint tags even if that box relabels an endpoint.
The other crossed slot uses independent data. Thus the coincidence
cost is at most $1/h$ plus $1/m$ for base repetitions. Use lift
profiles §7 for the reverse direction, sampling one tag per actual
vertex, and §6 for the density consequence. This avoids any
assumption of eight independent boxes in the last row of §1.

## 7. Check and comparison with the obstruction

[Integer tests](code/check_codex_image_budgets.py) check all
1,344 affine permutations in dimension three over the binary field
on all ordered triples, a total of 451,584 images. For the operator
calculations they check 226 rows of pair-conjugation kernels over
all derangement cycle types at orders four through six, 13,977
four-letter words for the Gram and ordinary octahedron identities,
and 300 Gram powers over full permutation lists in small examples.
They check finite claims, leaving the uniform arguments above as
hand proofs.

With a common randomized axis and independence on eight boxes, let
$t_*$ be the least number of uniform images sufficient for the
universal three-pivot profile comparison over the growing sizes of
§1. Then
$$
                              4\le t_*\le6 .
$$
For the lower bound use [binary completion](binary-completion.md)
and [eight affine boxes (7)](eight-affine-boxes.md), on an odd
cyclic base and full binary addition fillings. For the upper bound
use (4) and the one-source repetition in §6. The mean test in
the first row is absent in this comparison. The lower bound
concerns the list of colour statistics. It does not show that
three uniform images fail to transfer a positive-density existence
theorem.

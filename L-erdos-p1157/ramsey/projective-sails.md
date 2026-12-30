# Exact seven points in projective products

[PROOF, provisional hand proof] The finite geometry argument in §§1–3 is independent of the positive-density candidate. Sections 4–6 indicate exactly where [quadratic return](quadratic-return.md) and its transfer enter. The general linear Turán problem for the sail has a different host class, see e.g. [The Exact Linear Turán Number of the Sail](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v28i4p39). No claim of priority for the projective restriction.

## 1. Sails in a single binary projective system

Take the lines on the $n=2^d-1$ nonzero binary vectors, $d\ge3$. A sail consists of three lines through a common point and a fourth line meeting all three away from that point. All such configurations span a Fano plane. For a selected family of $m$ lines put $d_x$ for its point degrees and $s$ for its number of sails as unordered four-sets. Then
$$
          16s\ \ge\ \sum_x d_x^2-\frac{3(n+1)}4m
                 \ \ge\ \frac{9m^2}{n}-\frac{3(n+1)}4m .        \tag{1}
$$
In particular a sail-free family has
$$
     m\le n(n+1)/12,\qquad
     \frac{m}{n(n-1)/6}\le \frac{n+1}{2(n-1)}.                    \tag{2}
$$
The second bound tends to $1/2$. Every fixed excess above half gives a cubic number of sails for all sufficiently large $d$.

Indeed in a Fano plane any five lines contain a sail. Their fifteen incidences force a point of degree three, and every further line is a transversal to that pencil. For a fixed selected line $L$ count other selected lines through its three points. Each is in a unique plane with $L$, and the planes on $L$ partition the other $n-3$ points into groups of four. A sail-free plane contributes at most three such lines. If a plane has $k$ selected lines, the total excess over three from all its selected choices of $L$ is $k(k-4)_+$. For $k\ge5$ at least one full pencil occurs and it gives at least $k-3$ distinct sails, so $k(k-4)_+\le 16s_{\rm plane}$. This deliberately loose constant is enough. Summing gives
$$
      \sum_x d_x(d_x-1)\le3m(n-3)/4+16s .
$$
Each sail was in one plane. Use $\sum_x d_x=3m$ and Cauchy to finish.

For even $d$ choose a nondegenerate alternating form $B$. Select a line if $B(x,y)=1$ on a generating pair. This is independent of the pair since every two members of a binary line sum to the third. There is no sail, since for a fixed center $x$ the functional $B(x,\cdot)$ cannot equal one at all three points of a line. Each point has $2^{d-2}$ selected incident lines. Thus (2) is exact in even vector dimension. In odd dimension use a form of radical dimension one. Each nonradical point still has $2^{d-2}$ selected incident lines, and the unique nonzero radical point has none. The proportion is $(n+1)/(2n)$, enough for asymptotic sharpness.

## 2. Additive families and the two shapes

In any linear triple system four blocks on exactly seven points either form a sail or have a matching-rectangle description with two different outer symbols. Indeed a point of degree at least three has degree exactly three and its three blocks already cover all seven points. The fourth block must meet each spoke once, by linearity. Otherwise all degrees are one or two, with five of degree two and two of degree one. The intersection graph on blocks is $K_4$ minus one edge. The two blocks of degree three in that graph meet at the common middle symbol. Their four other points are distinct, and the two disjoint remaining blocks each use one point of each of the two middle blocks. Name these four points $x,y,u,v$ so that the middle cells are $(u,y),(x,v)$ and the two others are $(x,y),(u,v)$. The last two symbols are different.

If all four triples have binary sum zero, the second shape is impossible, since $u+y=x+v$ implies $x+y=u+v$. Thus the exact-seven question in a single binary projective host at any positive density is precisely the sail question. This also applies to the family of product blocks whose projection at every coordinate is a line.

## 3. The all-line part of a product

Let $b_i=2^{d_i}-1$, $N=\prod b_i$, $b_*=\min b_i\to\infty$ and
$$
           \rho=\prod_i(1-1/b_i).
$$
A product block projects in each coordinate either to one point or to a line. Call the latter-only family $\mathcal L$. Its relative size among all blocks is $N\rho/(N-1)$, by the density of ordered cells off the diagonal at every coordinate. Uniformly as $b_*\to\infty$:

* Every subfamily of $\mathcal L$ with relative density at least $\rho/2+\epsilon$ **among all blocks** gives $\Omega_\epsilon(N^3)$ exact-seven sets.
* There is a subfamily of relative density $\rho/2+o(1)$ among all blocks with no exact-seven set.

For the upper bound we may assume $\rho\ge\epsilon$ for large orders. Thus $\sum_i 1/b_i\le\log(1/\epsilon)$. Choose a fixed binary projective source of sufficiently large dimension $d_0$ that (2) is below $1/2+\epsilon/4$. Map its vectors by independent uniform linear injections to each coordinate. Every fixed source line maps uniformly into $\mathcal L$, by transitivity on ordered distinct pairs in every factor and the six orientations. The expected marked proportion on the source exceeds $1/2+\epsilon/2$ for large orders. With positive probability one gets a marked sail, so some fixed source sail succeeds with probability bounded below depending only on $\epsilon$.

A basis of its three-dimensional span has uniform independent **ordered linearly independent triples** as its coordinate images. Their total number is
$$
         \prod_i b_i(b_i-1)(b_i-3)
                 = N^3\prod_i(1-1/b_i)(1-3/b_i)
                 \gg_\epsilon N^3 .
$$
The basis images determine all seven points, with at most $7!$ assignments for any fixed seven-set. This proves the claimed cubic count of exact-seven sails.

For the lower bound mark the blocks in $\mathcal L$ whose line at one fixed coordinate is selected by the alternating form of §1 at that coordinate. The fraction in $\mathcal L$ is $1/2+o(1)$. By §2 any exact-seven set would be a sail. Its projection to that coordinate is a genuine sail. In fact the transversal remains a line, and the projected center cannot be on it since one of the projected spokes would collapse. In binary geometry a center outside a line gives seven distinct points in the resulting sail. This contradicts the choice of the form. No positive lower bound on $\rho$ is required here.

## 4. A single projected point forces different outer symbols

[Conditional on 924] Let $c(\epsilon)>0$ be a uniform positive lower bound on matched probability at ordered density $\epsilon$ for arbitrary products, as in [projective audit](projective-audit.md). For any threshold $b_0$ let $E$ be an arbitrary ordered mark of density at least $\epsilon$ whose every cell is diagonal at some coordinate of order at least $b_0$. Under the original law,
$$
  \Pr(\text{four marks and the outer symbols differ})
                                \ge c(\epsilon)-1/b_0.             \tag{3}
$$
Indeed, condition on the middle cell $(u,y)$ and use its first eligible diagonal site. At that site the other row $x_i$ is independent uniform, and the two outer symbols differ unless $x_i=u_i$. The latter event has probability at most $1/b_0$. There is no sum of those errors over sites. Subtract this bound from the full matched count. The argument works even in the presence of arbitrary other factors within the product class.

For an unordered family orient in all six ways. If its fraction among **all** blocks projecting to a point somewhere on the indicated large factors is at least $\epsilon$ (mass normalized by the total number of all blocks), use $c(\epsilon/2)$ for large $N$. The resulting rectangles in (3) have four distinct block inputs and three distinct outputs disjoint from them by [cyclic subsquares §5](cyclic-subsquares.md). Hence they give exact-seven sets, of the second shape in §2. Dividing by $4!\,6^4$ covers descriptions.

## 5. Sharp thresholds with growing minimum order

[Conditional on 924] As $b_*\to\infty$ the maximum relative block density allowing $o(N^3)$ four-sets on exactly seven points is
$$
                              \rho/2+o(1).                         \tag{4}
$$
More precisely each fixed excess above $\rho/2$ gives a cubic count with a constant depending only on the excess. Split the marks between $\mathcal L$ and its complement. At least half the excess is either in the complement, handled by (3), or above $\rho/2$ in $\mathcal L$, handled by §3. The lower example in §3 has no exact-seven configurations at all. The formula is pointwise along sequences even if $\rho$ has no limit. In particular at diverging reciprocal sum the threshold tends to zero, while at $\sum_i 1/b_i\to\lambda<\infty$ it tends to $e^{-\lambda}/2$.

For ordered marks and just different-outer-symbol matched rectangles in one fixed orientation the corresponding threshold is $\rho+o(1)$. Indeed all ordered cells unequal in every coordinate give density $\rho$ without such a rectangle. A fixed excess gives the result by (3). For unordered families counting only the second shape of §2 the same threshold $\rho+o(1)$ applies by the all-line construction. The factor of two in (4) uses the sails as well.

## 6. A uniform exact-seven palette corollary independent of 924

For every fixed finite palette, the whole block set of any sufficiently large binary projective product has $\Omega_q(N^3)$ monochromatic four-sets on **exactly seven** points. This follows from the older [parallel fillings theorem](parallel-fillings.md) and the finite vector-space Ramsey theorem of [Graham, Leeb and Rothschild](https://fanchung.ucsd.edu/ron/papers/72_09_ramsey_categories.pdf), without the positive-density candidate.

By parallel fillings obtain a fixed positive fraction of successful ordered rectangles in the full orientation pullback of a colour, including the usual deletion of the global diagonal. The event that the two outer symbols agree has probability
$$
             \prod_i\left(1-\frac{2(b_i-1)}{b_i^2}\right)
                 \le \exp\left(-\tfrac43\sum_i1/b_i\right)
$$
by the two local exceptional types (omit any order-one factors). Thus for reciprocal sum above a sufficiently large palette-dependent constant, the different-symbol case gives the conclusion.

For bounded reciprocal sum fix a source dimension $d_0$ such that every $q$-colouring of its binary lines yields a monochromatic three-dimensional subspace. This is the finite vector-space Ramsey theorem for two-dimensional subspaces. The number and total product order of the factors with $d_i<d_0$ are bounded in terms of $q$ and the reciprocal sum bound. Use a constant point on each such factor and independent uniform linear injections on all other factors. At large $N$ there is at least one of the latter. The image is a copy of the source since constants and the injections preserve the Steiner operation. A monochromatic Fano plane contains a sail. Pigeonhole over the fixed source sails, and repeat the basis count from §3 on the large factors, losing only a bounded factor from the small ones. This proves the asserted uniform exact-seven count. It does not imply the same statement for an arbitrary uncoloured positive-density mark.


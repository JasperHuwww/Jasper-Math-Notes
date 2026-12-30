# A four-edge criterion with phases recorded on the matching edges

[PROOF, local draft, unrefereed] This is a version of [compact colours](compact-colours.md) for a family of phases with a cut-uniform distribution. The coordinates on the matched edges that certify the identity may differ from the phases used to predict the diagonals. [Affine lines](affine-lines.md) gives an application.

## 1. Criterion

Let $E$ be a partial Latin table with parts of size $n$, density bounded below, occupancy $F$ on row-column pairs, and matchings $H_s$. Use the four positions
$$
 1=(i,j),\quad 2=(i,J),\quad 3=(I,j),\quad 4=(I,J),
 \qquad J=H_s i,\quad j=H_s I .
$$
Give each ordered matching pair mass $n^{-3}$, obtaining $\nu_n$. Include $i=I$. Every position marginal is dominated by uniform measure $\mu_n$ on row-column pairs. For example at 1 the choice of $s$ determines the rest.

Let $\mathcal C_n$ be a group of circle-valued functions $t$ on **all** row-column pairs, with additive notation and $e(z)=\exp(2\pi\mathrm i z)$. Assume the following three properties.

1. For all nonzero $t\in\mathcal C_n$, uniformly,
$$
  \sup_{|U|,|V|\le1}\left|\mathbb E_{\mu_n} e(t(i,j))U(i)V(j)\right|=o(1).
$$
2. Every $t$ has an edge function $r_t$ on $E$ with
$$
             t_1-t_4=r_t(i,J,s)-r_t(I,j,s)                   \tag{1}
$$
on the ordered pairs. A uniform $o(1)$ error in mean circle distance also suffices.
3. For real tests of modulus at most one, if
$$
 \delta_n(f)=\sup_{t\in\mathcal C_n,\ |U|,|V|\le1}
     |\mathbb E_{\mu_n} f(i,j)e(t(i,j))U(i)V(j)|=o(1),
$$
then uniformly over the second real test $g$,
$$
                  \int f_1 g_4\,d\nu_n=o(1).                 \tag{2}
$$
The implication must hold on subsequences too. The one-variable tests in the suprema may be complex.

Then $\liminf\int F_1 F_4\,d\nu_n>0$. Thus there are $\Omega(n^3)$ nontrivial ordered boxes, since repetitions have mass at most $1/n$. Each uses four distinct edges on at most seven vertices. The same four edges determine only boundedly many orders.

## 2. Selecting phases and bits

Suppose the conclusion fails and take a sequence with box mass tending to zero. Record row bits $x(i)$, column bits $y(j)$ and coordinates $t(i,j)$ from the groups. We use only the first maximization in [compact colours §2](compact-colours.md). At stage $l$, on a further subsequence with convergent joint law including $F$, extend the finite lists so that the limiting squared norm of the conditional expectation of $F$ on the data is within $1/l$ of the supremum over all finite extensions and subsequences at this stage. Old laws persist. Use a diagonal subsequence, filling unused coordinates by zero. Stabilize also whether each fixed finite integral combination of the recorded phases is identically zero. This last step is by further extraction.

In the limiting single-cell probability write $p(x,y,t)=\mathbb E[F\mid x,y,t]$. Any further finite extension along a subsequence leaves this conditional expectation unchanged once the old countable list is included. In fact the energy for any fixed finite sublist together with the new coordinates is bounded by the supremum at every sufficiently late stage. These suprema tend to $\|p\|_2^2$ by increasing projections. Equality of energies gives the assertion.

Take continuous cylinder functions $p_l\in[0,1]$ approximating $p$ in $L^1$ and put $P_n=p_{l(n)}$ on the finite data, with $l(n)\to\infty$ sufficiently slowly. In particular for each fixed $j$,
$$
 \limsup_n\|P_n-p_j\|_{L^1(\mu_n)}\le \|p-p_j\|_1 .
$$
This follows by diagonalizing the finite lists of pairwise distances. Then $\delta_n(F-P_n)=o(1)$. Otherwise append the witnessing phase and bits quantizing the two one-variable tests to a sufficiently small fixed error, take a joint limit and contradict the conditional expectation property. By (2) and symmetry,
$$
                  \int P_{n,1}P_{n,4}\,d\nu_n=o(1).            \tag{3}
$$

## 3. The law of a crossed phase

The limiting data law for $(x,y,t)$ is $\alpha\times\beta\times\sigma$, where $\alpha,\beta$ are the vertex laws and $\sigma$ is Haar probability on the closed subgroup $K$ of the countable torus annihilated by all stabilized zero relations. Indeed all other characters have mean zero even against products of vertex cylinder tests, by assumption 1. The zero relations hold almost surely. Equivalently, the Fourier coefficients determine this probability and show invariance under every translation in $K$.

Give each matching edge the record of its row and column bits and the vector $r$ of the functions in (1). Take a weak limit of the empirical laws of the measures $\eta_s$ giving mass $1/n$ to each record on matching $s$. These are subprobabilities on a compact metrizable space. Write $\tau$ for the limiting law. The antidiagonal record law under the box measure is $\int\eta\otimes\eta\,d\tau(\eta)$. Almost every $\eta$ has vertex marginals dominated by $\alpha,\beta$. The average $\int\eta\,d\tau$ on the two vertex coordinates is
$$
             \left(\int_K p(x,y,t)\,d\sigma(t)\right)d\alpha(x)d\beta(y).
$$
These statements follow by testing continuous functions and using the finite matching marginals.

In a joint limit including the two diagonal phase vectors, $t_1$ has conditional law $\sigma$ given the two entire matched records. For each nonzero character combination, test against a product of two continuous record functions. At fixed $s$ these functions split into a row test at $i$ and a column test at $j$, including the two domain indicators. Assumption 1 applies before summing in $s$. Stabilized zero relations are automatic. Products determine the law. Also $t_4=t_1+r_3-r_2$ and $r_3-r_2\in K$ almost surely by (1) and marginal domination. Individual tags need not belong to $K$.

Writing the two matched records as $(x,y',r)$ and $(x',y,r')$, the limit in (3) therefore equals the integral against their paired law of
$$
         \int_K p(x,y,t)\,p(x',y',t+r'-r)\,d\sigma(t).         \tag{4}
$$
First pass with fixed continuous $p_j$, then use the slow approximation and marginal domination at the two diagonal positions. No continuity of the limiting predictor in the vertex variables is required.

## 4. Positive contribution

There is $c>0$ and a nonnegative continuous $h$ on $K$ with $\|h\|_2\ge c$ such that
$$
 A=\{(x,y):\|p(x,y,\cdot)-h\|_2<c/8\}
$$
has positive product measure. This follows by separability and positive density, first restricting to sections of norm bounded below. It has positive matched edge mass as its sections are nonnegative and nonzero. Choose one cell of a finite tag partition of sufficiently small diameter retaining positive edge mass on $A$. For tags in this cell whose difference lies in $K$, translation by that difference changes $h$ by less than $c/8$ in norm.

We recall the localization step from [compact colours §4](compact-colours.md). Let the retained edge event have mass $a>0$. Take $\epsilon=a/32$. Partition rows into finitely many parts $X$ so that the conditional expectation of $1_A$ given the row part and the whole column has $L^1$ error below $\epsilon a/4$. This is possible by increasing finite bit partitions. Retain only edges at columns for which the relative measure of $A$ in that row part exceeds $1-\epsilon$. By domination fewer than $a/4$ are lost. Some part of measure $v>0$ retains mass $g\ge av/2$. Calling this last event $G$, its paired mass is at least $g^2$ by Jensen. The mass failing one of the two crossed tests of $A$ is at most $2\epsilon v g$ by the row marginal bound for each $\eta$, hence less than $g^2/2$.

On the remaining positive mass, both factors in (4) are within $c/4$ of $h$ in $L^2$. Their inner product is positive, for instance by expanding around $h$. Everywhere else the contribution is nonnegative. This contradicts (3) and proves the criterion.

## 5. Permuting phase coordinates at the crossing

Here is a version allowing an involutive automorphism $t\mapsto t^*$ of the phase group. It is enough in place of (1) that, on the four slots,
$$
 t_4=t^*_1+r_t(3)-r_{t^*}(2),\qquad
 t(2)-t^*(2)=r_t(2)-r_{t^*}(2).                               \tag{5}
$$
Numerals in arguments indicate evaluation at the corresponding record. We use exact identities here. The original case takes $t^*=t$. In [scalar extensions](scalar-extensions.md) the involution transposes a matrix.

At each maximization step adjoin phases in pairs $t,t^*$, allowing duplicate and zero entries. Thus the infinite list has a continuous coordinate permutation $S$ interchanging partners, and $K$ is stable under $S$ by the stabilized relations. Record also the matched phase itself on the edges. The independence argument of §3 is unchanged. For the two matched records the second input in (4) now has argument
$$
                         S t+r'-S r .
$$
This is a measure-preserving map of $K$ for almost every pair, since $r'-S r\in K$. For a single record of phase $z$ and tag $r$ the map $t\mapsto S t+r-S r$ fixes $z$.

We detail the positivity step since this map need not be close to the identity even for identical tags. On $K$ use cylinders centred at a point $z$, with the first $2l$ coordinates restricted to circle distance $<a$ from the centre. They are invariant under the map just described if it fixes $z$. For almost every matched record there is such a cylinder $D$ of positive Haar mass on which
$$
     \sigma\{t\in D:p(x,y,t)>\epsilon\} > (9/10)\sigma(D)
$$
for some rational $\epsilon>0$. Indeed the law of $(x,y,z)$ there has density $p$ with respect to the product. Apply differentiation to the indicator $1_{p>\epsilon}$ as in [compact colours §5](compact-colours.md): first project to finitely many paired coordinates with the vertices, then average the projected function on centred cubes with radii tending to zero. At fixed dimension $d$ the averaging operators have $L^1$ norm at most $3^d$ for radii $1/J$, by partitioning possible centres into grid cubes of side $1/J$. One can equivalently use Haar translation, which gives norm at most one here. Approximation by continuous functions and a diagonal subsequence give convergence almost everywhere. Radii can avoid sphere atoms since at most countably many are excluded and the projected measure is translation invariant.

For clarity one can choose a **fixed** cylinder for a positive edge event. At a qualifying record use an inner radius slightly smaller than $a$ retaining more than $9/10$ of the mass, and perturb the centre, radius and inner radius to rational data. By continuity at the chosen radii we can require the new outer cylinder $D$ to satisfy the displayed bound with $4/5$ instead of $9/10$, and an inner cylinder $D^-$ of mass $>4\sigma(D)/5$. Require the matched phase to be within one eighth of the radius gap of the new centre on all recorded coordinates. These are countably many choices. Fix one of positive edge mass, and further restrict tags to a single part of diameter less than a quarter of the gap on those coordinates. Whenever both edges are retained, $t\in D^-$ implies $St+r'-Sr\in D$ by (5) at the first matched phase and the coordinate permutation.

Take $A$ to be the vertex event in the $4/5$ bound, and localize both crossed vertex pairs as in §4. On that positive mass, the subset of $D^-$ where either factor of the new (4) is at most $\epsilon$ has measure at most $2\sigma(D)/5$. This proves positivity and the extended criterion.

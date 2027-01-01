# Private linear frequencies and a seven-factor test

[PROOF, provisional hand proof] We work over binary vector spaces $V$ of arbitrary finite dimension, varying with the table. On $Y$ the name $\bar y\in V$ has uniform law up to total variation $o(1)$. Write $\chi_\lambda(a)=(-1)^{\lambda(a)}$ for $\lambda\in V^*$. A row reading can vary arbitrarily with the actual $x\in X$.

## 1. Limiting spaces

Use a nonprincipal ultrafilter and the conventions of [adaptive characters §§2–3](adaptive-characters.md). Norms use probability measure. The compact space $\mathcal K$ is the closed span of products of two unary functions, sequences with uniformly bounded values before taking the span. Write
$$
     \mathcal L_R=\overline{\operatorname{span}}\{
                   c(x,y)\chi_{\lambda(x)}(\bar y):
                   c\in\mathcal K,\ \lambda:X\to V^*\}.
$$
Both spaces contain the constants. They are $L^2$ spaces of factors, since the bounded generators form unital algebras. In particular orthogonal projection preserves the unit ball of bounded functions and commutes with multiplication by a bounded member. One justification uses finite lists of generators, continuous approximation to clipping on bounded ranges and Hilbert space closure. A function of modulus at most one has representatives with the same bound by clipping. The column version $\mathcal L_C$ interchanges the axes and uses a uniform name $\bar x$ there.

For countably many specified bounded variables and unary sets we can equivalently take their joint limiting law on the countable product of compact intervals, using indicator coordinates for sets. Finite products have the prescribed moments, so $L^2$ identities and bounds pass to this law. Countable limits in mean are taken after the order limit. Countable disjoint pastings of sets or bounded functions have representatives by slow diagonalization. A null subset of the indexing axis remains null under a partial bijection with full denominators. A null subset of the product is never directly discarded on a prescribed matching.

## 2. Linear expansion

For two frequency maps define their agreement on $X$ by the union of the positive-mass levels of $\lambda(x)+\mu(x)$, each level at one fixed frequency (a sequence independent of $x$). On this set the quotient of their readings is compact. On its complement the supported spaces $\mathcal K\chi_\lambda$ and $\mathcal K\chi_\mu$ are orthogonal. Indeed there the greatest mass of any one frequency difference is $o(1)$. Cauchy over $y$ bounds the squared correlation of the quotient against two unit-bounded unary tests by the collision probability of the difference plus the uniformity error of the names. The same proof applies to any finite sum of frequency maps. The agreement sets respect addition and restriction. In particular taking levels after restricting to a smaller unary set gives the restriction of the original agreement set modulo null sets.

For $h\in\mathcal L_R$, $|h|\le1$, we obtain
$$
                 h=\sum_a c_a(x,y)\chi_{\lambda_a(x)}(\bar y),       \tag{1}
$$
where $c_a$ are compact, supported on unary sets $S_a\subseteq X$, and $|c_a|\le1$. On simultaneous supports distinct indices never agree in the preceding sense, up to null sets. Indeed use the countable union of frequency lists in approximations to $h$, removing from each support all earlier agreements. On removed pieces the old space is contained in the earlier sum by the level decomposition. On the resulting supports take coefficients by compact projection of $h\chi_{\lambda_a}$ there. This yields (1) by orthogonality. For **any** additional frequency, its compact coefficient on a unary set is consequently given on each agreement with a supported term by that term's coefficient times the fixed character on that level. Elsewhere it is zero. This includes additional frequencies specified only after a pivot sequence has been chosen.

## 3. Quadratic classes

Take signs $D(x,y)=(-1)^{P_x(\bar y)}$ for row-dependent binary polynomials of degree at most two. The rank is that of the polar bilinear form
$$
        P(s+t)+P(s)+P(t)+P(0).
$$
Two such families agree locally on the essential union of the sets
$$
                  \{x:\operatorname{rank}(P_x+P'_x+Q)\le d\},       \tag{2}
$$
where $Q$ is any fixed quadratic sequence and $d$ any fixed integer. An essential union is obtained by a sequence of finite unions approaching the supremal measure and then taking their countable union. Every one of the tested sets lies in it up to a null set. The definition respects restrictions and is transitive by subadditivity of rank. On each piece in (2) we have a literal representation
$$
            DD'=\theta(y)(-1)^{q_x(\lambda_1(x)(\bar y),\ldots,
                                               \lambda_b(x)(\bar y))},
                  \qquad b\le d+1,                              \tag{3}
$$
with fixed unary $\theta$ and binary polynomials $q_x$ of degree at most two. Indeed remove $Q$ and take $d$ or fewer linear coordinates for the quotient by the radical. A polynomial with the given polar form on this quotient exists by writing the mixed terms in a basis. Subtracting its pullback leaves an affine function, costing at most one additional linear coordinate. Work on actual sets satisfying the rank test. Thus $DD'$ belongs to $\mathcal L_R$ on the agreement set, by a finite Walsh expansion on each piece.

On the complement, $D\mathcal L_R$ and $D'\mathcal L_R$ are orthogonal. To test against any pair of generators it suffices to add an arbitrary private linear term to $P_x+P'_x$ and prove vanishing cut. Square the correlation by Cauchy in $y$, pairing $x$ with an independent $x'$. For every fixed $d$ the proportion on the remainder with polar difference of rank at most $d$ tends to zero, even uniformly in $x'$. Otherwise a sequence of those $x'$ supplies an omitted fixed $Q$ in (2). For larger ranks the inner product in $y$ has magnitude at most $2^{-d/2}+o(1)$. This follows by squaring the mean, differencing at a uniform increment and using character orthogonality off the radical. Let $d$ increase. These assertions also show that agreement, on an active unary domain, is preserved in both directions under simultaneous relabelling of its indices by a partial bijection and translation of all polynomial arguments by a fixed vector.

## 4. The fibre at a pair of physical points

Extend frequencies by zero and coefficients by zero off their supports in (1). At $x$ form a binary vector space $W_x$ on countably many generators $e_a$, imposing
$$
             \sum_{a\in I} e_a=0
       \quad\text{if } \sum_{a\in I}\lambda_a(x)
             \text{ belongs to a positive-mass fixed level}.     \tag{4}
$$
Here a finite subset $I$ is used and the decision refers to membership of $x$ in the union of these levels as in §2. There are countably many decisions. They define a linear relation space almost everywhere since intersections of level sets give levels of sums up to null sets. Inactive generators are zero. Any countable list of extra maps can be adjoined by the same rule without changing old relations. In particular the old space embeds in the enlargement. Use fair independent bits on a basis to sample a random functional $t$ on $W_x$. This is uniform on every finite-dimensional restriction. We use the notation $\int dt$ for this law. Choosing successive independent generators gives measurability, or one may use just the finite projections.

At $(x,y)$ define a real function of $t$ by
$$
             H(t)=\sum_a c_a(x,y)\chi_{\lambda_a(x)}(\bar y)
                                      (-1)^{t(e_a)} .             \tag{5}
$$
The signs in front of $(-1)^{t(e_a)}$ are the actual readings, retained as bounded variables in the joint limiting law. The series converges in mean square over the pair and $t$, and in $L^2(dt)$ at almost every pair. Indeed on the active supports all those $e_a$ are distinct. There can be a single active zero frequency. Parseval bounds the mean sum of coefficient squares by one.

The passage to (5) preserves the joint law of any finite list of such functions and compact multipliers when all lists use the same space enlarged as above. For finite sums expand any mixed moment. If the total frequency has a fixed level the random sign contributed there is one. On the complement the physical product integrates to zero against any compact multiplier by §2, while its randomized version averages to zero in $t$. This proves equality in law on the bounded ranges for finite sums. Pass to the $L^2$ limits. In particular $|H(t)|\le1$ almost everywhere. The passage is an isometry, and is compatible with bounded products and continuous bounded scalar operations by the joint law assertion and polynomial approximation.

## 5. A continuous test with a well-defined value at zero

For a measurable $|H|\le1$ on this compact binary group of functionals put
$$
 \mathcal D H(t)=
    \int \prod_{\varnothing\ne I\subseteq\{1,2,3\}}
                       H\left(t+\sum_{i\in I} u_i\right)
                           \,du_1\,du_2\,du_3 .                  \tag{6}
$$
For each fixed $t$ every tested argument is uniform. Thus telescoping gives the pointwise bound
$$
              \|\mathcal D H-\mathcal D H'\|_\infty
                              \le7\|H-H'\|_1                    \tag{7}
$$
for functions in the unit ball. This defines a continuous function by finite-variable approximation, including at the specific point $t=0$. If $\sigma(t)=(-1)^{Q(t)}$ with $Q$ quadratic in finitely many bits, then
$$
              \mathcal D(\sigma H)(t)=\sigma(t)\mathcal D H(t).    \tag{8}
$$
The product of all eight signs is one by three differences. Pullback to an enlarged frequency space as in §4 commutes with (6).

Given (1), the value $g(x,y)=\mathcal D H(0)$ is a bounded member of $\mathcal L_R$. Moreover its randomized lift in §4 is $\mathcal D H(t)$. To verify both statements first clip finite partial sums to $[-1,1]$. For the resulting finite model, the integral at zero averages over a finite set of bit patterns determined by the relations (4), a unary function of $x$. It is a finite sum of products of bounded functions of the coefficients and readings. Randomizing the original bits exactly translates the resulting function of $t$, since the relations do not change. Now pass to the limit by (7). In particular
$$
               \langle h,g\rangle=\mathbb E_{x,y}
                                  \int H(t)\mathcal D H(t)\,dt.    \tag{9}
$$
The right side is strictly positive if $h\ne0$. Indeed the inner integral is the eighth power of the third Gowers norm on the compact binary group. It dominates the square of the four-point average by Jensen on the last shift, and the latter four-point average dominates the fourth power of every Walsh coefficient by the convolution identity. These facts pass from finite quotients by bounded approximation. A nonzero $L^2$ function has a nonzero coefficient, so (9) is positive by the isometry.

This construction uses the split into **compact** and **private** frequencies. Literal independent flips of all generators would violate (4). Evaluating a general $L^2$ series at zero would lack the bound (7).

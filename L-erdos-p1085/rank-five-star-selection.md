# Rank five. A dichotomy for stars and simultaneous conditional minors

Local manuscript for [the dense incidence node](next-dense-low-codegree.md).
The geometric incidence input in §1 is a literature theorem. The
reductions and selector below are paper arguments.

Work along a putative excess sequence with $n=|W|$, $e\le nd$,
$e>nd/163840$ and $d/(n^{1/3}L)\to\infty$,
$L=\max(1,\log\log n)$. Use separate row and column copies and the
selected directed graph. A star at a vertex is its set of neighbors,
including on the column shore where its degree can exceed $d$.

After passing to a subsequence one of the following holds.

1. **Reduction to a planar family.** There is a subgraph carrying a
   fixed positive fraction of $e$, on at most $n$ points and $n$
   distinct planar circles after changes of coordinates within disjoint
   blocks. The selected degree cap and row codegree bound persist in
   the original orientation. The unit lift has rank at most four.
   The density constant can deteriorate. In particular this is a
   reduction to the planar problem at arbitrary fixed positive density.
2. **Spread on both shores.** A subgraph with at least $e/2$ edges
   has minimum nonzero degree at least $d/(16\cdot163840)$ and there
   is $\delta=o(1)$ such that no ordinary circle contains more than
   a $\delta$ fraction of any nonempty star on either shore. Any fixed
   list of active anchors, even one chosen adversarially with
   repetitions, admits independent uniform neighbor choices realizing
   all the non-forced minors in §3 with probability $1-o(1)$.

The second outcome gives uniform control **conditional on the anchors**.
The [initial basis argument](next-dense-low-codegree.md) gave positive
probability for independent global edges after restriction. Neither
argument bounds the magnitude of a nonzero minor.

## 1. Concentrated stars [LIT + PROOF]

For each active vertex $a$ let $h(a)$ be the largest number of its
neighbors on one circle contained in the unit sphere $S_a$. This also
bounds the number on any circle, since three points of the sphere on
a circle force the entire circle into the sphere, and any one or two
points lie on a circle there.

Suppose that on one shore $\sum_a h(a)\ge\eta e$ along a subsequence
for some constant $\eta>0$. Keep a maximizing circle at each such star
and its marked edges. Each geometric circle can occur for at most two
stars, by the axis argument. Keep the more populated copy. The result
has at least $\eta e/2$ incidences on at most $n$ distinct space
circles with at most $n$ points.

Greedily take a plane or sphere containing more than
$q=\lfloor n^{3/4}\rfloor$ remaining circles, assign **all** its
remaining circles to it, and remove those circles from consideration.
There are $J\le n/q$ carriers. For the unassigned family use
[Sharir, Sheffer and Zahl, Theorem 1.1](https://arxiv.org/pdf/1208.0053).
For $m$ points and $c$ circles with at most $q$ circles in a plane
or sphere, their bound for all incidences is

$$
 O_\epsilon\left(
 m^{3/7+\epsilon}c^{6/7}
 +m^{2/3+\epsilon}c^{1/2}q^{1/6}
 +m^{6/11+\epsilon}c^{15/22}q^{3/22}
 +m+c\right).
$$

Use $\min(c,q)$ for the theorem's parameter when $c>0$. With
$m,c\le n$ the exponents before $\epsilon$ are $9/7$, $31/24$,
and $117/88=4/3-1/264$. Taking $\epsilon=1/1000$ gives
$o(n^{4/3})$. This use is valid for selected incidences by domination.

Assign each point on the carriers to the first carrier containing
it. A circle assigned later was not contained in any earlier carrier.
It loses at most two points per earlier carrier, since a plane or
sphere cuts a non-contained circle in at most two points. The total
loss is at most $2nJ=O(n^{5/4})$. We still have at least $\eta e/3$
edges for sufficiently large $n$. The blocks now have disjoint point
sets **and** disjoint circle sets. Project each spherical block
stereographically off its finite arrangement and place all the planar
blocks in disjoint disks by similarities. Relift as in
[the rank-four note](rank-four-switching.md). The selected graph is
an isomorphic copy of a subgraph of the original bipartite graph.

The resulting number of vertices $n'$ is at most $2n$ and
$e'\ge\eta e/3$, so $n'd/e'<6\cdot163840/\eta$. This is not the
exact density constant in the frozen listing. The excess survives
since $n'\le2n$ and $n'\to\infty$. Alternatively a single block has
at least $(\eta e/(6n))$ edges per vertex by averaging, though it
need not contain a fixed fraction of all edges.

## 2. Passing to spread stars [PROOF]

Otherwise $\lambda=\sum_a h(a)/e=o(1)$, now summed on both shores.
Remove the stars where $h(a)>\sqrt\lambda\,\deg_{\rm old}(a)$,
losing at most $\sqrt\lambda e$ edges. In the remaining graph
repeatedly remove vertices whose current degree is below either
$\deg_{\rm old}(a)/8$ or $d/(16\cdot163840)$, ignoring isolated
vertices. Summing the removal charges over both shores costs at most

$$
 \frac{2e}{8}+\frac{2nd}{16\cdot163840}<3e/8 .
$$

The result has at least $e/2$ edges eventually. Every surviving star
has circle fraction at most $\delta=8\sqrt\lambda=o(1)$.
The cap remains valid for the intersection with any other unit
sphere, including a tangent point.

## 3. Simultaneous conditional minors [PROOF]

Write $u(x)=(1,x,|x|^2)$ and $v(y)=(|y|^2-1,-2y,1)$, paired by
the dot product. Their pairing $D(x,y)=|x-y|^2-1$ is the actual slack.
Choose any list of active column anchors $b_i$ and row anchors $a_j$.
Independently draw $X_i$ from the surviving neighbors of $b_i$ and
$Y_j$ from those of $a_j$, uniformly with replacement. Their lifts lie
in four-dimensional spaces

$$
 U_i=v(b_i)^\perp,\qquad V_j=u(a_j)^\perp .
$$

Any proper linear subspace of its own space has probability at most
$\delta$ for a draw. Indeed a linear form not identically zero on
that space restricts on the anchor sphere to a nontrivial affine
equation, using $|x|^2=2b_i\cdot x+1-|b_i|^2$ or its counterpart.
The equation cuts a circle, a point, or the empty set. A form
vanishing on the whole sphere would be proportional to its defining
lifted equation, as is also seen by evaluating at the six axial
points of the sphere.

**Multilinear observation.** A nonzero multilinear form on a product
of $l$ such spaces vanishes on the independent draws with probability
at most $l\delta$. Expose a variable while the partially specialized
form is nonzero. The choices that make the remaining form identically
zero are the kernel of a nonzero linear map. Sum the conditional
failure bounds. This also applies to vector-valued forms.

The scalar version for arbitrary finite alphabets and real modules was
checked locally in [P1085Star.lean](review-lean/P1085Star.lean) with
Lean 4.36.0 and Mathlib. The proof starts with an ambient input where
the form is nonzero and replaces coordinates by independent draws.
The map on each replacement is linear. The geometric bound on the
probability of a zero for each nonzero linear form is an explicit
hypothesis. The compiler reported

    'P1085Review.star_zero_bound' depends on axioms: [propext, Classical.choice, Quot.sound]

The geometry, the minor classification and the incidence theorem
remain outside this kernel check.

Here is the complete list for square minors of $D(X_i,Y_j)$,
where all references to anchors are within the chosen submatrix.

| Size | Identically zero on the product of the indicated spaces |
|---|---|
| 1, 2, 3 | Never |
| 4 | All $b_i=b$, all $a_j=a$, and $|a-b|=1$ |
| 5 | All $b_i$ equal or all $a_j$ equal |
| Greater than 5 | Always |

Any other minor of size $s\le5$ is zero with probability at most
$2s\delta$. For lists of lengths $h,k$, the simultaneous failure
probability is at most

$$
 \delta\sum_{s=1}^5 2s\binom hs\binom ks .
$$

In particular one can let both lengths grow with
$\max(h,k)^{10}\delta=o(1)$.

**Verification of the table.** A basic hyperplane fact in dimension
$l$ is that $l$ hyperplanes can provide a basis with one vector
from each unless all the hyperplanes coincide. Take the last one
and first take a vector outside it from a different one. Up to
$l-1$ vectors one can always extend by dimension. The last hyperplane
is different from the span already built. The same argument works
with some whole spaces in the list, by taking a whole space last.

For $s\le3$ choose row vectors from $U_i$ whose span avoids each
of the finitely many vectors $u(a_j)$. At each choice avoid the
span of the previous vectors together with each one of these fixed
vectors. Its dimension is at most three, and a finite union of proper
subspaces cannot cover a real vector space. Pairing against the
chosen rows now maps each $V_j$ onto $\mathbb R^s$, so the columns
can give the identity matrix.

For $s=4$ and the $U_i$ not all identical, fix one nonzero vector
$w=u(a_j)$. The images of the $U_i$ in the quotient by $\mathbb R w$
are hyperplanes or whole spaces. They cannot all be the same
hyperplane, since their preimages would then be identical. The
hyperplane fact gives independent images. Thus the determinant of
the four chosen rows together with $w$ is a nonzero polynomial
on the product of the row spaces. Taking the product for the finitely
many $w$ shows one can avoid them all simultaneously over $\mathbb R$.
Finish by surjectivity as before. If instead the $V_j$ vary, interchange
the sides. For constant spaces on both sides, the restriction of the
pairing has rank three exactly when $u(a)\in v(b)^\perp$, and rank
four otherwise. For $s=5$ use the hyperplane fact on the two sides
separately. Larger minors vanish by the ambient dimension.

## 4. Selected paired bases and limits [PROOF]

For any five column anchors with $v(b_i)$ a basis, the five selected
edges $(X_i,b_i)$ have invertible slack matrix with probability at least
$1-5\delta$. More strongly, with probability $1-O(\delta)$ every
off-diagonal entry and every square minor of size at least two of
this $5$ by $5$ matrix is nonzero. Its diagonal vanishes identically.
Indeed the evaluation map $z\mapsto(z\cdot v(b_j))_j$ sends $U_i$
onto the coordinate hyperplane $z_i=0$. Each indicated square minor
has a permutation term avoiding the diagonal. For size at least two
this follows by matching, since each row excludes at most one column
and the excluded columns are different. The resulting determinant
polynomial is multilinear in the chosen rows. Apply the observation
and a finite union bound. The transpose holds for a fixed row basis.

Such anchor bases do exist on both sides in the spread subgraph.
Each active star spans its entire four-space since $\delta<1$.
Two distinct active anchors have different four-spaces whose sum
is the full ambient space. For another application, prescribe two
selected central edges with different row and different column
anchors. Draw three independent neighbors on each side of the first,
and two on each side of the second. All square minors of the resulting
five-by-five **leaf-to-leaf** slack are simultaneously nonzero with
probability $1-O(\delta)$. The leaf-to-leaf pairs need not be selected
edges. The chosen arms are selected edges.

The determinant tests use independent samples after the centers have
been fixed. Conditioning the arms on a common end, a cycle closure,
or a prescribed further unit pair changes their law. No such
condition can be inserted for free. In particular the table gives
neither an upper bound on the number of dense configurations nor
a bound on the inverse of an anchor matrix.

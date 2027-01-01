# All three matrix views of the punctured cube

[PROOF, provisional hand proof] The endpoint estimate of
[seven-slot transfer](seven-slot-transfer.md) extends to a bound
on the entire tensor of numbers of proofs. For trilinearly close
tables the tensor is stable even against an arbitrary test of all
three physical coordinates together. The trace input is separate
from the trilinear comparison.

## 1. Normalization

Use uniform probabilities on three $n$-sets. An edge density here
is a real tensor $\mu(x,y,z)$ such that integrating its absolute value
over any **one** coordinate gives at most one pointwise. This includes
$n1_T$ for partial Latin $T$ and the constant $d\in[0,1]$.
Take a cube with directions $X,Y,Z$ and delete vertex $000$, leaving
three external variables $x,y,z$. Give the seven slots densities
$\mu_v$, possibly different. Define $W(x,y,z)$ by multiplying all
seven and averaging over the nine internal edge variables. The
direction of each edge specifies its variable's part. In a single
table $W=G_7/n^2$ where $G_7$ counts all ordered proofs including
repetitions. By absolute values and the page formula below,
integrating $|W|$ over any one coordinate gives at most one.

All operators are on probability $L^2$. Thus the ordinary matrix
representing a kernel on sets of sizes $p,q$ is the kernel divided
by $\sqrt{pq}$. Schatten norms use **unaveraged** singular values
of that matrix. For a density $\mu$ put
$$
 K(\mu)=\mathbb E\prod_{v\in\{0,1\}^3}|\mu|_v,
$$
the closed cube with one independent variable on each edge. At
$\mu=n1_T$ this is the usual $\mathcal N/n^4$. At $\mu=d$ it is
$d^8$. Let $K\ge1$ bound all the individual cube moments in use.

## 2. Schatten bound

Viewing $W$ as a matrix with rows $X$ and columns $Y\times Z$, or
in either of the other directions, gives
$$
                          \|W\|_{S_{4/3}}\le K^{3/4}.                \tag{1}
$$
In fact let $D=(a,b,c)$ be the labels in the three internal
$X$-directions. The four slots on the face opposite the puncture
give a kernel $U(x,D)$ by integrating its four $Y,Z$ edges, and
the other three give the path kernel $V(D,y,z)$ after integrating
its two inner letters. Then
$$
        W(x,y,z)=\mathbb E_D U(x,D)V(D,y,z),\qquad
        \|U\|_2^2\le K,\qquad \|V\|_{S_4}^4\le K.                   \tag{2}
$$
For the marginal claim in §1 integrate $x$ first, bounding the
resulting face by one by successive integrations around the opened
square. Then integrate $a,b,c$ in the path. Rotate for other
marginals.

Here are details for mixed slots in (2). The squared Hilbert-Schmidt
norm of the face is bounded by the closed cube with the corresponding
four absolute slot densities repeated across the dividing plane.
Any such cube integral with eight possibly different densities is
at most $\prod_v K(\mu_v)^{1/8}$. Split across one coordinate plane,
fix the crossing variables, and apply Cauchy in them, duplicating
each side onto the other. Continue in the two remaining directions.
Doubling one direction preserves all previous reflection equalities.
At the leaves the whole cube uses just one original density.

For a path slot let $M_a$ be the operator with kernel $\mu_v(a,y,z)$.
It is a contraction by the marginal bounds. The kernel
$C_v=\mathbb E_a M_a\otimes M_a$ on the two pairs is a contraction
and $\|C_v\|_{S_4}^4\le K(\mu_v)$ by expanding the four factors.
The Gram $V^*V$ is a rearrangement of the four indices of the kernel
of $C_1C_2^*C_3$ for the three path slots. This rearrangement
preserves the Hilbert-Schmidt norm, since the four variables are
integrated independently. Thus
$$
 \|V\|_{S_4}^4=\|C_1C_2^*C_3\|_{S_2}^2
       \le\|C_1\|_{S_4}^2\|C_2\|_{\rm op}^2\|C_3\|_{S_4}^2\le K .
$$
Schatten Hölder now gives (1). For a single unweighted table the
sharper constant in this argument is $K(T)^{1/2}K_6^{1/4}$, as
in seven-slot transfer (1), with $K(T)=K(n1_T)$.

In particular for **any** real test $L(x,y,z)$,
$$
              |\mathbb E WL|\le K^{3/4}
                       \min_{\text{three views}}\|L\|_{S_4}.        \tag{3}
$$
For a single table (3) in the $X$ view still holds on inserting
any bounded weight $|w(x,D)|\le1$ on the complete face. This use
of a joint test differs from multiplying a small-box factor by an
arbitrary sign on the whole target and claiming that its norm
remains small.

## 3. From scalar products to the entire tensor

Write
$$
 d_3(L)=\sup_{|a|,|b|,|c|\le1}
               |\mathbb E L(x,y,z)a(x)b(y)c(z)|.
$$
Let $L=W-W'$ be the difference of two tensors as above and
$\xi=d_3(L)$. Then
$$
                       \|L\|_2\le C K^{3/5}\xi^{1/20}.              \tag{4}
$$
Here and below $C$ denotes an absolute constant which may change.
In this argument $\|\cdot\|_2$ on the tensor means the ordinary
probability $L^2$ norm. For three real unit $L^2$ factors the same
product test costs at most $\beta=C\xi^{1/4}$. Indeed truncate the
three factors at $\xi^{-1/4}$ when $0<\xi<1$. At fixed $x$, the
integral of $|L(x,y,z)b(y)c(z)|$ is at most two by Cauchy and
the two marginal bounds. Hence the cost of the $x$ tail is at most
$2\xi^{1/4}$, and likewise on the other axes. For $\xi=0$ the
tensor vanishes and for $\xi\ge1$ use the same marginal bound.

Put $B=2K^{3/4}$. In the $X$ view keep the first $k$ left singular
vectors, and independently do this in the $Y$ view. The respective
discarded $L^2$ errors are at most $C B k^{-1/4}$ by (1) and
$\sigma_i\le B i^{-3/4}$. The projections commute and are
contractions. On the two retained spaces each pair of basis vectors
contracts $L$ to a vector on $Z$ of norm at most $\beta$. The
projected tensor has norm at most $k\beta$. Taking
$k=\max(1,\lceil(B/\beta)^{4/5}\rceil)$ gives (4), with the trivial
bound $B$ also available. One may keep the full input on the
third axis. Only two Schatten estimates were needed in this step.

## 4. Comparing the seven input slots

For two lists of edge densities $(\mu_v),(\mu'_v)$ satisfying §1 put
$D=\max_v d_3(\mu_v-\mu'_v)$. One has, with zero right side at zero,
$$
     d_3(W-W')\le C D\log^3(4/D),\qquad
     \boxed{\quad\|W-W'\|_2\le C K^{3/5}
                         D^{1/20}.\quad}             \tag{5}
$$
In the first inequality no $K$ hypothesis is needed. It concerns
the entire seven-slot average against three external unary factors
bounded by one.

Telescope the slots separately. At any vertex of distance one or
two from the puncture, choose a coordinate where its bit is zero.
In that orientation the vertex is on the three-edge open path.
Fix the two other labels of that path. The opposite square, after
integrating the external factor on its fourth output, gives a bounded
function of the remaining label by the argument of §2. The two sides
of the path give bounded functions of the two other variables at
the changed slot, by the marginal bounds. The cost is at most $D$.

It remains to change the antipode $111$. Condition on its three
incident variables $a,b,c$. On the surrounding hexagon the three
vertices adjacent to the puncture integrate their external factors
to give three kernels $P,Q,R$ bounded in absolute value by one.
The three neighbors of the antipode give contractions $A_a,B_b,C_c$
between the consecutive kernels. The test against the changed
density is
$$
                     \operatorname{tr}(P A_a Q B_b R C_c).         \tag{6}
$$
The orientations of the matrices may be chosen by the direction of
traversal. All are real and transposition preserves the bounds.

Use orthonormal singular expansions of $P,Q,R$, with singular
value lists $p_i,q_j,r_k$ of squared sums at most one. In these
bases (6) is the sum of
$p_i q_j r_k A_a(i,j)B_b(j,k)C_c(k,i)$, where the three coordinate
matrices are contractions. With independent fair signs
$\epsilon_i,\eta_j,\zeta_k$ let
$$
        U_a=\sum_{i,j}\epsilon_i\eta_j\sqrt{p_i q_j} A_a(i,j)
$$
and define $V_b,W_c^*$ cyclically, using the same sign list at
the two ends of each singular index. Their expected product is (6).
The variance of $U_a$ is at most one, since
$$
 \sum_{ij} p_i q_j A_a(i,j)^2
 \le\Big(\sum_{ij}p_i^2 A_a(i,j)^2\Big)^{1/2}
     \Big(\sum_{ij}q_j^2 A_a(i,j)^2\Big)^{1/2}\le1 .
$$
For each even integer $h\ge2$ its $L^h$ norm over signs is at most
$h$. For a linear form this follows with $\sqrt h$ by expanding
even moments and bounding the even multiplicities by all pairings.
Apply the linear bound conditionally to one sign list, then the
triangle inequality in $L^{h/2}$ to the sum of squared coefficients,
then the linear bound on the other signs. This proves an absolute
exponential upper tail, also for the other two factors.

Clip the three factors at $L_0=C_0\log(4/D)$ for a large absolute
constant $C_0$. The expected change in their product at any given
$a,b,c$ is $O(D)$ by Cauchy on the tail event and the sixth moment
bounds. Both antipodal densities have total absolute mass at most
one. After fixing the signs the clipped test costs at most $D L_0^3$
by the definition of $d_3$. This completes the first bound of (5),
and we now upgrade the test before applying §3.

Allow unit $L^2$ tests on the three external variables. At the six
non-antipodal changes the two path factors still have $L^2$ norm
at most one. For each fixed pair of other path labels, the face
factor has $L^2$ norm at most one on the remaining label. Indeed
the nonnegative majorant of the face kernel is substochastic
between its external variable and that label. Either integration
opens the square. Use the truncation in §3 on the input difference,
which has the same absolute pair caps of two. This costs $O(D^{1/4})$
per change. At the antipode $P,Q,R$ still have Hilbert-Schmidt
norm at most one. For example
$|\mathbb E_x u(x)\mu(x,y,z)|^2\le\mathbb E_x u(x)^2|\mu(x,y,z)|$
and one can now integrate in $y,z$. The rest of (6) is unchanged.
Since $D\log^3(4/D)=O(D^{1/4})$, the unit trilinear test on $W-W'$
costs $O(D^{1/4})$. Use this value of $\beta$ directly in §3 to
get the second assertion of (5).

If all seven reference densities are constants in $[0,1]$ one can
omit the logarithm in the first part of (5). Change the other six slots first. At
the antipode the three contractions come from its neighbors, which
are already constant. The test is then constant. More generally
the same argument works if the six non-antipodal references are
constant and the last reference can vary.

## 5. Arbitrary target tests and actual arms

For example if $d_3(n1_T-d)=D$ then
$$
        \|G_7/n^2-d^7\|_2\le C K^{3/5}D^{1/20},\qquad
                   K=\max(1,\mathcal N_T/n^4).                     \tag{7}
$$
Thus $K^{12}D=o(1)$ suffices for mean-square convergence. A query
on an arbitrary target set of density $\alpha$ costs at most
$C\sqrt\alpha K^{3/5}D^{1/20}$ in absolute error in $n^5$ units.
The query may inspect the three owners, the pairs of their tips,
their actual colours or any other information from the table.
For all but $o(n^3)$ triples one has $(d^7+o(1))n^2$ proofs when
the right side of (7) tends to zero. This last assertion alone
does not control a sparse specified list.

There is also a direct count on actual four-entry tests. Test the
puncture by
$$
       L(s,y,z)=H(y,z)G(s,z)F(s,y)F(x,p)
$$
where $(x,y,z),(s,p,z)$ are the two uniquely determined arms, using
zero when either is unavailable. Then $\mathbb E L=Q_Z/n^3$ with
repetitions included. Consequently
$$
 \left|\mathbb E (G_7/n^2)L-d^7 Q_Z/n^3\right|
       \le C\sqrt{Q_Z/n^3}\ K^{3/5}D^{1/20}.                         \tag{8}
$$
For proper hits take $x\ne s$ in both places. The two measures agree
to relative error $o(1)$ when $d$ stays positive and the proper
hit fraction dominates $K^{6/5}D^{1/10}$ by a diverging factor.
Equation (8) retains the reverse cross exactly. It does not lower
bound its price from the other three factors.

## 6. Marginals under only shadow tests

For a single table put $\epsilon=\max\|F-d\|_\Box$, maximizing over
all three shadows with the probability box convention of
[seven-slot transfer](seven-slot-transfer.md). Then
$$
             \|\mathbb E_x W-d^7\|_2\le C K^{1/2}\epsilon^{1/3}.
                                                                    \tag{9}
$$
In the product test on $y,z$, first change the neighbor of $000$
carrying $x$ to $d$. The now free variable $x$ sees no test.
Continue in a connected order on the other six slots, leaving the
antipode last. Such an order exists since the six non-antipodes
form a hexagon. Each slot being changed has at least one incident
variable that is now free, so its integrated difference is a shadow
minus $d$.

For clarity, take unit $L^2$ tests on $y,z$. Use the open path
orientation of §4 at the changed slot. With the two other path
labels fixed, the face term as a function of the changing label
has $L^2$ norm at most one. Indeed $U(x,D)$ as a kernel between
its external variable and any of its three other labels is a
contraction, since the argument of §2 works for any of the four
face slots. This is a norm bound, with no pointwise cap on $U$.
Both path factors have $L^2$ norm at most one as well. If the
free variable is its path label, the face term is constant in
that label. If the free variable is on the path, the path factor
on that side is constant in that variable. In either case the
constant has absolute value at most one. In either case the
operator norm of the shadow error is at most $\epsilon$. The
antipode contributes zero at its last step. Consequently the marginal
difference has operator norm at most $6\epsilon$. It has $S_{4/3}$
norm at most $2K^{3/4}$, by (1) on the $Y$ view and averaging over
$x$ on its input side. Interpolating these two singular-value
bounds proves (9).

In particular, for any real matrix $B(y,z)$ bounded by one, change
the two incident shadows at $x$ using (3). For example the $X$
view of $B(y,z)(F(x,y)-d)G(x,z)$ has $S_4$ norm at most
$\|F-d\|_\Box$. Indeed at fixed $z$ one multiplies rows and columns
by contractions. Average the resulting left Grams in $z$ and use
the triangle inequality for $S_2$. Thus
$$
 \mathbb E_{y,z}\left|\mathbb E_x W(x,y,z)F(x,y)G(x,z)-d^9\right|
       \le 2 K^{3/4}\epsilon+C K^{1/2}\epsilon^{1/3}.                \tag{10}
$$
The test $B$ realizes the sign of the error. All three versions
hold for the same proof supply. No closure at $y,z$ was assumed.

## 7. A common finite comparison

For any $l$ densities as in §1 and $0<\rho<1$ there are three
partitions with at most $2^{\lceil lK/\rho^8\rceil}$ atoms each such
that every product-partition average $\mu'$ has $d_3(\mu-\mu')\le
3\rho$. These averages have the same marginal caps and cube moment
bound. To see the latter, average over independent permutations
inside the atoms on each axis. Expand the cube with independent
choices for its eight slots and use §2 on the permuted absolute
densities.

For the partition on $X$, if a one-axis averaging error exceeds
$\rho$ in $d_3$ on some density, choose witnessing sign tests $a,b,c$
by multilinearity. Split the current partition by $a$. The vector
$u=(a-P_Xa)/\|a-P_Xa\|_2$ is new and orthogonal to the previous
partition space. For this density and the kernel
$D_u(y,z)=\mathbb E_x u(x)\mu(x,y,z)$ one has
$\|D_u\|_{S_4}\ge|\langle b,D_uc\rangle|>\rho$.
The orthonormal list for any one density satisfies
$$
                         \sum_u\|D_u\|_{S_4}^8\le K .
$$
Indeed the pair operator with kernel
$\mathbb E_z \mu(x,y,z)\mu(x',y',z)$ sends the orthonormal
$u\otimes u$ on its row side to the Gram kernels of $D_u$ on
the column side. Sum the squared diagonal entries of its left
Gram and use the fourth trace as in
[Latin tensor norms §1](latin-tensor-norms.md). This gives the
stated split count. Use the same argument on the other two axes
and telescope, since conditional averaging preserves unary caps.

It follows from (5) that at bounded $K$ the **same three partitions**
approximate the entire seven-slot output in $L^2$ to arbitrarily
small fixed error, simultaneously for all choices from a fixed
finite menu. This includes arbitrary fixed colour classes in a
partial Latin table. The partitions can depend on the colouring.
If three additional owner marks enter via the product of their
pair projections, the integral changes by at most the $L^2$
error plus $3K^{3/4}(3\rho)^{1/4}$ for nonnegative marks.
Indeed each pair error has absolute value at most one and its box
fourth power is at most $3\rho$ by freezing the opposite corner.
Apply the argument of (10) once for each change. This comparison
uses three **separate** owner marks. The next note
[on tip tests](seven-tip-tests.md) keeps a joint test on a pair
of tips.

[DATA] [Integer checks](code/check_codex_seven_flattenings.py)
include 270 individual fourth traces, 14,091 rearranged Gram entries,
162 signed tests in the three views, 10,240 sign assignments in
the antipodal identity, and 24 constant-reference telescopes.
These are finite checks and do not verify the general analytic proof.

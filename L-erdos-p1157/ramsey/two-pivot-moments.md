# An explicit retained proportion in each fibre

[Proof modulo finite vector Ramsey, provisional, priority independent review]

## 1. Statement

The conclusion of [two pivots](two-pivots.md) holds if the retained proportion in **each** fibre is at least $12/25=0.48$. It suffices that the lower bound hold up to $o(1)$ on all but $o(M)$ fibres. This supplies a number for the individual-fibre condition. It does not assert that a global average of $12/25$ suffices.

Suppose otherwise. Use the same homogeneous subspaces as in two pivots §1. The mask proportions tend uniformly there to a common $\alpha\ge12/25$. To see this, remove the exceptional base points in the selection and record rounded mask sizes in dimension one. Each prescribed point in a fixed-dimensional random space is uniform. By [masked obstruction §6](masked-obstruction.md) we may also take $\alpha\le1/2$. Add rounded joint records of all the single-line degrees $d_B^c$ and the threshold indicators $W_B^c$ at a given point, over the lines in each fixed subspace. The index $i$ of the point in $B$ will be called the pivot role. As in that note, $d_B^c$ uses the full fibre denominator and both opposite masks. Uniform approximation of bounded continuous functions of these data is enough.

All the arguments through two pivots §2 still hold. They require a positive lower bound on the mask proportions and use no equality at $\alpha=1/2$. In particular for each pair of retained inputs the colour masses are $1/4$ in the limit, the directed supports have size $1/2$ and signs on different lines at a retained hit are asymptotically orthogonal. Use the limiting single-line records below, suppressing the colour when fixed.

## 2. A lower bound from the square root of the degree

With independent uniform retained inputs at any two roles, conditional on a prescribed colour $c$, let $r_c$ be the limiting probability that the remaining hit is retained. The value is independent of the two generating roles. Indeed its numerator in the unrestricted law is the same all-retained event and its denominator tends to $\alpha^2/4$.

For role $i$ define $s_i=2d_i^c/\alpha$ in the limiting one-point law. Then $0\le s_i\le1$ by [two pivots (2)](two-pivots.md). For a retained input at $i$, let $M_{i,c}$ be the mean of $\sqrt{s_i}$ conditional on the support towards another role $j$. This is independent of the choice of $j$, since $s_i$ vanishes outside either support under retention, by the cutoff loss. Under the same conditioning the mean of $s_i$ is $r_c$. In fact the unrestricted integral of $d_i^c$ on the retained part is $\alpha^2 r_c/4$, and the retained support has mass $\alpha/2$.

Let $L_i$ denote the limiting left side of two pivots (3) on one of the ordered line families used there, with either of its two orders. The first family gives $i=2$ and the second $i=1$. The order of the second will be specified later. Then, with $t=\alpha/(1-\alpha)$,
$$
            L_i\ \ge\ \frac12\mathbb E_c
                 \big[M_{i,c}^2+t(1-r_c)^2\big],                       \tag{1}
$$
where $\mathbb E_c$ is uniform over the four colours.

Here are the order and normalization details. In either family all ordered pairs of different lines in the chosen order have a common marked type. For the prefix family the reduced coordinates of the pivot and two lines are $4,D_1,D_4$ up to the chosen order. For the suffix family they are $1,D_1,D_2$ up to order. The order can be reversed in the mean of $d_B^c W_D^c$ at cost $o(1)$. Indeed split the order in equal halves, discarding at most one line. The averages of $d_B^c$ in the two halves differ in $L^2$ by $o(1)$, since the pairwise products at distinct indices have common mean up to $o(1)$ by homogeneity. The same holds for $W_D^c$. Compare the two cross products of half averages. Homogeneity identifies each of their expectations with the respective full ordered average up to $o(1)$. This justifies symmetrization even though the upper estimate will use a specific orientation.

For $B\ne D$ the symmetrized product is at least $\sqrt{d_B^c W_B^c}\sqrt{d_D^c W_D^c}$ by AM–GM. Removing the two indicators under the radicals costs $O(\sqrt\theta)$ where $\theta$ is the support cutoff. Now restore equal lines at vanishing cost and apply Jensen separately on retained and unretained pivot points. In the retained class the conditional mean of $\sqrt{d_i^c}$ is $\sqrt{\alpha/2}\,M_{i,c}/2$. On the complement the conditional mean of $d_i^c$ is $\alpha^2(1-r_c)/(4(1-\alpha))$. To bound the mean square root below there use $\sqrt d\ge\sqrt{2/\alpha}\,d$ in the limit by the cap. Multiply the squared conditional means by the class proportions and sum, then divide by the input mask mass $\alpha^2$ and sum over colours. This gives (1).

## 3. Coupling the pivot roles

We need two inequalities. First,
$$
                          M_{1,c}M_{2,c}\ge r_c^{3/2}.                 \tag{2}
$$
At finite size use independent retained inputs at 1 and 2, each restricted to its own directional support in colour $c$ towards the other input. This product differs by $o(1)$ in total variation from the pair conditional on the actual colour. Let $H$ indicate actual retention of the output. Its row and column means $h_1,h_2$ under the restricted product differ in $L^1$ from the corresponding $2d_i^c/\alpha$ by $o(1)$. Indeed integrate the symmetric difference between the rectangle and the actual colour after intersecting each with output retention. Divide by the opposite retained support proportion tending to $\alpha/2$, and use the bounded density cost of restricting the first input. The means of square roots therefore converge to $M_{i,c}$.

Write $r=\mathbb E H$ at this finite stage. By Hölder on the product law, with ratios taken as zero where their denominators vanish,
$$
 r^3\le\mathbb E(H/\sqrt{h_1})\,\mathbb E(H/\sqrt{h_2})\,
                         \mathbb E(H\sqrt{h_1h_2}).
$$
The first two factors equal the means of $\sqrt{h_1},\sqrt{h_2}$. The last is at most $\sqrt{r\mathbb E(h_1h_2)}=r^{3/2}$ by Cauchy and independence. This proves (2) including the zero case.

Next let $\delta_{i,c}$ at a retained input of role $i$ be the limiting probability of disagreement between its two signs of colour $c$ towards the other two roles. Put $\delta_c=\max(\delta_{1,c},\delta_{3,c})$ and $d=\mathbb E_c\delta_c$. Under retention at 2 we have $s_2\le1-\delta_c$. Indeed to generate a retained triple in colour $c$, a retained input at 1 must belong to both supports, up to cutoff losses. That intersection has conditional measure $(1-\delta_{1,c})/2$ by the half sizes. Use the Latin matching bound, and likewise at 3. Thus
$$
          M_{2,c}^2\ge r_c^2/(1-\delta_c),
$$
with the bound zero at $\delta_c=1$, when $r_c=0$. For role 2 the upper estimate $L_2\le1/4$ of masked obstruction §6.3 still holds, by choosing the orientation according to the single complementary pair on one of the two outside roles. Minimizing $r^2/(1-\delta_c)+t(1-r)^2$ gives $\alpha/(1-\alpha\delta_c)$. By (1) and convexity we obtain
$$
            \frac14\ge L_2\ge\frac{\alpha}{2(1-\alpha d)},
                 \qquad d\le 1/\alpha-2\le 1/12.                     \tag{3}
$$

## 4. Choosing an ordering despite changes of pattern

For a fixed direction, the four signs form a balanced pattern at a typical retained input. Its type is the unordered complementary pair, or equivalently the pattern modulo a common sign. Opposite directions use disjoint collections of types. At each role $i=1,3$ the probability of a change of type between targets is at most $2\mathbb E_c\delta_{i,c}\le2d$, since different types disagree on exactly two colours.

In the notation of [two pivots §5](two-pivots.md) we claim one order gives
$$
                              L_1\le1/4+d.                              \tag{4}
$$
The exclusion of equal signs on the two external tests, the vanishing of the first moments and the rectangle replacement hold there without (6) of that note. Thus the charge is at most one quarter times one plus the limiting value of
$$
                \frac14\sum_c \mathbb E[G_Y^c K_Y^c]\,
                                     \mathbb E[G_Z^c K_Z^c],          \tag{5}
$$
where $G_Y,G_Z$ are the supports in sign form on the transversal for directions 23 and 32. The two $K$ vectors are the products of the two external signs at the corresponding input. The discarded terms vanish by orthogonality at each input. A pointwise exceptional event of probability $\xi$ in the independent pair of inputs contributes at most $\xi$ to (5).

* If 13 uses just one type, take the second row of two pivots (7). With probability at least $1-2d$ the two external patterns at $Z$, of directions 12 and 13 on separate lines, have this same type. This follows by the **marginal** bound on direction 12. On this event $K_Z$ is constant over the colours. The argument with three patterns of direction 23 in that note makes the dot product zero.
* Otherwise 13 uses two types and 31 uses the remaining type $P$. If 21 uses only $P$, take the first row. Both appearances of 32 have type $P$ except with total probability at most $4d$, and 21 and 31 have it always. Thus both $K$ vectors are constant over the colours except on this exceptional event. The two $G$ patterns are orthogonal.
* If 13 uses two types and 21 uses a type $C\ne P$, direction 12 excludes $C$. Write $A$ for the other type of 13. The probability of $C$ in direction 13 and that of $P$ in direction 12 are each at most $2d$ by comparison on the same line. Thus in the second row the two external patterns at $Z$ have type $A$ except with probability at most $4d$. Apply the first case on their agreement.

In every case (5) is at most $4d$. This proves (4).

## 5. Numerical separation

Combine (1)–(4) with weights 1 and 2. We have
$$
 \frac56\ge L_1+2L_2
       \ge\mathbb E_c\left[\sqrt2\,r_c^{3/2}
                         +\frac{18}{13}(1-r_c)^2\right].
$$
For $z=\sqrt{2r}$ use the tangent in $r$ to $\sqrt2\,r^{3/2}=z^3/2$ at $z=24/25$, obtaining the lower bound $(36/25)r-(24/25)^3/4$. Adding the quadratic and minimizing over real $r$ gives $13194/15625$, strictly above $5/6$ by $1039/93750$. This proves §1.

For orientation-independent comparison, if each of the six directions has one fixed type, the two $K$ vectors are constant over colours for either suffix order. Then $L_1\le1/4$ as well. Equations (1) and (2) yield $\mathbb E_c[r_c^{3/2}+t(1-r_c)^2]\le1/2$. No fixed-type assumption was used for the $12/25$ result.


## 6. Checks

The [checker](check_two_pivot_moments.py) passed 10,795 prefix comparisons, all 1,728 assignments of nonempty opposite-disjoint pattern families, 2,340 supported products on the selected events, 70,208 binary boards through order four in the indicated sizes and the exact scalar inequalities. It found 1,656 nonzero products on exceptional events. The tangent in §5 is in the variable $r$ at $r=(24/25)^2/2$. Its remainder for $z=\sqrt{2r}$ and $a=24/25$ is $(z-a)^2(2z+a)/4$.

# Cyclic orders, stability and a simultaneous restriction

[PROOF, provisional hand proof] Suppose all three shadows of a partial Latin table have cut discrepancy $o(1)$ from the same fixed $d>0$. This includes the [half cap §7](half-cap.md) regime but does not require the flip or any assumption on four entries. Use three arbitrary linear orders. As in [ordered tips](ordered-tips.md), a uniform loose triangle has entries
$$
                 (a,y,z),\quad (x,b,z),\quad (x,y,c).
$$
Write $p_{XY}=\Pr(x<a,y<b)$ and permute the notation. We prove
$$
     \frac16-o(1)\le p_{XY}\le \frac13+o(1),\qquad
     p_{XY}+p_{YZ}+p_{ZX}\ge \frac{23}{36}-o(1).                   \tag{1}
$$
In the second inequality one can add an absolute positive constant depending on $d$ for fixed $d$, as discussed in §6. All inequalities hold after arbitrary independent reversals. In particular at the half cap the proportion with at least two positives has lower limit at least $23/72$, since the sum counts a triangle at most three times. The joint restriction does not assert attainment of the stated lower bound.

## 1. Sampling two arms

We use the ranks divided by $n$ as real coordinates, writing $x$ for both the letter and its coordinate when no ambiguity results. At $z$ take the two arms $(x,b,z),(a,y,z)$ in order. With $m_z$ the size of its matching, this law weights $z$ by $m_z(m_z-1)$ and is uniform on the distinct pairs there. The additional test $F(x,y)=1$ gives precisely the triangle law. For bounded functions of the **four ranks**, piecewise continuous away from a fixed finite collection of coordinate thresholds or ties within a part, we can omit this test up to $o(1)$ error in expectation. Approximate on a fixed grid and use the cut of $F$ at each $z$ with injective coordinate projections. Ties within a part cost $O(1/L)+o(1)$ on an $L$-grid, since an arm pair is determined by $z,x,a$ or by $z,b,y$. One may also include arbitrary bounded weights depending only on the pivot $z$.

In the arm law each single rank is asymptotically uniform conditional on a typical pivot, in the sense of uniform prefix discrepancy. This follows by the cuts of $G,H$, testing fixed grids first. The same holds for any two ranks from different arms, which are conditionally independent up to the requirement of distinctness. For two ranks in one arm it holds **unconditionally** by the $F$ cut, since $m_z=dn+o_{L^1}(n)$. This proves in particular that each sign has probability $1/2+o(1)$.

## 2. A finite parity identity

For a permutation $\pi$ on $[m]$, let $I$ count inversions and $B$ unordered triples on which the induced permutation is odd. Then
$$
                   B=mI-\sum_i(i-\pi(i))^2 .                      \tag{2}
$$
The sum of the inversion counts on triples is $(m-2)I$. Subtract twice the number with at least two inversions. These are precisely the triples having the extreme positions inverted. Thus subtract $2\sum_{i<j,\ \pi(i)>\pi(j)}(j-i-1)$. Now $\sum_{\rm inv}(j-i)=\sum_i i(i-\pi(i))$, by taking the coefficient of each position. This proves (2), also for $m\le2$ by inspection.

For the matching at $z$ sorted by the two orders let $I_z,B_z$ be these counts. Equation (4) of [tip circulation](tip-circulation.md) holds here by §1. The ranks in a typical matching divided by $m_z$ agree with global normalized ranks up to $o(1)$ uniformly, so the mean squared displacement tends to $1/6$ by the last assertion of §1 on an arm. Consequently
$$
       \Pr_{\rm three\ arms}(\text{odd at }z)
                 =6(p_{XY}-1/6)+o(1).                             \tag{3}
$$
Here one may weight $z$ by the number of ordered distinct triples or choose it uniformly, assigning zero on small matchings. All the indicated pivot laws differ by $o(1)$ in total variation from uniform, since $m_z/n\to d$ in mean. This gives both individual bounds of (1). The sharp examples of [tip circulation §5](tip-circulation.md) already have density half.

## 3. Inverse statement and transfer of the endpoint

Write $\|\cdot\|_{\mathbb T}$ for distance to the nearest integer. There exist shifts $t_z$ such that
$$
        \mathbb E_{(x,b,z)\in T}\|b-x-t_z\|_{\mathbb T}
                       \le 6(p_{XY}-1/6)+o(1).                    \tag{4}
$$
Indeed cut both cyclic orders immediately before a common anchor arm. Among two other arms, an inversion in the cut orders means exactly that the triple with the anchor has odd permutation. The mean number of inversions over anchors is $3B_z/m_z$. Choose a minimizing anchor. The sum of absolute rank displacements in the cut orders is at most twice their inversion count. Divide by $m_z^2$ and take $t_z$ to be the difference of the original normalized ranks of the anchor. Replacing the two within-matching ranks by the global ones costs $o(1)$ in mean, proving (4). In particular $p_{XY}=1/6+o(1)$ forces concentration on circular translations with a uniform limiting shift law by the $F$ cut. Conversely such concentration makes the probability in (3) vanish. Three independent ranks at a typical pivot are separated on the circle outside an event of arbitrarily small probability, and an $o(1)$ perturbation of a rotation preserves cyclic order there. At $1/3$ the same conclusion uses reflected translations.

There is also a direct stability statement for the other two comparisons. Put
$$
       U_X=1_{x<a}+x-a-1/2,\quad U_Y=1_{y<b}+y-b-1/2,
       \quad U_Z=1_{z<c}+z-c-1/2 .
$$
For two matched arms the absolute value of $U_X+U_Y$ is the absolute difference of the fractions of the two rank circles traversed from the first to the second arm in their respective positive directions. Replacing global by local ranks gives $o(1)$ mean error. The difference is bounded by the fraction of third arms giving different circular orders, counting with denominator $m_z$. This last quantity is a function of the two arm labels which need not be a rank test. To avoid a transfer assumption, first take the mean of the **absolute difference** under the arm law using §1, and only there apply the bound by third arms. This proves
$$
                  \mathbb E|U_X+U_Y|\le6(p_{XY}-1/6)+o(1).         \tag{5}
$$
In particular at the lower endpoint the other two joint probabilities must sum to $1/2+o(1)$ by §4.

## 4. A joint inner product

Under the triangle law,
$$
            \mathbb E U_X^2=1/12+o(1),\qquad
            \mathbb E U_X U_Y=p_{XY}-1/4+o(1).                    \tag{6}
$$
The first equality uses the limiting independent uniform pair of ranks. For the second, terms with two rank differences disappear by the four two-rank limits in §1. For the term $(x-a)1_{y<b}$ first omit the cross by §1, then condition on the arm $(x,b)$ and use the uniform rank law on the other arm for $y$. This replaces $x1_{y<b}$ by $xb$ in mean. The other term similarly gives $a(1-y)$, with the same mean $1/4+o(1)$. Interchange parts for the remaining mixed term. Thus
$$
            |p_{XZ}+p_{YZ}-1/2|\le3(p_{XY}-1/6)+o(1)
$$
by (5). In the half regime this last inequality holds with $1/2$ on the left replaced by $\Pr(Z+)$ even for an arbitrary tournament on $Z$. Multiply $U_X+U_Y$ by $1_{Z+}-1/2$ and use the conserved marginals of [tip circulation §2](tip-circulation.md) on both rank differences.

The basic nonnegativity of the squared norm of $S=U_X+U_Y+U_Z$ gives the simultaneous lower bound $5/8-o(1)$ from
$$
              \mathbb E S^2=2(p_{XY}+p_{YZ}+p_{ZX})-5/4+o(1).
                                                                    \tag{7}
$$

## 5. Using the three actual owners

Give $(x,y)$ the phase $\exp(2\pi i(x-c))$ where $c$ is its actual owner. Give $(y,z),(z,x)$ the phases from $y-a,z-b$ respectively. On each actual triple the product is one. On a loose triangle the product is $-\exp(2\pi i S)$. There are $(d^3+o(1))n^3$ shadow triangles and only $O(n^2)$ of them are actual entries. By [phase triangles (5)](phase-triangles.md),
$$
                 \mathbb E\cos(2\pi S)\le 1/2+o(1).
$$
For $u\ge0$ the tangent inequality
$$
       \cos(2\pi\sqrt u)\ge 1/2-3\sqrt3\,\pi(u-1/36)                \tag{8}
$$
holds. The function is strictly convex for $0\le u\le1/4$ by $\sin t-t\cos t>0$ for $0<t\le\pi$. Beyond this interval the right hand side is below $-1$. Thus $\mathbb E S^2\ge1/36-o(1)$. Equation (7) proves (1).

## 6. Strictness by a finite colouring

For each of the three shadows partition its phases into $24$ equal arcs and record the three arc indices on each actual entry. Some class has at least $dn^2/(2\cdot24^3)$ entries. Its shadow contains that many edge-disjoint triangles, so by the ordinary graph triangle removal lemma as in [grid lists §1](grid-lists.md) it contains $\Omega_d(n^3)$ triangles. The product at each is within $3/24$ turns of one by comparison with an actual entry of the class. Removing actual entries leaves the same order of count and gives $|S|\ge 3/8$ on the remaining triangles. The slack in (8) on $u\ge9/64$ is bounded below by a positive constant. Substitution in §5 proves a strict positive improvement in (1), with no explicit size asserted. These arguments concern distributions of loose triangles. They do not prove that the tips of any one such triangle have an occupied pair.

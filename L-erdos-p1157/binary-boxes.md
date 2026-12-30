# Nearly closed boxes in mixed products without exact repair

[PROOF, provisional hand proof for priority review] The exact repair from [approximate subtables §1](approximate-subtables.md) fails already in one growing binary projective factor. The relative four-cell threshold still holds. The point is to prove stability under the **random ternary image** of [ternary gap §3](ramsey/ternary-gap.md). The argument for that stability uses the ordinary cell law and its coordinate diagonals. It requires no inverse theorem for the binary factors.

## 1. Statement

Fix $b$ and $\alpha>0$. Take any product of Latin tables of orders bounded by $b$ and binary projective Steiner tables of arbitrary orders. Write $N$ for the total order. In the three separate parts let $U,V,W$ be indicators of sets of common density $a\ge\alpha$. Use uniform independent $x,y$ and their entry $z$. There are $\delta,\epsilon,c>0$ depending only on the two fixed parameters such that, if
$$
          \mathbb E U(x)V(y)(1-W(z))\le\delta,                    \tag{1}
$$
then selecting at least $(1/2-\epsilon)(aN)^2$ cells with all three vertices in these sets forces at least $c(aN)^3$ four-sets on at most seven points, for sufficiently large $N$.

We use the nine-function **relative** theorem in [histogram compression §6](histogram-compression.md) on the bounded part. If in that part all factors meet (P), one can instead use [large subtables §7](large-subtables.md) as the nine-function input. The following reduction also uses the exact repair theorem for bounded Latin products and the three binary comparisons of ternary gap. There is no need to change the binary step law.

For the proof assume a contrary sequence with (1) tending to zero, $a\to a_*\ge\alpha$ and subcubic count at relative density at least $1/2-o(1)$. Write $E$ for the selected indicator. By pairwise independence and equal densities, the probability of exactly two of $U,V,W$ being one is three times the left side in (1). We call this the defect. Thus it tends to zero. The same setup works when the three densities differ by $o(1)$.

## 2. A slice observation

Choose a single projective coordinate $P=\mathbb F_2^d\setminus\{0\}$, of order $p$. Write $t*u=t+u$ for $t\ne u$, and $t*t=t$. Use $U_t,V_t,W_t$ for the vertex indicators on the remaining table after fixing that local vertex. Distances $D_U(t,u)$ are the measures of the symmetric differences of the two indicated slices, and $O_U(t,u)$ are the measures of their intersections. Use analogous notation for the other axes.

Suppose along a sequence that the densities of all three kinds of slices tend to $a_*$ in mean absolute error over the local index, and the defect tends to zero. Then
$$
          \mathbb E_{t,u} O_W(t,u)D_W(t,u)=o(1).                  \tag{2}
$$
This part holds at every order and for other Latin coordinates as well, with the appropriate divisions.

To see it, fix independent uniform local symbols $t,u$ and a local column $j$. Write $i,i'$ for the rows at $(j,t),(j,u)$ respectively. In the other coordinates, let $P_z$ take rows to columns on the matching at symbol $z$, and $C_y$ take rows to symbols at column $y$. For a local edge $(i,j,t)$ put
$$
 \begin{split}
 e(i,j,t)&=\mathbb E_z W_t(z)\,
                 \Pr_x\{U_i(x)\ne V_j(P_z x)\},\\
 e'(i,j,t)&=\mathbb E_y V_j(y)\,
                 \Pr_x\{U_i(x)\ne W_t(C_y x)\}.
 \end{split}
$$
Each term averages to at most the defect. The triangle inequality and Latin bijections give
$$
 \begin{split}
 O_W(t,u)D_U(i,i')&\le e(i,j,t)+e(i',j,u),\\
 (\mathbb E V_j)|D_U(i,i')-D_W(t,u)|&\le e'(i,j,t)+e'(i',j,u).
 \end{split}
$$
Average and use convergence of the column slice densities to $a_*>0$. This proves (2). The same proof applies to both other orientations.

## 3. The extra diagonal comparison on a growing factor

Assume in addition $p\to\infty$ and that conditional on the three local letters all being the same uniform $t$, the defect still tends to zero. Then
$$
                       \mathbb E_{t,u}D_W(t,u)=o(1)              \tag{3}
$$
and similarly on both other axes. In particular for resampling this coordinate the probability of changing any of the three memberships tends to zero.

Here is the effect of the additional hypothesis. The row version of the second distance inequality above gives
$$
         D_V(t,u)=D_W(r*t,r*u)+o_{L^1}(1)
$$
both for three independent uniform indices $r,t,u$ and for the choice $r=t$ with $t,u$ independent. Indeed the only extra error is the average local error on the diagonal, and $U_r$ has limiting density $a_*$ in mean. Comparing the two evaluations gives
$$
              D_W(t,t*u)=D_W(r*t,r*u)+o_{L^1}(1).
$$
Extend $D_W$ arbitrarily in $[0,1]$ to zero indices. Replace the three nonzero letters by uniform group elements and the products by binary addition, losing only $O(1/p)$ in mean. The transformation $(t,u,r)\mapsto(t,w=t+u,d=r+t)$ is invertible. Hence for independent uniform group variables
$$
                  D_W(t,w)=D_W(d,d+w)+o_{L^1}(1).                \tag{4}
$$
The two sides are independent given $w$. Replacing $t$ by a second independent copy shows that the left side is close to its conditional mean in $L^1$. By symmetry it is also close to a function only of $t$, so it is close to a constant in mean. But $\mathbb E O_W\ge(\mathbb E W)^2$ by Jensen over the remaining vertex. Equation (2) forces the constant to tend to zero. This proves (3).

## 4. Fixed factors and exceptional positions

For a fixed $p>1/\alpha$, if all slice densities converge to $a_*$ then (3) still holds. Pass to limits for all pair distances. Identity (2) and its rotations say that on each axis any two slices are identical in the limit or have vanishing intersection. Equality of slices in this sense is an equivalence relation. The Latin translations preserve these equivalences in every orientation by the distance inequality in §2 and positive limiting densities. Thus the product of two classes lies in one output class, and the same holds for divisions. This is a Latin quotient. The classes have equal sizes since the translations map entire classes bijectively and act transitively between points via two successive translations. A binary projective table admits no nontrivial proper such quotient by [large subtables §8](large-subtables.md). Singleton classes would give $p$ pairwise almost disjoint sets of limiting density $a_*$, impossible. Thus all slices agree in measure in each orientation.

We explain why imbalance costs only boundedly many fixed-order exceptions. On **every** fixed-order coordinate the limiting slice densities $a_i,b_j,c_k$ at each local cell obey
$$
                     a_i b_j=a_i c_k=b_j c_k,
$$
by counting contributions with two memberships and using the defect. The positive supports therefore form a subsquare and the positive proportions have one common value, since any two active labels on different sides complete inside the supports. A proper subsquare has relative order at most $1/2$. Consequently either all proportions equal $a_*$ or each of the three variances of the slice means is at least $a_*^2$.

Put all projective factors of order at most $\max(3,1/\alpha)$ among the bounded factors. On the others call a position exceptional if the sum of the three variances of the slice means is at least $\alpha^2/2$. The number of these positions is bounded in terms of $\alpha$, by orthogonality of the one-coordinate projections separately on each axis. Pass to a subsequence so each such position has either fixed bounded order or order tending to infinity. Move the former to the bounded list. Its enlarged bound is fixed along this subsequence, which suffices for a contradiction proof of existence. All remaining **fixed-order** choices of one binary position have all three variances tending to zero, by the preceding dichotomy.

## 5. A support of positive weight cannot carry positive energy

Split each vertex function into orthogonal tensor blocks according to its support $S$ in the remaining binary positions. Use the centred space at each index in $S$, the constant space at every other remaining binary position, and unrestricted dependence on the bounded part. Write $U_S,V_S,W_S$ for these blocks and $w(S)=\sum_{i\in S}1/p_i$ for their weight. We claim for every fixed $\lambda>0$,
$$
             \sum_{S:w(S)\ge\lambda}\|U_S\|_2^2=o(1),             \tag{5}
$$
and likewise for $V,W$.

First, the maximum norm of a single such block tends to zero. Suppose instead $\|U_S\|_2\ge\eta>0$. At each $i\in S$ the mean symmetric difference on resampling the $i$th row coordinate is at least $2\eta^2$ by orthogonality. Choose $i\in S$ with probabilities proportional to $1/p_i$. For a random ambient cell let $Z$ count coordinates in $S$ with equal local indices. These events are independent, with probabilities $1/p_i$. Hence
$$
 \mathbb E_{i}\Pr(\text{defect}\mid\text{diagonal at }i)
     =\frac{\mathbb E 1_{\rm defect}Z}{w(S)}
     \le\sqrt{\Pr(\text{defect})(1+1/\lambda)}=o(1).             \tag{6}
$$
The weighted mean of the three slice variances tends to zero as well. On orders at most any fixed $K$ this follows by §4, since any contrary choice has a constant-order subsequence. On larger orders their weighted mean is at most $3/(K\lambda)$ by the one-coordinate variance bound. Thus there is a position $i$ with small conditional defect and small variances simultaneously. Along a further subsequence its order is fixed or tends to infinity. Sections 3 and 4 both contradict the resampling lower bound. This proves the maximum assertion.

To pass to the sum, let $U'$ be the projection to the supports in (5). The defect implies
$$
 \mathbb E_y V(y)W(L(x,y))=a\,U(x)+o_{L^2(x)}(1).
$$
For $U(x)=1$ use the probability of $V=1,W=0$, and for $U(x)=0$ use the probability of $V=W=1$. Pair with $U'$. In the trilinear average only equal supports on all three sides can survive by pairwise independence at each separate coordinate. Each trilinear term is at most $\|U_S\|_2\|V_S\|_2\|W_S\|_2$ in modulus by Cauchy and pairwise independence of $x,y$. Consequently
$$
   a\|U'\|_2^2
       \le \max_{w(S)\ge\lambda}\|U_S\|_2
                        \sum_S\|V_S\|_2\|W_S\|_2 + o(1)=o(1).
$$
This proves (5). In particular no upper bound on the total reciprocal sum of the factor orders is assumed.

## 6. The ternary image sees a common box

Use the simultaneous random maps on the remaining binary positions from [ternary gap §3](ramsey/ternary-gap.md). Each of the nine plane positions gets one vertex on each axis, forming a genuine cell. In an individual factor of order $p$, two different external letters on the same axis agree in the image except on the active branch of probability $3(p-1)/p^2$. Given activity their ordered images are uniform distinct vertices by block uniqueness and the random orientation. Under the two constant branches the common letter is uniform. Thus the transition between their values has eigenvalue
$$
                          1-3/p
$$
on the centred space. If the external letters coincide the eigenvalue is one. The bounded coordinates are held the same when comparing two such vertices.

At the nine plane positions regard the restrictions of $U$ as indicators of subsets of the bounded row set. The expected distance between any two of these restrictions is at most
$$
        2\sum_S\Big(1-\prod_{i\in S}(1-3/p_i)\Big)\|U_S\|_2^2
             \ \le\ 6\lambda+2\sum_{w(S)\ge\lambda}\|U_S\|_2^2 .
$$
Use (5) and then let $\lambda\downarrow0$. The same holds for columns and symbols. For each realization keep the three restrictions at one fixed plane cell as reference, denoting them by $U^0,V^0,W^0$ on the bounded product. The expected sum of the distances to the corresponding reference sets over all other cells tends to zero. At that reference cell the expected defect in the bounded table is precisely the original defect by uniformity of the image. In particular with probability tending to one these three restrictions form a nearly closed box, possibly with very few vertices. This reasoning does not condition the original defect on a prescribed rare projected cell.

## 7. Relative half gap

Apply the half cap to the selected partial table on the three vertex sets of size $aN$. Its relative density tends to half and all three projected signs have vanishing cut discrepancy there. Consequently in the **ambient** uniform experiment each probability of two matched marked cells with both crosses present, or with both crosses absent, tends to zero. For the latter, compare the two probabilities by summing the transverse sign on the rectangle of marked endpoints at each matching. Whenever both matched cells are selected, the two transverse pairs of the crosses use vertices in the specified sets. For the sign on these pairs use membership in the selected shadow, with value negative even if the ambient completion lies outside the third set. No completion assumption is needed at this step.

Apply the three four-test comparisons of ternary gap to these errors. The resulting nine indicators $F_i$ on the bounded part have all 27 errors tending to zero in expectation over the random maps. They have expected average density tending to $a_*^2/2$ in **full bounded-table units** by the uniform individual images. We can replace each by its restriction to $U^0,V^0,W^0$, at cost $o(1)$ in the same expectation by §6. The errors change by $o(1)$ since each slot has a uniform bounded-table marginal. Denote the new average density by $p$ and the three reference densities by $u,v,w$. In particular
$$
                    \mathbb E p\to a_*^2/2,\qquad
                    \mathbb E uv\to a_*^2 .
$$
The second equality uses independence of the row and column of a single uniform image.

Take a distributional limit of the four numbers $(u,v,w,p)$. At every support point one can select deterministic realizations approaching it with defect and all errors tending to zero, by restricting to decreasing fixed neighbourhoods and using the expectation bounds before proceeding to the next neighbourhood. At such a point $uv=uw=vw$ by the defect. If $uv=0$ then $p=0$. Otherwise $u=v=w=t>0$. On that selected sequence trim the three restrictions to equal size at cost $o(1)$. By [approximate subtables §1](approximate-subtables.md) at floor $t/2$ there is an exact subsquare of relative order $t+o(1)$ differing by $o(1)$ in vertex densities of symmetric differences. Restrict the nine marks to this subsquare at vanishing cost. Both matched hits there force the entire rectangle into the subsquare. The relative errors are therefore $o(1)$ as the sampling factor tends to $t^3>0$. Apply [histogram compression §6](histogram-compression.md) in this subsquare to obtain
$$
                                p<t^2/2 .
$$
This argument allows the bounded-part order itself to stay bounded. The nine-function assertion includes repeated slots.

Thus $p\le uv/2$ everywhere in the limiting support, strictly on $uv>0$. This last set has positive probability since $\mathbb E uv=a_*^2$. The conclusion contradicts $\mathbb E p=a_*^2/2$. This proves §1. No uniformity of the relative nine-function margin as $t\downarrow0$ has been used.

## 8. Scope

This handles arbitrarily many binary factors and arbitrary bounded Latin factors in a nearly closed vertex box of fixed positive relative size. It uses no claim that such a box can be repaired in the mixed table. The repair in §7 concerns only the bounded projection. The strict relative margin and the constant defect tolerance are existential, with the bounded-product and abelian comparison dependencies above. The proof gives no result at shrinking $\alpha$ in this form, no all-density assertion and no proof for general Latin tables.

## 9. Checks

[DATA] [Checker](code/check_codex_binary_boxes.py), seed 48571. On local projective factors of orders 3, 7, 15 and 31 it tested both inequalities behind (2) and the two choices of row in §3 on 402,432 triples, with 358,992 generic binary changes of variables. On a $3\times7\times2$ product it tested all 1,344 support triples of 21 examples, 42 resampling identities, 21 noise identities and 63 weighted defect bounds. All arithmetic was integral. These checks do not certify the limiting argument or the comparison inputs.

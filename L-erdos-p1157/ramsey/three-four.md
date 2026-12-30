# Three simultaneous four-position counts via integer tags

[JOINT PROOF mod LIT, provisional hand proof. Priority for independent review.] This uses [tagged pivots](tagged-pivots.md), [word stencil](word-stencil.md), [offset amplification](offset-amplification.md), and the earlier chart and box inputs below. In particular [power box](power-box.md) relies on the prime-field preprint [Ziegler v2, Theorem 1.1](https://arxiv.org/pdf/2612.23315v2#page=2). The ordinary inverse needed here is only the **possibly higher degree** statement [Candela, González-Sánchez and Szegedy, Theorem 1.1](https://arxiv.org/pdf/2311.13899#page=2). No assertion of formal verification or priority.

## 1. Candidate conclusion

For groups of class at most two with derived exponent dividing fixed odd $m$ divisible by three, and no exponent bound on the ambient group, the proposed result in the convention of [ring charts §1](ring-charts.md) is
$$
      \boxed{\quad\Delta_3(m)=\Gamma_3(m)=
                  \lim_{k\to\infty}\sup_s G_{k,m^s}.\quad}          \tag{1}
$$
This compares vanishing counts at each of the **three** specified pivots for the same mark. The numerical value remains unknown. Equality away from three is covered by ring charts. The lower bound is tagged pivots §2, since a four-position hit implies a crossed hit. We prove the upper bound also with the finite rules of [horizontal incidences (1)](../horizontal-incidences.md), relative to bounded tests on the cover made from the three ordinary unary axes and bounded-degree central polynomial readings. In particular the unweighted statement takes one type per pivot and a constant relative test. This is a result for the indicated group tables, without a reduction from arbitrary partial Latin squares or Steiner systems.

Use the cover of [paired four §1](paired-four.md), projected group $V$ supported on the primes dividing $m$, central group $Z$ killed by $m$, alternating pairing $B$. The complementary abelian factor is removed by the same abelian step comparison and slice selection for the finite sum of nonnegative counts, as in [horizontal product §7](../horizontal-product.md). On a cell write
$$
             A=(i,U),\qquad B_{\rm axis}^{-1}=(j,V_c),
             \qquad C=(j-i,V_c-U+B(i,j)).
$$
The three actual axes refer to $A,B_{\rm axis},C$, with $ABC=1$. The formal projected inputs in this orientation are $i,j$. A central test on one projected cell may use a bounded finite colouring on each of $U,-V_c,V_c-U+B(i,j)$ and boundedly many circle polynomials of bounded difference degree on $(U,V_c)$. The choices can be private to the cell. We prove that a positive fixed excess against such $[0,1]$ tests on a positive fraction of projected cells is impossible above (1).

## 2. A single genuine law

Fix a graph $J$ from word stencil §1 with $n$ vertices, $e$ edges and independence fraction $\sigma$. Its vertices carry integer pairs $i_l,j_l$ in dimension $k$, and bivectors $U_l,V_l$ over $\mathbb Z/m$ lifting the triple of tagged pivots. Denote the word coefficients by $I_l,J'_l$. We use $n+2e$ slots, the vertices and the two matched cells of each edge in word stencil §5, converting every position to its integer input pair in the $C$ orientation. All positions are fixed.

On any current projected grid use origins $a,b$ and a direction map $\phi:\mathbb Z^k\to V$ as specified in §3. They give a map $D$ from the full exterior module by $D(s\wedge t)=B(\phi s,\phi t)$ for any representatives, well defined since $mZ=0$. On the central group $W$ of the restricted chart take independent uniform $u,v$ and independent uniform columns of $\Psi:\mathbb Z^N\to W$. Put
$$
 X_l=(\phi i_l,DU_l+\Psi I_l),\qquad
 Y_l=(\phi j_l,DV_l+\Psi J'_l).
$$
Use as actual inputs $(a,u)X_l,(b,v)Y_l$ at the vertex. All $D$ images and bilinear corrections involving directions and origins are in the chart subgroup $K\le W$. The distinguished origin correction $B(a,b)$ on the third axis may lie outside $W$.

At any edge of colour $d$, first ignore $\Psi,u,v,a,b$. In the chart of pivot $d$ the two crossed input pairs have the same projected sum, and their aligned centres change by the wedge of their common rows mapped by $D$. This is precisely the horizontal law by [paired centres §2](paired-centres.md), including the translations there. Its converse at fixed sum holds as well. In raw coordinates $x=(i,U),y=(j,V_c)$ and $x',y'$ with projections $i+h,j-h$, equality of the two opposite symbols means
$$
              U'+V_c'-U-V_c=B(i-j,h).
$$
It is equivalent to the horizontal change for $2(U+V_c)$ and row $i-j$ changing by $2h$. The normalization at either other pivot is an invertible horizontal automorphism followed or preceded by a translation at the fixed projected sum.

The $\Psi$ additions keep the raw central sum at the tested pivot unchanged between ends. Indeed the three raw linear combinations of $I,J'$ are $I+J',I-2J',J'-2I$, respectively $3a_{\rm word}-1,3b_{\rm word}-1,3c_{\rm word}-1$. The appropriate letter positions coincide. Finally the simultaneous transformation on triples is
$$
             (A,B_{\rm axis},C)\mapsto
         (g A, B_{\rm axis}h_0^{-1}, h_0 Cg^{-1}),
                        \quad g=(a,u),\ h_0=(b,v).
$$
It preserves the product relation and all axis coincidences. This proves that the two matched positions at every edge are genuine, in the **same** law for all edges. The three independent central variables of the true conditional square have exactly the required distribution. The difference in the first nonpivot axis of the two crosses, after conditioning on projected positions, is uniform on the required translate of $W$ because the coefficient difference on that axis has a digit $\pm1$ at a word disagreement. Independently the two inputs at one cross are uniform by $u,v$ and the unimodular change to that pivot. These determine the remaining coordinates. No independence of different edge samples is claimed.

In the ideal additive law keep the same linear forms, remove all corrections in $K$, and use $B(a,b)$ on the third axis. Thus the ideal input pairs are $(u+\Psi I,v+\Psi J')$ at the displayed slots, where for matched positions one takes the corresponding completed coefficients. At every slot the two true inputs differ from the ideal ones in $K^2$, and the ordinary arguments differ by elements of $K$. Within either law equal ordinary linear forms have literally equal arguments and projected axes. Indeed the only equalities are inherited axes and matched pairs by word stencil §1. Distinct axes have independent coefficient rows on $u,v$. On one axis distinct forms have a difference in the $\Psi$ coefficients nonzero modulo every residue prime. We will use two consequences.

* Any two distinct ordinary forms have a simultaneous right inverse over $\mathbb Z/m$. Thus there is a change fixing either and moving the other by a free increment.
* For any vertex and any ordinary form except its three axes, there is a change of all variables moving the vertex inputs by a free pair in $W^2$ while fixing that form. Indeed subtract the corresponding signed combination of the two vertex inputs. The result on $\Psi$ is primitive, so choose the $\Psi$ change to cancel the desired increment of that combination and adjust $u,v$.

Here and below a right inverse exists by the indicated minors at each prime power and the Chinese remainder theorem.

## 3. Charts, interpolation and the ideal lower bound

We give details of the modifications to [integer charts §§3–7](integer-charts.md). Use one formal integer box for the projected $C$ inputs, with origins and a common direction map. Require a vanishing maximum true count conditioned on every primitive projected square of each colour all of whose slots lie in the box. In $C$ coordinates include all four slots of the square in the appropriate orientation. At fixed dimension their number is bounded. Sampling independent uniform origins and columns in $V$ gives two independent uniform starts and a uniform projected step in the tested pivot, since the base change has determinant one up to sign and the step coefficients are primitive. Hence as there one gets such a maximum with a positive active fraction as the dimension grows slowly. Primitivity always means nonzero reduction at every prime of $m$.

Retain the bilinear containment of integer charts (3). On a current chart all third-axis coordinates lie in a common coset $B_0+W$, with $B_0$ the pairing of the chart origins. The first and second axes lie in $W$. Upon restricting to a subgrid and $W'\supseteq K$ use the new origin pairing for the coset. True square counts restrict consistently: use the two $C$-orientation inputs of the first cross and the **difference** of the first nonpivot axis of the other cross from that of the first as three central coordinates. The difference is in $W$ even on the third axis. All other differences required at the edge follow by the true group law, with pairing differences in $K$. Thus the new count is precisely the old integrand on $(W')^3$. This allows [offset amplification §3](offset-amplification.md) throughout for nonnegative true counts and all bounded cell observables. It also protects powers of box and uniformity norms by their cube integrands at cells.

For the projected patterns take a finite alphabet of **pairs** of vectors in $[-P,P]^k$ containing all integer slots of §2. Use all letters of this box and strings of length $h$ large enough for density Hales–Jewett at density $d/4$, where $d$ is the fixed cell bound below. A line gives an affine copy of the slot pairs, with the same repetition map on both input axes. Compose with a common random integer matrix and two random origin vectors, independently uniform per output coordinate on a fixed symmetric interval of positive width, as in integer charts §5. This defines $a,b,\phi$ in §2 by composition with the current chart. Take chart width large enough for all positions. The random matrix is injective modulo all residue primes with probability $1-o(1)$ as the output dimension tends to infinity, by independent rows and the finite union bound. Hence all edge steps are primitive except at a negligible fraction of parameters. Use the full product law including failures until evaluating true edges.

Suppose each slot has an indicator $H$ built of the allowed central tests, of mean at least $d$ in the actual chart and at least $d/2$ on the ideal central pair with only the origin correction on the third axis. For the ideal cell comparison across the whole alphabet use a **common** third-axis offset, the pairing of the random origins before the line. It differs from $B(a,b)$ by an element of $K$. One can equivalently use the pairing of the grid origins for the ideal law everywhere, since we only need agreement up to $K$ when comparing to the true law. We fix this latter convention. For fixed random integer parameters a positive fraction at least $d/4$ of common central pairs have accepted letter strings of density at least $d/4$. Thus some line has a common intersection of all its slot events on one pair of density at least $d/(4\#\mathrm{lines})$. Apply [central sampling (3)](../central-sampling.md) on $W^2$, with shifts the homomorphisms of $\Psi$ in §2, to this intersection. Averaging over lines, the ideal all-$H$ probability is at least
$$
                     \beta=\beta(J,d,m)>0 .                          \tag{2}
$$
It precedes all complexity bounds and all chart widths. The counting input is the abelian homomorphism consequence of [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6).

For a single designated ordinary occurrence and its partners on the identical linear form one can freeze all partners as in integer charts §6. Use coordinates consisting of that signed axis and any one other signed axis, a unimodular change from the original pair. In these coordinates the first projected position is common and the second positions are affinely independent modulo every prime by word stencil §5. The line repetition preserves this property. There is an integer affine functional on the second positions with values $c$ on the designated one and zero on the others, with $c$ prime to $m$, by solving modulo $m$ then clearing denominators via integer minors. More explicitly for each prime use an invertible minor there, its adjugate giving exact values equal to its signed determinant and zeros elsewhere. Sum these solutions with integer coefficients chosen by the Chinese remainder theorem so the resulting common nonzero value is a unit modulo every prime. Use its linear part times the desired second change to vary one row of the random matrix, its constant part for the second origin, and compensate at the common first position to give the prescribed first change multiplied by $c$. Translate the two changes back to the original input coordinates. Thus under the designated changes $(cI,cJ)$ partners depend only on the designated signed axis coordinate. At a fixed line the blocked density Hales–Jewett step of integer charts §6 on the successful parameter set now gives a new chart of such designated cells where each partner product is fixed per new formal axis. The other coordinates of the random matrix are fixed off the variable blocks. The actual or ideal translation of the shared central argument disappears by translation invariance of the unary norm. This freezing concerns a **single** designated unary replacement. No simultaneous interpolation is required at a marked vertex.

## 4. Comparing the all-$H$ event at bounded but arbitrary degree

Suppose on a positive fraction of cells $H$ has central mean at least $d>0$, with bounded complexity as in §1. We claim one can reach a restricted chart with every cell active and
$$
                     \Pr(D_H)\ge\beta/4,\qquad
              D_H=\{\text{every actual slot passes }H\},            \tag{3}
$$
where probabilities include the projected parameters and line. Retain all the protections of §3. Here is a proof specifying how higher degrees are permitted.

For a product of unaries on distinct ordinary forms times joint polynomial phases of degree at most $b$, select one form, grouping all its occurrences together. For each other form choose a direction killing it and moving the selected form by a free increment by §2. Repeat or add directions moving the selected form freely until their number $s$ exceeds $b$ and is at least two. The absolute average is bounded by the $U^s$ norm of the selected unary product. In fact for each direction average over a translate along it, discard the fixed factors by Cauchy–Schwarz and take the difference with a fresh uniform increment. Previous increments are independent and are held fixed in this step. At the end the joint phases have disappeared and the selected start and increments are independent uniforms. The same proof for a whole distinguished vertex gives the $U^s(W^2)$ bound for a function of its two inputs multiplied by **all unaries on its three axes**. The second assertion of §2 gives the needed directions for the remaining forms. Exact polynomial-value indicators have Fourier expansion of absolute coefficient sum one by offset amplification §2.

Theorem 1.1 cited above gives correlation with a bounded-degree circle phase from a fixed positive $U^s$ norm on any current $W$ or $W^2$. The degree bound $C(s-1,m)$ need not be $s-1$. Adjoining such a reading to a partition whenever the residual has excess norm gives by squared projection energy a bounded list of readings approximating a bounded indicator in that norm. The approximant is the conditional mean, hence bounded by one. The zero group is immediate. The following order is important when using this for several distinct forms.

1. For a fixed expanded product with one indicator per distinct form and polynomial constraints, order the forms. Approximate the first indicator in $U^{s_1}$ with $s_1$ chosen for the original degree and number of forms. Expand its approximant in exact polynomial atoms for estimating the **next** error. Increase $s_2$ to exceed the degrees now present. Choose its tolerance after bounding the first expansion length. Continue in this order. The sum of errors can be made arbitrarily small. All the polynomials and the powers of the residual norms required at each of this finite number of stages are fixed before restriction. One can prepare the same approximants for every possible unary atom at each stage per formal axis. The number of stages is bounded by the number of forms. This does not require the number of all projected patterns to be bounded.
2. On restriction use offset amplification to protect those powers and to make every listed reading invariant under $K$ on the new domain. Read third-axis tests on their old coset via the offset of the **current cell**, so the restrictions and powers apply to the new common coset. The same common partition or approximant on one axis is evaluated on actual arguments for that axis. Invariance makes the fully smoothed actual and ideal products identical. Applying step 1 just to the three unary factors per summand of $H$ before the restriction gives the ideal cell mean at least $d/2$ from the protected actual mean.

For completeness run the unary energy iteration of [integer charts §7](integer-charts.md). Write $H$ at each cell as at most $b_0$ terms, padded, each a product of three unary indicators and a polynomial atom. For each original unary occurrence approximate it by its conditional mean on a common partition per formal axis joined with a private list of polynomial readings. Protect all atom masses and unary integrals. Recomputing means after restriction costs $o(1)$ in $L^2$ and squared energy, by continuity of $x^2/y$ at $y=0$ on $|x|\le y$. The sum of squared energies per cell is at most $3b_0$.

At one pass expand the original $H$ terms and telescope the unary replacements, separately for both laws. To compare the fully replaced products expand their joined atoms. Repeated common atoms collapse to a single common indicator or zero by §2, leaving all private polynomial constraints in place. Apply steps 1–2 on the remaining distinct forms, making the comparison cost below $\beta/8$ after summing the bounded expansion. This accuracy can depend on all current partitions. In contrast, if (3) fails, (2) gives an individual unary replacement with discrepancy of size at least a constant $\tau>0$ depending only on the **original** $H$ complexity, $J$ and $\beta$, on a positive fraction of parameters at a fixed line, law and term. This is obtained before expanding any conditional means. By the first norm estimate the residual times the product of its partners on the identical argument has $U^s$ norm at least $\tau$, with $s$ depending only on the number of forms and the original $H$ degree. An already replaced partner is still just a bounded unary.

Freeze those partners by §3. The inverse theorem supplies a phase correlating by a fixed amount at every retained cell. Add its reading to the private list and a sufficiently fine mesh of the partner product to the common partition of that axis. The recomputation loss is $o(1)$. The squared energy increases by a fixed positive amount on every retained cell by orthogonal projection. Propagate a common lower bound, choosing the widths backwards as in integer charts. There are boundedly many failures independent of the later private degrees. This proves (3). The possibly increasing degrees in steps 1–2 are only used to compare **fully** replaced products. They do not enter the gain at a failed pass.

## 5. Retaining the vertex density by a second energy argument

We give the stopping argument separately. It avoids transferring a supremum over arbitrary unary weights through a restriction. Fix a positive excess $\eta$ against an indicator $T_0$ as in §1 on active cells, so
$$
                   \mathbb E(f-\sigma)T_0\ge\eta .                  \tag{4}
$$
Superlevel sets give this case from bounded nonnegative tests after decreasing $\eta$. At each pivot let $q$ bound the number of types, and choose
$$
  \rho=\eta/(100q),\qquad d=\eta/(10\cdot 2^{3q}),\qquad
  \delta=\eta\beta/100,\qquad
     2e q^2\rho^{-2}\xi<n\eta\beta/100                              \tag{5}
$$
with $\xi>0$, where $\beta$ is (2) for this $d$. These choices precede any regularization. On each active cell, for each pivot use [power box (1)](power-box.md) and energy increment for the **matched** box only. Take a partition into ordinary tests with conditional means $M_{d',t}$ of each type $f_{d',t}$ satisfying
$$
              \|f_{d',t}-M_{d',t}\|_{\Box,+}\le\xi .
$$
Here $d'$ is a pivot. Use the actual axis coordinates of that pivot, a signed permutation of the three axes of §1, with polynomial readings pulled back by the affine change of central inputs. Use fixed sufficiently fine unary meshes in the correlation step. This is the matched-slot estimate of [central private §6](../central-private.md). Put
$$
 L_{d'}=\{t:M_{d',t}\ge\rho\},\qquad
 F=\left(f-\sum_{d'}\sum_{t\notin L_{d'}} f_{d',t}\right)_+ .
$$
Then $F\le\sum_{t\in L_{d'}} f_{d',t}$ for each pivot pointwise and $\mathbb E(f-F)\le3q\rho$ by conditional expectation. Retain these original functions, lists, (4) and loss bound to $o(1)$ and the box powers at every restriction. The lists are never recomputed. The matched estimate remains valid on every true conditional square from §2. Translating an input or its axis coset does not change the norm.

Start a coarse partition $\mathcal P$ of the central **pair** at each cell generated by $T_0$ and all matched partitions. Its refinements may use any private finite unary colours of each ordinary axis and bounded-degree polynomial readings of the pair. Put $G_0=\mathbb E(F\mid\mathcal P)$. At any new coarse stage, on each active cell,
$$
          \mathbb E (G_0-\sigma)T_0\ge\eta-3q\rho-o(1).
$$
Hence $G_0>\sigma+\eta/2$ on a set of measure at least $\eta/3$. Every list is nonempty there up to null sets. Pigeonhole a single triple $\mathcal L$ of nonempty lists, keeping a positive fraction of cells where
$$
                  H=1_{\{(L_C,L_A,L_B)=\mathcal L,\,
                              G_0>\sigma+\eta/2\}}
                         \quad\text{has mean at least }2d.          \tag{6}
$$
Keep $G_0,H$ fixed until the next coarse stage, protecting their means. Write $\mathcal Q$ for a fine partition initially equal to $\mathcal P$. Recompute $G_1=\mathbb E(F\mid\mathcal Q)$ on the current group. At all restrictions protect masses and $F$ integrals on every coarse and fine atom. This preserves partition energies and the recomputation estimates as in §4. In particular $G_0$ differs by $o(1)$ in $L^2$ from the recomputed coarse projection.

If the fine energy exceeds the current coarse energy by at least $\delta^2$ on a positive fraction of active cells, keep those cells, promote $\mathcal Q$ to $\mathcal P$ and restart the coarse stage. Otherwise discard those cells, so $\|G_1-G_0\|_2\le\delta+o(1)$. This dichotomy can always be taken along a subsequence. Use (3) at the current fixed $H$, preserving the energies. On the resulting chart write $p_H=\Pr(D_H)\ge\beta/4$. The $L^2$ bound still holds for the recomputed fine projection. If at every vertex $l$ we have
$$
                   \mathbb E\,1_{D_H}(F_l-G_{1,l})\ge-\delta ,      \tag{7}
$$
then by the uniform vertex marginals and (6),
$$
            \mathbb E\,1_{D_H}F_l
                \ge(\sigma+\eta/2)p_H-2\delta-o(1) .                \tag{8}
$$

If (7) fails, fix a vertex and expand **only the original $H$ factors of this coarse stage**. On a positive fraction of parameters at a fixed line one term has absolute central average at least $\tau_1>0$ depending on $\delta,J$ and this coarse complexity. At the distinguished vertex hold the entire residual $F-G_1$ intact. The second norm estimate of §4 gives
$$
          \left\|(F-G_1)(x,y)
                a(x)b(-y)c(y-x+B(i,j))\right\|_{U^s(W^2)}
                               \ge\tau_1 ,                          \tag{9}
$$
where $a,b,c$ collect all the ordinary factors on those three actual axes. Polynomial factors have been differenced away. Neither $s$ nor $\tau_1$ involves the fine complexity. All three multipliers are products of indicators. Even though they may depend on the projected parameters, this step requires only private readings. Use the blocked density Hales–Jewett step of §3 on the successful parameter set with the matrix change zero on variable blocks and arbitrary changes of the two origins. It gives a chart of designated cells all satisfying (9), with no need for the parameters to induce a positive density in the original projected box.

Apply the ordinary inverse theorem to (9), adding the detecting polynomial of the pair and the three private indicators to $\mathcal Q$ at each designated cell. This increases the fine energy by a fixed positive amount depending only on the coarse stage, since the product with the detecting phase is measurable and bounded by one. Return to the promotion test. There can be only boundedly many such increases within this stage by tracking a common lower bound for the fine energy. There can be only boundedly many promotions, because each raises the common lower bound for the coarse energy by at least $\delta^2-o(1)$, and $\delta$ in (5) preceded the coarse choices. Within a coarse stage each use of (3) takes boundedly many unary passes with fixed original $H$. Thus the whole procedure has a finite bound obtained recursively from the initial constants alone, with bounded complexities at every step. Choose projected widths backwards through this bound and dimensions growing sufficiently slowly through each finite chain of restrictions. Equivalently do the energy argument along a putative counterexample sequence, passing to subsequences at each of these boundedly many steps. All recomputation errors sum to $o(1)$. Consequently (8) holds simultaneously at the vertices of some resulting chart.

## 6. The genuine edge charge

At a $d'$-edge use $F_l\le\sum_{t\in\mathcal L_{d'}} f_{d',t}$ and the analogous inequality at its other end on $D_H$. For each of these ordered pairs $t,t'$ the rule supplies matched types $a,b\in\mathcal L_{d'}$. On $D_H$ both matched means there are at least $\rho$. Drop the event after inserting these factors at cost $\rho^{-2}$. The edge law in §2 and the matched box estimate on the two slots, with all other factors bounded by one, give
$$
                 \mathbb E\,1_{D_H} F_l F_{l'}
                        \le q^2\rho^{-2}(2\xi+o(1))+o(1).
$$
Here the true count at any permitted tuple vanishes on the primitive squares and the other projected parameters have probability $o(1)$. There is no replacement at a crossed slot. For weights in $[0,1]$ the inequality $\sum_l F_l-\sum_{ll'\in E}F_lF_{l'}\le n\sigma$ follows by independent Bernoulli rounding and removing one endpoint per surviving edge. Multiply by $1_{D_H}$ and take expectations. By (8) this implies
$$
               n\eta\beta/8\le 2n\delta+2e q^2\rho^{-2}\xi+o(1),
$$
contradicting (5). This proves the upper bound at $\sigma$. Send the graph tolerance to zero, proving the proposed (1) with the stated dependencies.

Checks of particular importance are the integer box supersaturation and word collision bounds, the independent input pair directions in §2, the flag comparison with increasing degrees in §4, and the private refinement (9) with the order of the two energy budgets. The relative conclusion also allows the existing aligned chart consequences under their original incidence and area assumptions. The argument does not assert a strict separation of the two- and three-pivot constants, or positivity of either constant.

## 7. Arithmetic checks

[Finite checker](check_three_four.py), seed 11571177. For 90 words of length six it checked 1,350 oriented same-tag pairs for recovery of the other endpoint from a given vertex and the new axis. For length-eighteen stars with three colours at seven moduli from 3 to 81 it checked 3,360 genuine square equations after both translations and 53,760 free-pair changes fixing other forms. A deliberately unrelated alternative word failed the square law 2,462 times. This checks local equations and separation. It does not check the global sparsification, energy or inverse arguments.

# Two prescribed pivots at every fixed odd derived exponent

[JOINT PROOF mod LIT, provisional hand proof. Priority for independent review.] This uses [vertical cubics](vertical-cubics.md) based on [one subgroup](../one-subgroup.md), the [cubic sampler](../cubic-restriction.md), the ordinary relative chart argument in [ring charts](ring-charts.md) and the overlap construction of [mixed four](mixed-four.md). The analytic dependencies include [power box](power-box.md) and its three-direction preprint input [Ziegler v2, Theorem 1.1](https://arxiv.org/pdf/2612.23315v2#page=2). No formal verification or priority claim.

## 1. Proposed equality

For fixed odd $m>1$ and class-at-most-two groups with $\exp G'\mid m$, in the notation of [paired centres](paired-centres.md) and [ring charts §1](ring-charts.md),
$$
              \boxed{\quad \Delta_2(m)=\Gamma_2(m)=L_m.\quad}        \tag{1}
$$
This is for one mark tested at two specified pivots. The upper bound applies also to the finite incidence rules of [horizontal incidences (1)](../horizontal-incidences.md), relatively to the ordinary central tests in mixed four §1. The lower bound is the unrefined example of paired centres §2. The constant in (1) is still defined by decreasing finite graph maxima. We obtain no formula here for three prescribed four-position tests.

In particular for $m=3^lD$, $l\ge1$, $D>1$ prime to six, [weighted pivots §§1–4](weighted-pivots.md) gives
$$
                 \Delta_2(m)=R_2(\mathcal A_{3^l};\Lambda_D),
$$
where $\mathcal A_{3^l}$ denotes the corresponding ternary group family. This equals $L_{3^l}$ if $\Lambda_D\le\chi_{3,l}$ and $\Lambda_D^2$ if $\Lambda_D^2\ge\chi_{3,l}$. For general three-pivot tests $\Delta_3(m)\le L_m$ by dropping one pivot, in addition to the earlier bounds.

We work in the redundant cover with projected group $V$ supported on the primes dividing $m$, central group $Z$ killed by $m$, and alternating cocycle $B$. As in ring charts §3, any other abelian component can first be treated by the step comparison of [horizontal product §7](../horizontal-product.md) and selection of the same slice. For the relative conclusion one selects for excess of the ordinary test on such a slice. All counts used in this reduction are nonnegative. The ordinary forms on $Z^2$ in a chart $(i,u),(k,v)$ are $u,v,u-v-B(i,k)$. The extra form is $u+v$. The two tested extra forms in any one of their charts have determinant $\pm3$ and each has a unit coefficient. Ordinary axes differ between pivots by permutations, signs and translations.

## 2. Two graph laws on one integer chart

Use [paired centres §4](paired-centres.md) to choose a fixed graph $J$ with $n$ vertices and $e$ edges, independence ratio $\sigma\le L_m+\epsilon_0$ and labels
$$
       r_i\in(\mathbb Z/m)^k,\qquad
       b_{i,1},b_{i,2}\in\bigwedge^2(\mathbb Z/m)^k,\qquad
                   b_{i,1}-b_{i,2}\in3\bigwedge^2(\mathbb Z/m)^k.
$$
Each edge is assigned an index $h$ with $b_{j,h}-b_{i,h}=r_i\wedge r_j$. At each vertex its incident differences are independent modulo each prime. Use just **one** projected integer box at modulus $m$ as in [integer charts §§3,5–7](integer-charts.md) with the modifications in ring charts §3. For each line and set of integer parameters there are projected origins $a,b$ and directions $d_i$ from a common map on integer representatives of the $r_i$. Denote by $e_{i,h}$ the image of $b_{i,h}$ under the induced alternating map with values in the prescribed correction subgroup $K$ on the restricted chart. In particular
$$
                e_{i,1}-e_{i,2}\in3K .                              \tag{2}
$$
This uses the map on the whole exterior module. Membership in $K\cap3Z$ alone would be insufficient.

On the current restricted subgroup $W$ choose independent uniform $w,z_1,\ldots,z_n$ for each law. Within law $h$ use
$$
 X_i=(a+d_i,w+z_i+B(a,d_i)),\qquad
 Y_{i,h}=(b-d_i,w-z_i+2e_{i,h}-B(b,d_i)).                           \tag{3}
$$
Use the diagonal cells and both orientations of each edge. At an edge $ij$ with index $h$, $e_{j,h}-e_{i,h}=B(d_i,d_j)$ ensures that the opposite symbols at $(X_i,Y_{j,h}),(X_j,Y_{i,h})$ agree in this law. Indeed the central symbol difference is $2(e_{i,h}-e_{j,h}+B(d_i,d_j))$. The central inputs have the true square law by the invertible change between $w,z_i,z_j$ and three free row and column coordinates, since two is a unit. The designated edge thus has the genuine **matched** positions off diagonal and the two genuine crosses on diagonal. In the other law take the symbol at one fixed orientation for both orientations of that edge in the unary tests, as in [horizontal coupling §2](../horizontal-coupling.md). Keep polynomial readings of the actual input pair. This substitution never enters a true count at that edge.

Both laws have ordinary linear forms $w+z_i,w-z_i,2z_i,z_i+z_j$ with the offset conventions of horizontal coupling. Repetitions within a law have identical arguments. The extra argument at a diagonal is
$$
            2w+c_{i,h},\qquad
             c_{i,h}=B(a,d_i)-B(b,d_i)+2e_{i,h}.                   \tag{4}
$$
The differences $c_{i,1}-c_{i,2}$ belong to $3K$.

## 3. Record comparison with vertical readings

Here is the specific replacement for horizontal coupling §§3–5. Assume a positive fraction of active projected cells. At each such cell specify an ordinary event $H$ of central mean at least $d>0$, and bounded lists of ordinary readings, including those for $H$. Allow also a bounded list of readings $Q$ as in [vertical cubics §1](vertical-cubics.md) on the extra sum, **only on diagonal slots**. Use the same truth tables in the two laws. Let $\Sigma_h$ be the record of these readings on the slots, with the substitution of §2 on invalid edges. Write $D_H$ for the event that all $H$ flags pass. The environment comprises the line and projected parameters. All the central variables in (3) are inside the two respective laws $\mu_h$.

Given $\delta>0$, on a final restricted chart we may arrange
$$
 \mathbb E_{\rm env}\|\mathcal L_{\mu_1}(\Sigma_1)-
                 \mathcal L_{\mu_2}(\Sigma_2)\|_{\rm TV}\le\delta+o(1),
      \qquad \mathbb E_{\rm env}\Pr_{\mu_1}(D_H)\ge\beta ,           \tag{5}
$$
where $\beta>0$ depends only on the fixed graph with labels, $m$ and $d$. It precedes $\delta$, the active fraction and every complexity bound. Preserve through the restriction the maximum vanishing true conditional counts over primitive projected squares and the means of any bounded list of bounded central observables of fixed arities at every final cell. In particular the $16$th powers of the mixed norms are protected by writing the last increment as $3k$ for uniform $k$ in the current group.

Here are the changes to the iteration of integer charts §§4–7.

1. For the restrictions in every pass use [cubic restriction §2](../cubic-restriction.md) and its underlying [ring sampling §3](../ring-sampling.md) on the primary components, averaging each protected joint observable over the current other components. For each original reading $Q$ include the ordinary cubic records of $R(z,k)=Q(z+3k)-Q(z)$ on the pair of central inputs as in vertical cubics §4. Invariance of these records under $K^2$ implies $Q(z+3k)=Q(z)$ for $k\in K$ on the final group of that pass. Thus the two values in (4) give exactly the same reading at every $w$ by (2). The sampler handles the other polynomial lists, which are quadratic. No inverse theorem is needed for polynomials of degree greater than three here. No signed cube transfer at a square is needed either.
2. Run two comparisons with a single set of whole-axis unary energies. For the $H$ event compare the first law to the fully additive model of integer charts §5, dropping all corrections with the common origin symbol offset. The substitute orientation gives the same linear form at the repeated symbol, and the substitution lies within $K$ of this ideal offset. Thus the usual ideal lower bound applies by the common intersection and additive shifts there. There are **no** extra readings in this comparison. For (5) compare the two corrected laws directly, separately on each value of the finite record. In each expanded term all the extra tests form one bounded function of $w$ which is identical in both laws. It may depend on the projected parameters and the line. Never replace its argument by an uncorrected one.
3. For an ordinary unary replacement the three differences of [horizontal squares §4](../horizontal-squares.md) still suffice. At $w\pm z_i$ use the unit $w$, the unit $z_i$ and $w=1,z_i=\pm1$ with matching sign. At $2z_i$ use the unit $z_i$ and the two directions with $z_i=1,z_j=-1$ for every $j\ne i$ and $w=\pm1$. At $z_i+z_j$ use the separate unit directions of $z_i,z_j$ and repeat one. All changes of the distinguished form are units, every other different ordinary form is killed at least once, and **at least one direction fixes $w$** in each case. Thus the whole extra multiplier disappears. The three differences remove the quadratic phases. The same estimates hold on the current group after restriction.
4. For fully replaced products, collapse every repeated common atom to a single indicator or zero within its law, then approximate common atoms by ordinary quadratic factors with protected $U^3$ error. The preceding directions apply against the multiplier. Private and common quadratic readings agree between the two laws by $K$-invariance. The remaining multiplier agrees by step 1. This gives arbitrarily small comparison error on fully replaced products. If either comparison fails, telescope one original unary replacement before expanding its conditional mean, exactly as in integer charts §7. The term has a discrepancy bounded below on a positive fraction of parameters for one fixed line and set of occurrences. Step 3 detects a $U^3$ residual times the partners on that same ordinary argument. There is no partner depending on the extra tests in this product since those tests were killed. The common translation of a repeated argument is irrelevant by translation invariance of $U^3$. Integer charts §6 freezes the partners, using a unit minor separately at every residue prime as in ring charts §3. Ordinary quadratic inversion and refinement therefore give the same fixed energy gain as there. This uses only the number of **original** terms and record values for the discrepancy, independently of any later partitions.
5. The energies are bounded by the fixed unary list sizes. Preserve old atom masses and unary integrals, giving $o(1)$ change on recomputing projection as in integer charts §7. Temporary quadratic approximants to the original unaries protect the single-cell ideal $H$ means as there. The lower bound follows with a fixed fraction of the ideal graph constant, decreasing it once to absorb endpoint errors. Set the widths backwards through the bounded number of passes. At fixed widths and output dimensions the restrictions allow the declared mean tolerances, so dimensions grow sufficiently slowly and the primitive maximum remains vanishing. Failed primitivity in the projected stencil has probability $o(1)$ by the residue-field rank tests. All alphabets in (5) are fixed before the passes. There is no disintegration over a growing quotient and no conditional law claim given the $z_i$.

This proves (5) under the cited chart and sampler inputs. In particular record equality refers to coupled outcomes, not equality of two arbitrary full central samples.

## 4. Single-cell supports and two smoothings

We spell out the remaining estimates to track where the mixed inverse is used. Suppose a bounded ordinary indicator test $T_0$ gives excess $\mathbb E(f-\sigma)T_0\ge\eta>0$ on a positive fraction of projected cells. All single-cell expectations here are on uniform central inputs. Failure of the relative upper bound gives this case by superlevel sets and selection. Let $q$ bound the number of types at either pivot. Put
$$
     \rho=\eta/(100q),\qquad d=\eta/(10\cdot2^q),\qquad
     \delta=\rho\beta/100,\qquad
               4 e q^2\rho^{-4}\xi<n\rho\beta/4 ,
$$
using $\beta$ of (5) at $d$ and $0<\eta<1$. Choose $\xi>0$ before all complexities.

Use the plus and minus partitions of [mixed four §2](mixed-four.md) separately at each pivot, with conditional means $M_t,N_t$ of all its type marks and corresponding residual box norms at most $\xi$. This is where the three-direction inverse is required. Write
$$
           L_d^*=\{t:M_t\ge\rho\},\qquad
           U_d=1_{\{\exists t\in L_d^*:N_t\ge\rho\}}
                     =\sum_\nu A_\nu g_\nu(w_d).
$$
Here $d$ as subscript denotes the pivot. The $A_\nu$ are disjoint ordinary atoms, $w_d$ its own extra sum, and $g_\nu$ are indicators vanishing for the empty list. All expansion lengths including $T_0$ and list tests are bounded by an initial constant $B_0$. The $f$-mass outside each $U_d$ is at most $2q\rho$.

Apply vertical cubics §1 to the $g_\nu$ at each cell and pivot jointly, getting coarse and fine conditional means $g_{\nu,0},g_{\nu,1}$ with
$$
       \|g_{\nu,0}-g_{\nu,1}\|_2\le\omega,\qquad
                       \|g_\nu-g_{\nu,1}\|_*\le\epsilon(k)          \tag{6}
$$
where $k$ bounds the coarse length. Write $U'_d$ for the coarse substitution. Then
$$
          \mathbb E T_0 U'_1 U'_2
                 \ge\sigma\mathbb E T_0+\eta-4q\rho-2\delta.        \tag{7}
$$
Indeed when testing a mixed residual, the three ordinary kernel directions change the tested sum by units. In the kernel of the other extra form it changes by three times a unit. For instance for the target $u+v$ against $u-2v$ use $(2,1)$. Against $v-2u$ use $(1,2)$. The reverse comparison takes $(1,-1)$ up to sign. Use all four differences to drop the unaries and the quadratic phases. This leaves precisely the mixed norm, since the nonunit step samples $3Z$ uniformly. The other extra factor may already have been replaced, since it is still a bounded unary on its own form. The coarse-to-fine error costs $B_0\omega$ in the full law.

By arithmetic-geometric means some pivot has the lower bound (7) for $\mathbb E T_0 V$ with
$$
          V=(U'_d)^2=\sum_\nu A_\nu r_\nu(w_d),\qquad
                          r_\nu=g_{\nu,0}^2 .
$$
Apply the second smoothing of [mixed four (8)](mixed-four.md) to the $r_\nu$ on the whole centre with ordinary $U^3$ and quadratic lists. Use $r_{\nu,0},r_{\nu,1}$ for its coarse and fine means and $V_0$ for the coarse substitution. Then for a nonempty fixed list $L$ one has on a positive fraction of cells, with the same pivot,
$$
          H=1_{\{L_d^*=L,\ V_0>\sigma+\rho\}},\qquad
                           \mathbb E H\ge d .                       \tag{8}
$$
Indeed the ordinary three kernel differences give error at most $\delta$ on the mean with $T_0$. Thus the superlevel probability is at least $\eta-4q\rho-3\delta-\rho$. Pigeonhole the lists and pivots. Recode at this pivot and apply §3. Only this one pivot's square is used at the graph stage.

For precision about tolerances, choose the second smoothing gap and its residual tolerance as functions of its own coarse size as in mixed four (8). This bounds both its single-cell error and the graph error below by $\delta$. Its maximum coarse size is independent of $k$ because the $r_\nu$ are treated as bounded unaries and the $A_\nu$ are original atoms. The record in §3 includes the ordinary readings for $H$ and $U_d$ and the **coarse** readings of (6) at each diagonal, sufficient to determine $U'_d$. Thus the residual costs of (6) in (7) and §5 are bounded by $C(k)\epsilon(k)$, with $C(k)$ independent of any fine length. Prescribe $B_0\omega+C(k)\epsilon(k)\le\delta$ before running (6). Include the two squared gaps, the mixed and ordinary powers of the residual norms and both type box powers among the protected observables. The factors themselves remain the original functions on restricted domains, irrespective of how the chart energies are recomputed.

## 5. Marginals, coupling and edge cost

For vertex $i$ and law $h$ write $U_{ih}$ for the actual support $U_d$ there and $w_i(\Sigma_h)$ for its coarse substitute $U'_d$. These are distinguished from the central variable $w$. We claim
$$
    \mathbb E_{\rm env}\mathbb E_{\mu_h}
       \big|\mathbb E_{\mu_h}(U_{ih}\mid\Sigma_h)-w_i(\Sigma_h)\big|
                              \le\delta+o(1).                      \tag{9}
$$
Test against the sign on the record at each environment. The coarse-to-fine cost precedes expanding this sign since the extra argument is uniform. Expand the remaining record test as a sum over record values. Against the residual on $2w+c_{i,h}$ take three full changes with $w$ increasing by a fresh increment and all $z_i$ changed by respectively zero, the same increment or its negative. They kill every ordinary unary in the graph and remove the ordinary quadratics. Add a fourth change increasing $w$ by three times a fresh increment, fixing all $z_i$. At the target these four directions give exactly the mixed norm by oddness. Every extra record phase, a function of $2w+c_{j,h}$, has zero mixed fourth difference by vertical cubics §1. Indeed apply the restricted change first and its difference has degree at most two in $w$. This proves (9) with the stated costs. It is important that the other diagonal sums have the same linear part, even though their offsets may be different.

In the first law,
$$
       \mathbb E D_H w_i(\Sigma_1)^2
                  \ge(\sigma+\rho)\mathbb E D_H-\delta-o(1).        \tag{10}
$$
Here the environment is integrated too. Use the second smoothing and just the three full directions from (9). The other factors comprise only $D_H$ and the original ordinary atoms. Thus the error estimate involves no expansion of the first coarse list. The substitute $V_0$ exceeds $\sigma+\rho$ on every vertex under $D_H$.

Couple the two records on their common submeasure as in [horizontal copies §3](../horizontal-copies.md), conditionally on the environment. Within an agreed record on this branch the two full samples are independent conditional samples of their respective laws. Put $D_*=D_H$ there and zero off this branch, and $Z_i=U_{i1}U_{i2}$. Let $p_H$ denote the probability of $D_H$ in the first law. By (5), (9), (10) and the overlap inequality,
$$
      \mathbb E D_*Z_i\ge(\sigma+\rho)p_H-4\delta-o(1),\qquad
                  \mathbb E D_*\le p_H,\qquad p_H\ge\beta .         \tag{11}
$$
No lower bound on each individual record probability is needed.

At edge $ij$ keep its designated law $h$ only. On the common branch the two off-diagonal cells in that law have list $L$, and $Z_i Z_j=1$ gives two crossed types in $L$ at which $N$ is at least $\rho$. Use the finite rule to choose for these types a matched pair from $L^2$, at which $M$ is at least $\rho$. These four factors are genuine at this edge by §2. Sum over the at most $q^2$ choices and drop all other constraints. Each law has its full original marginal in the coupling. On a primitive projected edge the conditional true count vanishes, and the two plus and two minus replacements each cost at most $\xi+o(1)$ by the protected box norms. Therefore
$$
                     \mathbb E D_* Z_i Z_j
                         \le 4q^2\rho^{-4}\xi+o(1).
$$
The exceptional projections contribute $o(1)$. Apply $\sum_i Z_i-\sum_{ij\in E(J)} Z_i Z_j\le n\sigma$ with weight $D_*$. This would give $n\rho\beta\le4n\delta+4e q^2\rho^{-4}\xi+o(1)$, a contradiction. Send the initial graph tolerance to zero. This proves (1) with the cited dependencies.

## 6. Scope and review points

The finite rule and relative version give the same actual-area transfer as ring charts §5 under its alignment and multiplicity hypotheses. The participating pivot can vary among the two prescribed ones. In particular with a fixed positive margin above $cL_m$ coverage of an aligned table by $c$ colours one obtains cubic many actual monochromatic configurations, or the corresponding $\Omega(n^{t+1})$ link conclusion under the stated link hypotheses. No such alignment has been extracted for arbitrary Steiner systems.

Checks of highest priority are vertical cubics §§2–3, the cubic invariance in §3 here, the use of an arbitrary unchanged function of $w$ in ordinary partner freezing, and the parameter order in (6)–(10). The same proof does not give the three-pivot equality. At a single cell two other extra kernels would give two restricted increments. Moreover the three aligned readings satisfy the extra linear equation of paired centres (3), so three independent fibre copies would give the wrong lower model.

[Finite checker](check_paired_four.py), seed 11571171. For 945 ordinary targets it checked all the required unit changes, the killing of the other forms and a direction fixing $w$. It checked 2,100 genuine edge equations, including 1,526 failed alternative copies, and 3,085 nonzero diagonal changes. The test embeds $K$ into a larger cyclic centre by multiplication by three. In $\mathbb Z/9$ with $K=3Z$, the element 3 belongs to $K\cap3Z$ but not $3K$. Thus it matters that (2) is obtained from the full bivector difference. These checks do not verify the asymptotic comparisons.

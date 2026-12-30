# Joining copies for the actual four positions

[JOINT PROOF mod LIT, provisional hand deduction and partial review.] The graph, overlap coupling and conditional chart comparison are from the BES notes [horizontal copies](../horizontal-copies.md) and [horizontal coupling](../horizontal-coupling.md). This is a separate derivation of the transfer from those inputs. The underlying inverses and chart arguments remain dependencies. In particular use [power box](power-box.md) and the preprint input there. No formal certification or priority claim.

## 1. Statement

Fix $l\ge1$ and $D>1$ coprime to six. Put
$$
             a=\chi_{3,l},\qquad b=\Lambda_D,\qquad
             c_j=\max(a,b^j),\quad 1\le j\le3.
$$
For groups of class at most two with $\exp G'\mid3^lD$, use the conventions of [ring charts §1](ring-charts.md). We obtain
$$
       \max(\lambda_3^\infty,\Lambda_{3^lD}^j)
             \ \le\ \Gamma_j(3^lD)\ \le\ \Delta_j(3^lD)\ \le\ c_j.    \tag{1}
$$
In particular $\Delta_j(3D)=\Gamma_j(3D)=\max(\lambda_3^\infty,b^j)$, without bounding the ambient exponent, and (1) is exact also when $b^j\ge a$. At higher ternary precision the single ternary constant may not be simultaneously attainable. With no nonternary component use the one-pivot theorem at $3^l$. The same upper bound works with the finite rules of [horizontal incidences (1)](../horizontal-incidences.md). On the cover the relative bound permits ordinary tests, meaning boundedly many finite colours on the three whole central axes and a bounded list of primary quadratics in the central inputs at each projected cell. The upper bound on actual rectangular area then follows under the multiplicity hypotheses there. The lower examples are the unrefined ones from ring charts §1.

Use the cover with centre $T\times P$, $3^lT=0$, $DP=0$, and projected group supported at the relevant primes. The remaining abelian factor is removed as in [horizontal product §7](../horizontal-product.md) by restricting its step first and then selecting a slice, using the finitely many nonnegative counts separately. Write $u,v$ for the central inputs of a cell in a given pivot chart and $w=u+v=(t,z)$. In a common chart the extra forms $w_d$ at other pivots have affine offsets as in horizontal product (5). They have pairwise determinants $\pm3$, invertible on $P$ only. The ordinary axes change by signed permutations with translations. All mark decompositions $f=\sum_{s\in I_d}f_s$ are for the same $0\le f\le1$ with $|I_d|\le q$. A counted tuple in a rule has its matched slots first. For every nonempty $L\subseteq I_d$ and every ordered pair $s,s'\in L$ of crossed types the rule admits some matched pair in $L^2$.

## 2. Inputs and order of choices

Take $j=2$ or $3$, as the single-pivot case is in ring charts. Fix a labelled graph $J$ from horizontal copies §2 with $n$ vertices, $e$ edges and independence ratio $\sigma$ arbitrarily close to $c_j$ from above. Each edge has a specified valid copy in $[j]$. Write $a_0=n+2e$. We will contradict an ordinary indicator test $T_0$ with
$$
                  \mathbb E(f-\sigma)T_0\ge\eta>0                    \tag{2}
$$
on a positive fraction of projected cells. Private choices and superlevel sets reduce failure of the relative bound to this case. All estimates until the graph comparison are inside one such cell. Take
$$
       0<\eta<1,\quad \rho=\eta/(100q),\quad d_0=\eta/(10\cdot 2^q).
$$
Use the graph lower bound $\beta=\beta(J,d_0,3^l,D)>0$ from horizontal coupling (2), decreasing it to at most one. Set
$$
        \delta=\rho\beta/(20(j+1)),\qquad
                         4e q^2\rho^{-4}\xi<n\rho\beta/4 .           \tag{3}
$$
Here $\xi>0$ is fixed before any regularization. The lower bound $\beta$ must precede all complexity choices.

At each pivot take common plus and minus partitions separately, with conditional means $M_s,N_s$ of each $f_s$ such that
$$
        \|f_s-M_s\|_{\Box,+}\le\xi,\qquad
        \|f_s-N_s\|_{\Box,-}\le\xi .
$$
Use power box (1) by energy increment as in horizontal product §4. The plus partition uses ordinary axes and quadratics. The minus one uses the two inputs, $w$ and quadratics. Define
$$
           L_d=\{s:M_s\ge\rho\},\qquad
           U_d=1_{\{\exists s\in L_d:N_s\ge\rho\}} .
$$
The $f$-mass outside each $U_d$ is at most $2q\rho$ by conditional expectation. For each fixed pattern of ordinary readings, $U_d$ is a union of atoms of a bounded colouring of $w_d$. Write it using disjoint ordinary atoms as
$$
                    U_d=\sum_{\nu} A_\nu\,g_\nu(t,z),               \tag{4}
$$
where $A_\nu$ comprise full truth-table atoms and $g_\nu$ are indicators. They vanish on empty lists. Let $B$ be a uniform finite bound on the number of terms and all the initial ordinary expansions, including $T_0$. Ordinary atom expansions use indicators of unary values and exact polynomial tests of absolute character cost one. The bound $B$ can be enlarged to cover all finite types.

## 3. Two regularizations in the correct order

First smooth the $g_\nu$ simultaneously by quartic factors on $P$ at each $t$. Write $g_{\nu,0},g_{\nu,1}$ for their coarse and fine conditional means. Use one coarse length bound $k$ for the whole cell at this pivot and pad the lists. We can impose, for any $\omega>0$ and positive function $\epsilon(k)$,
$$
  \|g_{\nu,0}-g_{\nu,1}\|_{L^2(t,z)}\le\omega,\qquad
  \sup_t\|g_\nu(t,\cdot)-g_{\nu,1}(t,\cdot)\|_{U^5(P)}
                                               \le\epsilon(k).         \tag{5}
$$
Indeed at the current coarse bound refine on each individual $t$ by [phase descent](../phase-descent.md). The length bound depends only on the current complexity and target. Promote all the refinements if the total projection gain averaged over $t$ exceeds $\omega^2$. The total energy is at most $B$. This gives a bounded number of promotions independent of $|T|$. There is no need to pigeonhole one decision per $t$. Use $U'_d$ for (4) with the coarse means. It lies in $[0,1]$.

With sufficiently small tolerances we have
$$
            \mathbb E T_0\prod_d U'_d
                       \ge\sigma\mathbb E T_0+\eta-j(2q+1)\rho .    \tag{6}
$$
Indeed the $L^2$ errors cost at most $B\omega$ per pivot before expanding any other factors. For the uniform error fix the ternary inputs first. All other extra unaries including already replaced ones are bounded functions of their respective $P$ extra forms. The three ordinary and at most two other extra forms are killed by five differences in their kernels on $P$. The tested multipliers are units there. Repetitions are permitted. These differences kill all joint quadratic phases. Thus the cost is at most $C(B,j)\epsilon(k)$, independent of the other coarse lengths. Choose the sum of these errors below $\delta\le\rho$.

By arithmetic-geometric means some pivot $d$ has
$$
             \mathbb E T_0 V\ge\sigma\mathbb E T_0+\eta-j(2q+1)\rho,
             \qquad V=(U'_d)^j=\sum_\nu A_\nu r_\nu(w_d),\qquad
             r_\nu=(g_{\nu,0})^j .                                 \tag{7}
$$
The identity here uses disjointness of the **ordinary** atoms. For this comparison the $r_\nu$ are just arbitrary bounded unaries on the whole extra variable. Their number is bounded by $B$ independently of $k$.

Next apply ordinary $U^3(T\times P)$ coarse and fine quadratic regularization to the $r_\nu$, getting $r_{\nu,0},r_{\nu,1}$ with $L^2$ gap at most $\omega_2$ and $U^3$ residual at most $\epsilon_2(m)$ at coarse length $m$. Let
$$
          V_0=\sum_\nu A_\nu r_{\nu,0}(w_d),\qquad
          H_L=1_{\{L_d=L,\ V_0>\sigma+\rho\}} .
$$
These are ordinary tests, because a quadratic of $w_d$ is a quadratic of the central inputs. Empty lists give zero. Let $B_2(m)$ bound the expansion length of any $H_L$. This bound depends only on $m$ and the earlier fixed $B,q,D,l$. Choose $\omega_2$ and then $\epsilon_2(m)$ so the following two costs are at most $\delta$:
$$
        B\omega_2+C(B)\epsilon_2(m),\qquad
        B\omega_2+C(B)B_2(m)^{a_0}\epsilon_2(m).                   \tag{8}
$$
The first bounds the error replacing $V$ by $V_0$ in (7), using the three ordinary kernel directions, whose multipliers on $w_d$ are units on the **whole** centre. The second is for a graph vertex below. Enlarge $C(B)$ for the bounded atom expansions as needed. From (7), the event $V_0>\sigma+\rho$ has probability at least $\eta-j(2q+1)\rho-\delta-\rho$. Thus some fixed nonempty $L$ gives $\mathbb E H_L\ge d_0$. Keep a positive fraction of cells with a common pivot, list and coarse bounds. Recode projected cells at this pivot. Set $H=H_L$.

To detail the first error choice, (8) gives a finite bound on $m$ independent of $k$ or the functions $r_\nu$. In addition to ordinary readings for $H$ and (4), record on each diagonal all the coarse $P$ readings in (5) at its own $t$. These determine $U'_d$ given the environment. The full record alphabet and conditional expansion size are bounded by a function $C_1(k)$ of $k$ and the preceding fixed bounds, independent of any fine length. In (5) impose
$$
          B\omega+\max\{C(B,j),C_1(k)\}\epsilon(k)\le\delta .       \tag{9}
$$
One can specify (8) first, then (9), before carrying out either regularization. This prevents a dependence cycle between them. The fine readings themselves are never included in the record.

## 4. Conditional laws and edges

Apply [horizontal coupling §§1–5](../horizontal-coupling.md) at the tolerance $\delta$. Protect the two box errors at every type, the two squared gaps in (5),(8), the whole $U^3$ cube means and the $U^5(P)$ cube means averaged over $t$. These are bounded joint observables of fixed arity. The uniform bound over $t$ in (5) is needed before restriction. Afterwards its averaged eighth or higher moments suffice, specifically the averaged $32$nd powers for $U^5$. Use the unchanged original functions on the restricted domains throughout. Let $\Sigma_h$ denote the record in copy $h$ and $D_H$ the event that all $H$ flags in that record pass. Use the same rule on every copy. The first-copy probability of $D_H$ is at least $\beta$.

At any vertex $i$ and in each copy $h$ let $U_{ih}$ be the true support (4) and $w_i(\Sigma_h)$ its first coarse version $U'_d$. With the projected parameters and ternary inputs fixed, put
$$
    e_{ih}=\mathbb E_{\mu_h}\left|
          \mathbb E_{\mu_h}(U_{ih}\mid\Sigma_h)-w_i(\Sigma_h)\right|.
$$
Then $\mathbb E e_{ih}\le\delta+o(1)$ over the environment. Indeed test the signed difference against the sign of its conditional expectation, an arbitrary bounded function of the finite record at that environment. The fine-to-coarse error costs $B\omega+o(1)$ before expansion by the uniform unconditional single sum. For the other error, expand the record test in its possible values at the fixed ternary inputs. Extra readings are now polynomial tests on $P$, including all readings at the other vertices. For the distinguished unary of $2w_P$ take the three changes with unit $w_P$ and all $z_{i,P}$ simultaneously unchanged, increased by one, or decreased by one, repeating two changes. These kill every ordinary unary with forms (4) of horizontal coupling. Five differences eliminate the joint quartics. The result is bounded by $C_1(k)$ times the sum-fibre uniformity error, with fixed finite sums absorbed into $C_1$. Averaging over the uniform ternary sum at that vertex and using Hölder gives the bound by (9).

In the first copy,
$$
    \mathbb E_{\mu_1}D_H w_i(\Sigma_1)^j
                     \ge(\sigma+\rho)\mathbb E_{\mu_1}D_H-\delta-o(1), \tag{10}
$$
where here and below the environment is integrated as well. This is the second estimate of (8) on the **whole centre** using the same three changes without repetitions. The target is now $r_\nu-r_{\nu,1}$ evaluated at $2w$ up to translation. Only $D_H$ and the original ordinary factors occur alongside it. In particular no conditional $P$ readings need expansion in (10). The substitute symbol on an invalid edge is still of the required linear form. The coarse version $V_0$ exceeds $\sigma+\rho$ on every vertex under $D_H$.

Use the common-submeasure coupling [horizontal copies (5)](../horizontal-copies.md) conditional on the environment. Write $\mathcal B$ for the common branch, and on it set $D_*=D_H(\Sigma_1)$, extending by zero off this branch. Put $Z_i=\prod_{h=1}^j U_{ih}$. By (10), the conditional total variation comparison and the $j$ errors just estimated,
$$
      \mathbb E D_* Z_i\ge
          (\sigma+\rho)\mathbb E_{\mu_1}D_H-(j+2)\delta-o(1).        \tag{11}
$$
For each edge $ik$ keep only its valid copy $h$. On the common branch the two off-diagonal positions in that copy have the same fixed list $L$ as both vertices. Choose the two crossed types from their witnesses for $U_{ih},U_{kh}$ and then the matched types in $L$ allowed by the rule. All four corresponding factors $M_s,M_{s'},N_t,N_{t'}$ exceed or equal $\rho$. Sum over at most $q^2$ choices and drop all other constraints. The marginal of the retained copy is its original law. The off-diagonal symbols on this edge are actual, and the two plus and two minus replacements each cost at most $\xi+o(1)$ by the protected box norms. Thus
$$
                     \mathbb E D_* Z_i Z_k\le q^2\rho^{-4}(4\xi+o(1)).
                                                                         \tag{12}
$$
The estimate does not require the other copies to realize that edge. The rank defect and primitive-step exceptions of the graph input enter only as $o(1)$.

Multiply $\sum_i Z_i-\sum_{ik\in E(J)}Z_i Z_k\le n\sigma$ by $D_*$. The right side in expectation is at most $n\sigma\mathbb E_{\mu_1}D_H$. Equations (3),(11),(12) would give
$$
       n\rho\beta\le n(j+2)\delta+4e q^2\rho^{-4}\xi+o(1)
                                         < n\rho\beta/2+o(1),
$$
a contradiction. This proves (1) subject to the given inputs. The finite type and actual-area consequences use exactly the representative argument of horizontal incidences §§3–4. This proof uses conditional $P$ uniformity and then full-centre smoothing of the power. The inverse theorem in [mixed differences](mixed-differences.md) is not required for this transfer.

## 5. Independent checks of the inputs

I compared the proof above with [horizontal mixed §§1–5](../horizontal-mixed.md). The latter uses a plus-box approximation of the whole power in place of (7)–(8). Its starting partition contains the excess test and the list, so the high event still has the required mean. The three vertex directions of [horizontal squares §5](../horizontal-squares.md) have images $(1,1),(2,0),(0,-2)$ at the vertex. They kill all ordinary forms at least once even with the substituted offset, so this alternative appears valid. The whole-centre unary step above uses only ordinary $U^3$ after the initial type approximations.

The following points matter for the graph input.

* On the free nonternary graph with one projected row and $j$ independent centre labels, retaining one index and refreshing all other labels makes the two conditional lifts independent given their retained labels. At each index the high conditional support thus has few occupied edges. Its row-mean cap follows by pulling back every row of a fixed smaller free graph into the given high rows by abelian counting. Before conditioning, each primitive edge is uniform by the random linear map and independent central translation. This proves the upper threshold $b^j$ by multiplying the row-mean bounds. The lower bound is Jensen on the product of $j$ copies of the original indicator. The ternary product and finite thinning are as in [horizontal copies §§1–2](../horizontal-copies.md).
* Conditional matching uses a finite ternary centre before requiring the other box to grow. Given sampled generators define $E$ on the actual triple of ternary free inputs by the conditional probability of coefficient rank defect. The mean is small identically in the generators. The full-rank part $(1-E)F$ alone is dominated in expectation by the original count. Subsequent ternary restrictions may cost the cube of the initial finite centre size on this part, paid in the inner limit. Preserve the mean of $E$ separately by the outer quadratic restriction, charging it only once at the final comparison. One cannot charge a fixed positive rank failure against this possibly large index.
* In [horizontal coupling §4](../horizontal-coupling.md) the first restriction only needs the ternary quadratic polar cut from ring charts §3. The second can afford all ternary values at the fixed outer index. In the conditional energy, the discrepancy on an atom is the squared integral of the residual divided by the new atom mass. Where the mass is small the cost is bounded by the mass itself. Else the numerator is controlled by one two-sample observable with shared ternary argument. Thus there is no factor equal to the size of the ternary group. The partner function at the distinguished form is a function of its own ternary argument since equal forms have identical arguments within a copy. Substitution of one common symbol on the two orientations of an invalid edge is needed at this step.
* Success fractions and the energy increment are fixed before the integer widths. On each pass the ternary choice is made on a dense slice and then frozen for the other box at the fixed outer index. Its possibly very small remaining density is used only in the inner limit. The record mismatch is charged once per vertex before applying the independence inequality. It is not divided by a record probability.

[Checker](check_mixed_four.py), seed 11571163. It verified 1,000 exact common-submeasure inequalities with 1,429 zero atom incidences. In 998 instances the common mass alone did not support the benchmark with the deficit term removed, even at exact conditional means. In a two-generator toy example at three, the density ratio of the zero pair before truncation was $17/9$, reduced to $16/27$ after conditioning out failed coefficient ranks. The checker also tested 1,800 labelled edges with 2,700 invalid copies requiring a substitute symbol. These are arithmetic checks and do not verify limiting arguments.

## 6. Reduction of endpoint attainment to the ternary family

Suppose $a>b^j$, $j\ge2$. For ordinary marks the following four statements are equivalent:
$$
 \Delta_j(3^l D)=a,\quad
 \Gamma_j(3^l D)=a,\quad
 \Gamma_j(3^l)=a,\quad
 \Delta_j(3^l)=a .                                                    \tag{13}
$$
In the last two families abelian factors of other orders may be included. If equality holds at the first supremum take a diagonal sequence approaching it. The relative bound of (1) against ordinary tests gives the linear crossed estimate of [horizontal factorization §1](../horizontal-factorization.md), namely $\mathcal C_d(f)\le2(a-\mathbb E f)+o(1)$ for each pivot. Thus the second equality follows. Now [mixed pivots §6](mixed-pivots.md) gives vanishing crossed counts with the nonternary step fixed to the identity. Conditional on the full nonternary cell each of these is exactly the ternary count for the same slice. By nonnegativity and the global mean, slices can be chosen with vanishing counts simultaneously and limiting density at least $a$. The ternary one-pivot bound gives the third equality. It implies the fourth, and the fourth implies the first by inclusion and (1). When $a=0$ the premise is impossible.

In particular failure of ternary endpoint attainment forces strict loss also in the mixed family whenever the ternary term strictly dominates. This does not identify the size of the loss. It leaves both the comparison of ternary precisions and the possibility that all horizontal thresholds vanish open.

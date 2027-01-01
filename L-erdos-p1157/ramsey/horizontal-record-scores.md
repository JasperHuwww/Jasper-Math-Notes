# Sequential independent-set scores for the actual four positions

[PROOF, provisional hand proof. Independent challenge requested.] The finite inequality in §1 is independent of the analytic inputs. Sections 2–5 give an alternative route within [horizontal mixed §§2–5](../horizontal-mixed.md) conditional on its cited inverse, geometric sampling and restriction inputs. They preserve the original upper threshold. The comparison of all records conditional on all ternary inputs in [horizontal coupling §1](../horizontal-coupling.md) can be replaced by at most $j-1$ signed scalar comparisons. A distinguished role of the common sum variable allows those comparisons using only the ordinary whole-axis $U^3$ energy family in that note. The separate $U^5(P)$ smoothing of the extra sums and the invariances of their coarse polynomials are still used. This does not give a new bound on the ternary horizontal constants.

## 1. One law per edge class

Let $J$ have $n$ vertices, its edges partitioned into $E_1,\ldots,E_j$, and independence number $\alpha=n\sigma$. For $w\in[0,1]^n$ put
$$
   S_h(w)=\max_{I\text{ independent in } E_1\cup\cdots\cup E_h}
                    \sum_{i\in I} w_i^{\,j-h},
       \quad R_h(w)=(S_h(w)-\alpha)_+,\qquad 0\le h\le j .
$$
Here $w_i^0=1$, including at zero, $S_0=\sum_i w_i^j$, $S_j=\alpha$ and $R_j=0$. Fix a deterministic ordering for ties. For $1\le h\le j$ let $I_{h-1}(w)$ attain $S_{h-1}(w)$ and put
$$
       t_{ih}(w)=1_{\{S_{h-1}(w)>\alpha\}}
                       1_{\{i\in I_{h-1}(w)\}}w_i^{\,j-h}.
$$
For any $U\in[0,1]^n$,
$$
 R_{h-1}(w)-R_h(w)
   \le \sum_i t_{ih}(w)(w_i-U_i)
                       +\sum_{ik\in E_h} U_i U_k.                  \tag{1}
$$
If the previous score is inactive, the left side is nonpositive. Otherwise select vertices of $I_{h-1}$ independently with probabilities $U_i$. Delete one endpoint per selected edge in $E_h$. The remaining set is independent up to and including $h$, and each deletion costs at most one unit of the new weight $w_i^{j-h}$. Taking expectations bounds $\sum_{i\in I_{h-1}}w_i^{j-h}U_i$ by $S_h(w)$ plus the edge term. Subtract and use $R_h\ge S_h-\alpha$.

In copy $h$ let $D_h\in[0,1]$ be a flag, and $w^{(h)},U^{(h)}\in[0,1]^n$ two vectors, with **any** joint law within this copy. Write $\mathbb E_h$ for the expectation, including all auxiliary inputs. The spaces need not be coupled. Define
$$
 \begin{aligned}
    A_h &= \mathbb E_h D_h\sum_i t_{ih}(w^{(h)})(w_i^{(h)}-U_i^{(h)}),\\
    B_h &= \mathbb E_h D_h\sum_{ik\in E_h} U_i^{(h)}U_k^{(h)},\\
    C_h &= \mathbb E_h D_h R_h(w^{(h)})
                  -\mathbb E_{h+1}D_{h+1} R_h(w^{(h+1)}) \quad(h<j).
 \end{aligned}
$$
Summing (1) gives the finite test
$$
 \boxed{\quad
     \mathbb E_1 D_1\left(\sum_i(w_i^{(1)})^j-\alpha\right)
         \le \sum_{h=1}^j(A_h+B_h)+\sum_{h<j} C_h .
       \quad}                                                     \tag{2}
$$
Only upper bounds on these signed errors are needed. In particular identity of the raw record distributions without their weight functions is insufficient. Neither equality of the environments nor a common lower bound on atom probabilities is required by (2).

This is a different sufficient test from [Round 7 transfer §6](../audits/codex/round7-transfer.md). The variables may be sampled independently across copies. A coupling of the records is one way of controlling $C_h$. In the setup of the audit, each normalized score $R_h/n$ lies in $[0,1]$ and is a common function of the environment and record, so the adjacent conditional total variation is sufficient. The conditional one-sided vertex bound there controls $A_h$ by $0\le t_{ih}\le1$.

## 2. The comparison that suffices in the mixed chart

Use the notation of [horizontal coupling §§1–4](../horizontal-coupling.md). The correction subgroup is denoted by $K$, with components $K_T,K_P$. The symbol $v$ here denotes the common summation variable called $w$ in that note, to separate it from the weights. At fixed projected parameters the free central inputs are uniform independent $v,z_1,\ldots,z_n$ in the restricted whole centre. The actual row and column coordinates at vertex $i$ have central entries
$$
    v+z_i+B(a,d_i),\qquad v-z_i+2e_{i,h}-B(b,d_i).
$$
Use the actual symbol on a diagonal and on the two orientations of each edge in $E_h$. At every other edge use the same one of the two symbol arguments in both unary symbol readings, as in that note. Keep the actual input pair for all local polynomial tests.

Let $\mathcal O_h$ consist of the **ordinary** readings only, namely $H$ at all positions and the ordinary factors of the vertex tests in [horizontal mixed (4)](../horizontal-mixed.md). Include the quadratic values used by these factors. With $D_h$ the flag of all the $H$ readings, let $w^{(h)}_i$ be the smoothed $U'_d$ at diagonal $i$. At fixed projected parameters the extra sum there is
$$
        2v+2e_{i,h}+B(a,d_i)-B(b,d_i).                             \tag{3}
$$
Its ternary component does not depend on $h$. Its remaining component changes across copies by an element of $K_P$. Retain the simultaneous invariance of all the coarse primary polynomials in the remaining input for every retained ternary sum. Then, for fixed projected parameters and $v$, the extra coarse readings at each diagonal and their output coefficients coincide across copies. In particular **for each ordinary record value** $o$ the product $D_h R_k(w^{(h)})/n$ at $\mathcal O_h=o$ is the same bounded function $\phi_{o,k}(v)$ in all copies, with the fixed projected parameters suppressed. As usual extend truth tables arbitrarily but consistently to unattained values. No invariance in the ternary summation variable is needed here.

We need the following whole-centre comparison. For each of the bounded list of ordinary atoms $o$ compare in each copy
$$
        \mathbb E_{v,z_1,\ldots,z_n}
                   \phi(v)1_{\{\mathcal O_h=o\}}                  \tag{4}
$$
with its value in the ordinary **first** ideal law of horizontal coupling §2. Use the same $\phi$ on both sides, allowing it to depend on the projected parameters and $|\phi|\le1$. In the ideal law drop the ordinary corrections in both components, preserving the common origin offset for the symbol. Do **not** substitute ideal extra coefficients in $\phi$. They keep the common values from (3).

If the mean over projected parameters of the sum over $o$ of absolute errors, uniformly in $\phi$ for each atom, is at most $\delta$, then $C_h\le2n\delta$ by going via the same ideal law. For $D_1$ alone the test $\phi=1$ also gives the original flag lower bound. Equivalently, one can compare the ordinary records conditional on the common variable $v$ in averaged total variation. The underlying vertex error $A_h$ must still be estimated with the remaining part of $v$ free. An attempt to condition on all of $v$ in that error would generally fail.

## 3. Why the extra test in (4) costs no new derivative

The ordinary unary forms, omitting translations, are
$$
               v+z_i,\quad v-z_i,\quad 2z_i,\quad z_i+z_k .
$$
In each triple of directions of [horizontal squares §4](../horizontal-squares.md) at least one fixes $v$. Thus the same three Cauchy–Schwarz differences kill even an arbitrary additional factor $\phi(v)$. Explicitly use the following directions, with $e_v,e_i$ the coordinate directions and unlisted entries zero.

* For $v\pm z_i$ use $e_v,e_i,e_v\pm e_i$.
* For $2z_i$ use $e_i$ and both $\pm e_v+e_i-\sum_{k\ne i} e_k$.
* For $z_i+z_k$ use $e_i,e_k,e_i$.

Every target increment is a unit multiple of the free increment on the odd centre. Every different form is killed in at least one direction, and three differences eliminate the ordinary quadratic phases. At a repeated argument first group all factors reading that form. The extra test never enters this group. In the successive Cauchy–Schwarz proof a factor independent of the differencing direction can be dropped by its supremum bound, including when it has previously been differenced.

We spell out the dependence on the chart construction. Take [horizontal coupling §§3–4](../horizontal-coupling.md) as inputs, including the two orders of limits, preservation of all requested means, control of true nonnegative counts, and simultaneous invariance of the extra polynomials. Run only the first energy family of §5 there, on the ordinary whole-axis unaries, adding the bounded list of ordinary record atoms to the graph tests. The following checks are needed for this change.

1. With the common and private ordinary replacements made, expand the ordinary atom predicates. At each repeated argument, common partition indicators collapse because those arguments coincide in the particular law. Approximate the common atoms by the ordinary quadratic factors at the required $U^3$ tolerances chosen after the expansion lengths. The directions above bound the cost uniformly in $\phi$, and the fully polynomial comparison is exact by the ordinary $K$ invariances, with $\phi$ unchanged. Keep the unweighted single-cell ideal mean tests needed for the flag.
2. On failure of (4), choose a witnessing function of $v$ at each failing projected pattern (one may use the sign of the conditional difference). Telescope over the fixed **original** factors, before expanding any replacement partition into atoms. A positive fraction of parameters then give a whole-axis $U^3$ lower bound on the product of a designated original residual and its same-form partners. The lower bound is independent of the widths and current energy lengths. The arbitrary factor $\phi$ is gone by the preceding direction check. No parameter pattern needs to freeze a table of functions of $v$.
3. The partner freezing in horizontal coupling §5 now uses the two integer boxes as there. For row or column partners use the affine independence of the corresponding neighbors in each component. For a symbol pair the reversed occurrence has the same argument. The new partner factor can be frozen per formal axis. The mesh on this partner and the private detecting quadratic raise the ordinary projection energy by the original positive increment. The means on fixed powers protecting the old ordinary projection equations are still included. All extra polynomial invariances and all observables needed in the vertex estimates are imposed in the restriction pass, without being refined in this energy increment.
4. The number of ordinary occurrences, ordinary atoms and additional comparisons is bounded prior to the passes. The width choice and termination proceed as for the first family in that proof. The first ideal flag lower bound still uses the common line in both boxes and the abelian counting input.

This proves (4) to the required tolerance under the stated inputs. There is no need in this comparison for a second energy indexed by ternary values, averaged $U^5(P)$ detection of ordinary-axis partners, or the two-sample observable for re-evaluating that second energy. Simultaneous restriction at fixed outer index is still needed for the extra polynomials.


## 4. Vertex and edge tests still on the actual inputs

Use the constants and model from [horizontal mixed §§2–3](../horizontal-mixed.md). In particular $0<\rho\le1$, $\beta$ precedes the approximation lengths, $q$ bounds the type list, and $4 e q^2\rho^{-4}\xi<n\rho\beta/8$ for $e=|E(J)|$. Use (4) with $\delta\le \rho\beta/(32j)$ and small enough for the ideal flag argument. The costs $C_h$ sum to at most $n\rho\beta/16+o(1)$.

Use $U_i^{(h)}$ for the original support indicator $U_d$ at diagonal $i$ in copy $h$. For the input on the left of (2) we use [horizontal mixed (9)](../horizontal-mixed.md) only in the first copy. Its proof uses the true uniform vertex marginal, the plus-box estimate against the ordinary $H$ readings and the flag lower bound. It does not use any comparison of the extra records across copies. Therefore
$$
 \mathbb E_1D_1\big(S_0(w^{(1)})-\alpha\big)
        \ge n\rho\mathbb E_1D_1-n\rho\beta/16-o(1)
        \ge 15n\rho\beta/16-o(1).
$$

For $A_h$ fix the projected parameters and all ternary inputs **within this copy only**. The weight $D_h t_{ih}$ is a bounded function of the ordinary record and the coarse extra polynomial values at the diagonals. The maximization and tie convention create no extra atoms since at these fixed inputs the scores are already determined by these readings. The original approximation [horizontal mixed (5), (8), (10)](../horizontal-mixed.md) gives
$$
                 A_h\le n\rho\beta/(32j)+o(1).
$$
Indeed the $g_1-g_0$ term is bounded before expanding the weight, by uniformity of the vertex sum and the preserved mean square estimate, at cost $B\omega+o(1)$ per vertex. Expand the weight only for the $g-g_1$ term. In the $P$ variables the target form is $2v_P$ up to a translation, with $v_P$ still uniform. Use the direction changing $v_P$ alone, then two directions changing it together with all $z_{k,P}$ with respective signs $+,-$, then repeat the first direction twice. These remove the other ordinary unaries and the primary quartics. The cost after integrating the ternary inputs is at most $L_1(k)\epsilon(k)+o(1)$ by the protected 32nd power. Here $k$ is the coarse length and $L_1(k)$ is the same bound on the expanded atom list as in (8) of that note. Thus one may estimate the required signed integral directly. No bound against a test allowed arbitrary dependence on $v_P$ is asserted at this step.

For $B_h$ use only edges $ik\in E_h$. On $D_h=1$ all four $H$ positions of such an edge are true, since the matched off-diagonal symbols agree in this copy. On $U_i^{(h)}U_k^{(h)}=1$ the two crossed types have $N$ values at least $\rho$ and lie in the same fixed nonempty list at all four positions. Select the permitted ordered matched pair for each ordered pair of crossed types as in [horizontal mixed §5](../horizontal-mixed.md). Its $M$ values are at least $\rho$ on the two matched positions. Dropping every other restriction by nonnegativity leaves at most $q^2$ tests at cost $\rho^{-4}$. The three-variable law in the selected copy is genuine at this edge. The four replacements use the two original box estimates. Under the vanishing true-count hypothesis this gives
$$
                     \sum_h B_h\le e q^2\rho^{-4}(4\xi+o(1))
                              < n\rho\beta/8+o(1).
$$
In particular no substituted symbol at an edge of a different class is used to infer a true mark. The three costs on the right of (2) add to at most $7n\rho\beta/32+o(1)$, a contradiction. This recovers the upper comparison of horizontal mixed (2) under its earlier analytic inputs with the changes in §§2–3 here.

## 5. What can and cannot be dropped

* The scalar comparison may be made after **all** random inputs are averaged, provided the scores use the actual weights computed in that copy, including all ternary dependence. The score inequality does not ask for a coupling on those inputs. Matching the unconditional law of a raw private label does not guarantee this property.
* The flag in (4) may include every prescribed reading. The only places requiring true square marginals in $B_h$ are the labelled edges in $E_h$. The $U^3$ comparison in §3 may test any function of $v$, but the vertex approximation in §4 may not. The latter is where the coarse polynomial structure is used a second time.
* In the finite comparison [Round 7 horizontal §4](../literature/round7/02-horizontal.md), suppose each true test is at most $L T+\epsilon_e$ with the notation there. Then (2) gives the finite bound
$$
 T\ge\frac1L\left(
    \frac{\rho^4}{e q^2}
       \left[\mathbb E_1D_1(S_0-\alpha)-\sum_h A_h-\sum_{h<j}C_h\right]
                      -4\xi-\epsilon_e\right)_+                  \tag{5}
$$
for $e>0$. No ambient density ratio $L$ uniform through all restrictions has yet been obtained here.
* There is a genuine need for some comparison. On a triangle with $E_1=\{12\}$ and $E_2=\{13,23\}$ take $D_1=D_2=1$, $U^{(h)}=w^{(h)}$, with vector $(1,0,1)$ in the first copy and $(1,1,0)$ in the second. Both vertex and edge costs are zero, but $S_0(w^{(1)})-\alpha=1$ and $C_1=1$. The vertices can be uniformly relabelled within an appropriate symmetric example as in §6 below.


## 6. Two finite separations

First let $J=K_4$ with $E_1=\{12,34\}$ and all four other edges in $E_2$. With flags one and $U=w$, let the first copy choose one index of each pair and the second choose a whole pair. Use uniform choices. Each coordinate has the same Bernoulli half law in both copies. Each selected set is independent for its own class. Yet the first score excess is one and the comparison cost $C_1$ is one. Equality of the one-vertex laws cannot replace the score comparison. One can even realize identical **unconditional raw** record laws with a common environment-dependent decoding. Take a uniform bit $t$ and independent uniform choices for the two possible selection procedures. In copy one the reported bit is $t$, and in copy two it is $1-t$. Report both auxiliary choices. Decode by selecting one index of each pair when the reported bit equals $t$, and the whole pair otherwise. The reported laws agree before decoding. The decoded scores differ.

Conversely, on the same graph let copy one always choose $\{1,3\}$ and copy two always choose $\{2,4\}$ with flags one and $U=w$. Both have $R_1=1$, so $C_1=0$ despite disjoint vector laws. The second edge cost is one. The scalar comparison therefore does not imply matching of records, and it can leave an actual edge charge.


[Exact tests](check_horizontal_record_scores.py) cover 3,888 score instances, the two separations, ordinary differencing directions through 17 vertices, 800 mixed-modulus correction tests and five odd-modulus three-input bijections. These finite checks concern identities and obstructions, leaving the analytic inputs in §§2–4 conditional.

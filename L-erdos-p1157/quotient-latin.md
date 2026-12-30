# Varying central quotients at the crossed sums of a Latin table

[PROOF mod LIT and the earlier local sampling and chart lemmas, provisional hand proof. Priority for review.] This strengthens [polynomial Latin tables](polynomial-latin.md) in elementary odd centres. An unbounded number of exceptional characters can be retained when they are separated. Their entire span is treated as one extra projected axis, which can vary with the sum. The two main points are the mixed inverse in [one subgroup direction](one-subgroup.md) and keeping the extra axis invariant throughout the chart iteration.

## 1. Statement

Fix an odd prime $p$ and a degree bound $D$. Let $Z$ be an arbitrary finite $\mathbb F_p$-space, $V$ any finite abelian group, and $C:V^2\to Z$ of additive difference degree at most $D$. As in [polynomial Latin §§1–2](polynomial-latin.md), put
$$
 (i,u)\star(k,v)=(i-k,u-v-C(i,k)),\qquad
 D_q(i,j)=C(j,q-i)-C(i,q-j),\qquad K_{q,\chi}(i,j)=\chi(D_q(i,j)).
$$
Define, for $s=(i,k)$ with $q=i+k$,
$$
  d_s=D_q(0,i)=C(i,q)-C(0,k),\qquad
  J_q=\operatorname{span}_{\mathbb F_p}
       \{D_q(i,j)-d_{(j,q-j)}+d_{(i,q-i)}:i,j\in V\}.               \tag{1}
$$
In particular $d_s$ also has difference degree at most $D$. The characters trivial on $J_q$ are exactly those for which $K_{q,\chi}$ factors as a product of two unaries. This follows by evaluating the factors at index zero and using skew symmetry and diagonal value one.

Assume that for each $\epsilon>0$ there is $L<\infty$ with
$$
   \limsup\Pr_q\left(\#\{\chi\notin J_q^\perp:
                  \|K_{q,\chi}\|_{\rm op}>\epsilon\}>L\right)
                                             \le\epsilon .          \tag{2}
$$
The norm uses uniform probability. There is no condition on $|J_q^\perp|$. At every fixed positive marked density there is then a positive normalized matched-rectangle count at the output pivot along this family. This includes the [finite type rule](horizontal-incidences.md) and, by [polynomial Latin §5](polynomial-latin.md), partial Latin tables aligned on a positive fraction at comparable order with one diffuse projection. On odd-order bases the resulting nondegenerate four-sets use exactly seven points.

The inverse inputs here only concern the prime field. They are [Tao–Ziegler, Theorem 1.11](https://arxiv.org/pdf/1101.1469#page=4) for ordinary $U^4$, and [Ziegler v2, Theorem 1.1](https://arxiv.org/pdf/2612.23315v2#page=2) for the three-direction box, a preprint input. The further removal and density Hales–Jewett dependencies are as in [integer charts §2](ramsey/integer-charts.md). No inverse on a general torsion group is needed here.

## 2. Analytic comparison with the enlarged exceptional set

For $|r_s|,|b_s|\le1$ on $Z$ assume
$$
        M_s=\mathbb E_{h\in J_q}\|\Delta_h r_s\|_{U^3(Z)}^8
                                                       \le\tau^{16}.
$$
At $s=(i,q-i)$ and $s'=(j,q-j)$ we have
$$
 \limsup\mathbb E_{q,i,j}
     \|r_s(w)b_{s'}(w+D_q(i,j))\|_{U^3_w}^8
                          \le 2\epsilon+(1+L)\tau^8 .               \tag{3}
$$
Indeed writing $D_t$ for the threefold multiplicative derivative, conditional Parseval gives
$$
  \mathbb E_{t\in Z^3}\sum_{\chi\in J_q^\perp}
                       |\widehat{D_t r_s}(\chi)|^2=M_s .            \tag{4}
$$
This is also the mean squared conditional expectation on the quotient. In particular $\|r_s\|_{U^4}^{16}\le M_s$. In the proof of [polynomial Latin (5)](polynomial-latin.md) the contribution of the full annihilator therefore costs at most $\tau^8$ by Cauchy, bounding the other factor by Parseval. The remaining large characters cost at most $L\tau^8$ by [high commutator rank (8)](high-commutator.md). All other characters on each good $q$ together cost at most $\epsilon$ by the operator bound and Parseval. The exceptional $q$ cost at most $\epsilon$ in the limit. This proves (3) and its reversal.

The required approximation to a unary $g_s(w)$ at this cell now uses a bounded cubic list **and arbitrary bounded colours of**
$$
                        w-d_s\bmod J_q .                            \tag{5}
$$
Indeed [one subgroup §4](one-subgroup.md) applies with $H=J_q$. Translating the quotient colour by the fixed $d_s$ is immaterial. If the fine residual fails the prescribed mixed norm bound, adding the detecting phase and a finite discretization of the quotient function gains a fixed amount of projection energy. The elementary ternary cubic recording in [cubic descent §1](cubic-descent.md) uses at most ordinary cubics and linears. Thus for any coarse to fine $L^2$ tolerance and any positive mixed norm tolerance function of coarse complexity, joint coarse and fine conditional means are available for the bounded unary list as in [high commutator rank (3)](high-commutator.md). Count the quotient palettes as part of complexity. The residual between an original indicator and its fine expectation is bounded by one.

## 3. Chart claim with a fourth axis

Use [cubic restriction §4](cubic-restriction.md) as adapted in [polynomial Latin §§3–4](polynomial-latin.md). We claim the same conclusion for indicators with arbitrary private finite colours on the following **four** arguments, together with the original cubic lists:
$$
\begin{array}{c|c|c}
 \text{formal axis} &\text{projected image}&\text{central input}\\ \hline
 R&i&u\\
 S&k&v\\
 R-S&i-k&u-v-C(i,k)\\
 R+S&q&u+v-d_s\bmod J_q .
\end{array}                                                        \tag{6}
$$
The image is evaluated using independent origins and a common homomorphism on the two integer boxes. In particular the fourth quotient may vary arbitrarily with the projected **sum**, but stays fixed for each formal sum. The conclusion supplies a positive lower bound $\beta(p,d)$ depending on $p$ and the central mean floor $d>0$, independent of complexity and active fraction, on a restricted square with the indicated small true counts, additional small signed cube norms and cell protections. We check the changes to that argument.

**Containment.** Include all differences of both offsets $C(s)$ and $d_s$ between projected grid cells among the generators of $K$. Use both lists (6) of polynomial Latin tables. The degree, period, number of toggles, extension outside the integer box and seed argument are unchanged after increasing the finite list bounds. In the new central subspace $W\supset K$ all third domains before projection are a single coset of $W$, and all fourth domains before projection are also a single coset of $W$. Their signs are as in (6). In the ideal model freeze both offsets at the same projected origin for every cell. Each of these changes of argument belongs to $K$. All private tests and temporary polynomial approximants involving these domains use the actual cell's offset on pullback to $W$. In the seed tests an old cell is fixed before varying the copying matrix. There is no polynomial dependence requirement on $J_q$.

**Actual arguments.** For a square label its two crossed projected cells by 1 and 2, the other cells by 12 and 21. At crosses with projected rows $i,j$ and common sum $q$ put $D'=D_q(i,j)$. In the actual law use independent uniform $w,z_1,z_2\in W$ with rows $w+z_1,w+z_2$ and columns $w-z_1,w-z_2+D'$. The matched symbols agree at 12 and 21. The fourth arguments at 1 and 2 are $2w-d_1$ and $2w+D'-d_2$. They are identical modulo $J_q$ by (1), and their difference belongs also to $K$. In the ideal law drop $D'$ and freeze the two offsets. There is again exact agreement at both repeated axes. The other fourth arguments occur singly. Repeated row and column arguments agree as usual. In both laws one common representative can be used at each repeated fourth form for **every** function invariant modulo $W\cap J_q$. The relevant translation for that representative from one law to the other lies in $K$.

**Directions.** The ten distinct linear forms in the three independent inputs $(w,z_1,z_2)$ are
$$
       w\pm z_1,\ w\pm z_2,\ 2z_1,\ 2z_2,\ z_1+z_2,\ 
                     2w,\ 2w+z_1-z_2,\ 2w-z_1+z_2 .
$$
For each target the following directions kill every other form at least once while changing the target by units. The other cases follow by interchanging 1 and 2 and by simultaneously negating both $z$ coordinates.
$$
\begin{array}{c|ccc}
 w+z_1 &(0,1,0)&(1,0,2)&(1,1,-1)\\
 2z_1 &(0,1,0)&(1,1,-1)&(1,-1,1)\\
 z_1+z_2 &(0,0,1)&(0,1,0)&(0,1,1)\\
 2w &(1,0,0)&(1,1,-1)&(1,-1,1)\\
 2w+z_1-z_2 &(0,0,1)&(0,1,0)&(1,1,-1)
\end{array}                                                        \tag{7}
$$
For example the last target changes by $-1,1,4$. Repeat one of the directions to remove cubic phases. For a single cell the four pairwise independent forms $u,v,u-v,u+v$ each use the kernels of the other three, then repeat one. Thus all the replacement and smoothing estimates in [integer charts §7](ramsey/integer-charts.md) use ordinary $U^4$ on the current central space, precisely as in cubic restriction. The additional signed cubes continue to use $U^3$ via that note's (2).

## 4. Invariance through the iteration

At a fourth axis use the actual current domain $(W-d_s)\bmod J_q$ with uniform measure, equivalently a coset of $W/(W\cap J_q)$. Keep the common partition there and take private phase readings on this quotient. Every function used there, including its conditional expectation, is invariant under $W\cap J_q$ when lifted to the representative domain. On a smaller subspace this persists. For a function on the quotient the $U^4$ norm upstairs and downstairs agree, since a uniform input and independent increments project to uniform independent ones. Consequently every detecting or temporary phase at this axis can be chosen **on the quotient** by ordinary inversion there. Its lifted readings have the required degree and bounded alphabets. Protect atom masses, integrals, cube observables and old energies as in integer charts, using their lifts. Each formal axis of a later chart maps into just one old formal axis of the same kind. Restriction therefore gives well-defined common partitions at every pass.

For clarity, the common-atom comparison first expands all structured unaries on their common and private factors. The two actual fourth occurrences use identical common-atom inputs in the quotient, so two indicators collapse to one or zero. The same holds in the ideal law. For smoothing one such indicator its lifted representative may be taken from either occurrence. The lift and the private phases are invariant under the discrepancy of these representatives. For comparison with the ideal law the generator tests make the smoothing polynomials and the private readings unchanged under the remaining shifts in $K$. Before expanding the conditional means, a failed replacement instead gives large $U^4$ of the unary residual times the partner, by (7). For the fourth axis this product is well-defined on the quotient with no translation between the two terms. A common translation disappears from the norm. This is the reason to do the energy increment on the quotient itself.

It remains to check the partner freezing for the extra formal axis in [integer charts §6](ramsey/integer-charts.md). With designated diagonal position $(R_1^*,S_1^*)$, let $v_0=R_2^*-R_1^*=S_1^*-S_2^*$. Choose a signed coordinate functional $\ell$ with $\ell v_0=1$, available in the two-vertex stencil. In the old random parameters $(A,D_0,L)$ of that note take changes, for new variable vectors $I,J$,
$$
       \Delta L=J\ell,\quad
       \Delta A=I-\Delta L R_1^*,\qquad
       \Delta D_0=J-\Delta L S_1^* .
$$
The designated cell moves by $(I,J)$ and its partner by $(I+J,0)$. Thus for a fixed new formal sum the **whole** partner function including its projected quotient is frozen by blocked density Hales–Jewett. At a single occurrence no partner is needed. The other axes keep their original multiplier-one changes. The common partition can now be refined by a mesh of this partner on its quotient, and the detecting cubic goes into the private list as above.

These are all the changes in the chart proof. In particular the ideal lower bound still uses the entire accepting set at each projected cell, via the same fixed stencil and abelian counting. It does not impose a common fourth colour across projected cells in advance. With expansion length $b$ the energy ceiling becomes $4b$ per cell, the number of replacements per law is at most $16b^4$, and the discrepancy threshold and increment can be chosen before any pass from $p,b,d$ alone. The reverse choice of widths and the slow dimension choices are unchanged. This proves the claim of §3, including with vanishing additional signed cubes.

## 5. Four actual marks

Apply [high commutator rank §§3–6](high-commutator.md) using the enlarged chart claim. The first, plus and minus, partitions are unchanged. The two-level regularization of the crossed unary list in its (2) uses §2 above. Its single-cell mean check uses $\|r_s\|_{U^4}^{16}\le M_s$. Thus the event in its (4) has the required mean and complexity using precisely (6) and cubics, with only coarse complexity entering the chart claim.

For each possible coarse complexity $k$, take the positive tolerance $\kappa(k)$ of that claim for the **fixed** desired final errors as in high commutator rank §5. Choose $\epsilon$ with $2\epsilon<\kappa(k)/3$, then take $\tau$ with $(1+L)\tau^8<\kappa(k)/3$ and meeting the single-cell requirement. This specifies a mixed tolerance function before regularization. As in that proof the active cell fraction for a fixed list and coarse size can be taken at least a constant times $2^{-k}$ by pigeonholing with summable weights and passing to a subsequence. Extend the residuals and partners by zero off these cells. Formula (3) supplies the required small averaged signed cube powers. Use the fixed tolerance version of §3, which follows by contradiction from its vanishing-error version.

At the selected square first impose only the matched list flag. The fine minus and plus residual comparisons giving (6) of high commutator rank are unaffected. Then compare the products of the two crossed extra unaries by the protected $U^3$ norms before imposing any cubic or fourth-axis acceptance. The other terms use only ordinary unaries and quadratics as in high commutator rank §6. The final change from fine to coarse costs only the protected marginal $L^2$ errors. Imposing the coarse four events now contradicts the small true counts. This proves the assertion. The argument does not require the nonzero part of $J_q$ to have bounded dimension, nor the quotients at different sums to be identified.

# Detecting discrepancy on a prescribed set of testing rows

[Provisional hand proof] We use the three-letter deletion in [sparse walks §4](ramsey/sparse-walks.md) and a local version of the packing in [finite options §2](finite-options.md). The key point is that the centres in the packing can be discarded immediately by testing against the first active comparison on their classes of labels. We never need to match the centres at different holes.

**Later result.** [Angular rectangles](angular-rectangles.md) extends (6)–(9) to the half regime with $N=o(n^3)$ and $K(S)=o(1)$. The local assertion (2) and testing-edge assertion (5) here keep their separate hypotheses.

## 1. Local statement

Let $E\subset X\times Y\times Z$ be partial Latin in the half regime, with $N=o(n^3)$ as in [fresh flip](fresh-flip.md). Use the two graph bounds of [finite options §1](finite-options.md) with $rh=o(n)$, requiring the second bound at **every** fixed positive threshold, just as for the first. Thus for each fixed $\eta>0$ at most $O_\eta(nh)$ distinct ordered symbol pairs $c,c'$ have
$$
 e(c,c')=\#\{y:T_y c,T_y c'\text{ exist},\
           G(T_y c,c')=G(T_y c',c)=1\}\ge\eta n
$$
after an optional deletion of $o(n)$ symbols. The row bound is [Gram window §1](ramsey/gram-window.md) at scale $r$. These hypotheses hold with $r=h=R=1+N/n^2$ if $N=o(n^{5/2})$.

Consider any list of distinct triangles
$$
 \tau=((a,s,t),(x,b,t),(x,s,c)),\qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $P_b:A_b\to B_b$ for the matching at $b$, $T_b$ for its inverse, $g_c(p)=2G(p,c)-1$, and $w_{ab}(p)=g(a,P_b p)$ on $A_b$. Put $U_\tau=\{p\in A_b:g_c(p)\ne w_{ab}(p)\}$. Assume only the first test
$$
                 n^{-4}\sum_\tau\sum_{p\in U_\tau}F(p,s)=o(1).
                                                                    \tag{1}
$$
This holds on every list in a square $b,s\in S$ with $K(S)=o(1)$ by [adaptive triangles §7](adaptive-triangles.md).

For fixed $\epsilon,\lambda>0$ and arbitrary sets $D_{ab}\subseteq A_b$, we have
$$
 \boxed{\quad\lim_{\delta\downarrow0}\limsup_n n^{-3}
  \#\left\{\tau:
       |U_\tau|\ge\epsilon n,\
       \sum_{p\in D_{ab}}G(p,c)\ge\lambda n,\
       |U_\tau\cap D_{ab}|\le\delta n
        \right\}=0.\quad}                                         \tag{2}
$$
The sets may be chosen after seeing the entire list. If $D_{ab}=D_b$ depends only on the matching, the middle condition may be replaced by $|D_b|\ge\rho n$ for **any** fixed $\rho>0$. Indeed at each $b$ the cut of $G$ gives the estimate $|D_b|/2+o(n)$ for that sum in absolute mean over $c$. The multiplicity of $(b,c)$ in the list is at most $n$, since $(b,c,s)$ determines the triangle. Take $\lambda=\rho/3$. For general $D_{ab}$ one can instead ask that $\#\{p\in D_{ab}:w_{ab}(p)=1\}\ge\rho n$, since at most $\delta n$ of these rows are lost on the event in (2).

## 2. Three deletions and local packing

Suppose (2) fails. On a subsequence take a positive sublist of the indicated triangles with $\delta=\delta_n\to0$. Delete holes $(a,b)$ with fewer than $\gamma n$ remaining choices of $s$ for a sufficiently small fixed $\gamma>0$. The cost is at most $\gamma n^3$. Choose a remaining hole uniformly, and draw $s,j$ independently from its retained labels, giving $c,c'$. Each quadruple $(a,b,s,j)$ has mass $O_\gamma(n^{-4})$ with constants also depending on the retained density. Both symbols have marginal masses $O_\gamma(1/n)$.

For any $\mathcal P\subseteq Z^2$ of size $o(n^2/r)$,
$$
 \mathbb E 1_{\mathcal P}(c,c')\operatorname{dist}(g_c,g_{c'})=o(1)
                                                                    \tag{3}
$$
in normalized Hamming distance on **all** rows. Here is the full-denominator argument. The disagreement on $A_b\cap A_s\cap A_j$ is negligible by (1), since either triangle has at most $n$ choices of partner. Count the retained pairs with weight $n^{-4}$ first. A tuple $(c,c',b,s,j)$ determines the pair by $a=T_s P_b T_s c$. Fix $c,c'$ and two letters of $b,s,j$. The third letter is uniform on its fibre. Fibres of size below $L$ on the selected pairs cost at most $L|\mathcal P|/n^2$. Choose $L/r\to\infty$ slowly so this tends to zero. On any subsequence with nonvanishing retained mass the free letter has marginal atoms $O(1/n)$ after conditioning on retention and deleting short fibres, by the original four-index count. The disagreement intersected with the other remaining row tests is fixed on each fibre. Apply [Gram window (3)](ramsey/gram-window.md) to remove the free letter's test. Repeat from the full restricted list for each of the three letters, paying negligible short-fibre errors each time. This proves (3) by the density bound relating the two measures.

Fix $\eta<\lambda^2/2$. Apply (3) to the diagonal and the pairs with $e(c,c')\ge\eta n$ outside the exceptional symbols. Their number is $O_\eta(n+nh)=o(n^2/r)$. Exceptional symbols have negligible marginal mass. Thus there is $\alpha_n\downarrow0$ sufficiently slowly that, apart from negligible pair probability, distance greater than $\alpha_n$ implies $e(c,c')<\eta n$ and $c\ne c'$.

At a given hole put $Y_c=\{y:T_y c\in D_{ab}\}$, counting defined values only. Then
$$
 |Y_c|\ge\lambda n,\qquad
 |Y_c\cap Y_{c'}|\le e(c,c')+2\delta_n n\qquad(c\ne c').           \tag{4}
$$
For the second assertion, on $D_{ab}$ the two columns agree outside at most $2\delta_n n$ rows. More precisely, a missing opposite entry requires one of the two preimages to be a disagreement row of the two columns. Each disagreement row has just one of $G(p,c),G(p,c')$ positive, so it pays at most one label $y$ by Latin uniqueness. This gives the stated factor two.

Take $q>2/\lambda^2$ fixed and draw $q$ independent labels at the hole. Except on negligible probability, if all pairs are farther than $\alpha_n$ then all intersections in (4) are bounded by $(\eta+2\delta_n)n$. This is impossible since
$$
 (q\lambda)^2 n\le\sum_y\left(\sum_{i=1}^q1_{Y_{c_i}}(y)\right)^2
 \le qn+q(q-1)(\eta+2\delta_n)n.
$$
If the minimum uncovered fraction at a hole by $q-1$ balls of radius $\alpha_n$ centred at sampled columns is $u$, the probability of mutually far draws there is at least $u^{q-1}$ by successive exposure. Hence $\mathbb E u=o(1)$.

Assign the covered labels at each hole to these centres. At fixed $(a,b)$ and centre $v$ the label class $J$ and the disagreement set $D=\{p\in A_b:v(p)\ne w_{ab}(p)\}$ are fixed. The cut of $F$ gives
$$
                |D||J|/2 \le \sum_{s\in J,p\in D}F(p,s)+o(n^2)
$$
uniformly. The sum over all classes and holes on the right is $o(n^4)$ by (1) and the cost at most $\alpha_n n$ per covered triangle for changing its column. There are only $O_q(n^2)$ classes. Changing back and restoring the uncovered mass gives $\sum_\tau |U_\tau|=o(n^4)$ on the retained list, contradicting its definition. This proves (2).

## 3. Dense marks on the testing edge

Assume now $N=o(n^{5/2})$, $K(S)=o(1)$ and $|S|\ge\rho_0 n$, with $K$ the unsigned reversal count in [square synchronization §1](square-synchronization.md). Use both active tests on all triangles with $b,s\in S$. For every $C\subseteq S$ with $|C|\ge\rho n$ and every mark $D\subseteq E$ of size at least $\kappa n^2$ supported on $b\in C$,
$$
       \boxed{\quad n^{-4}\sum_{\tau:\ b,s\in C}|U_\tau\cap D_b|
                       =\Omega_{\rho,\kappa}(1),\qquad
       D_b=\{p:(p,b,P_b p)\in D\}.\quad}                           \tag{5}
$$
Positive lower bounds here and below are along the given sequence, uniformly in the indicated choices. Indeed $C_0=\{b\in C: |D_b|\ge\kappa n/2\}$ has size at least $\kappa n/2$. Apply [finite options (2)](finite-options.md) on $C_0^2$. A positive fraction of triangles in the full denominator have $|U_\tau|\ge\epsilon n$ for some fixed $\epsilon>0$. Equation (2) detects them on $D_b$ outside an arbitrarily small loss at a sufficiently small fixed threshold. This proves (5). In particular the average discrepancy over $s\in C$ is bounded away from zero in iterated lower tail on the real edges with $b\in C$. The set of edges in that lower tail would itself be an allowed mark.

This argument needs no structure of the marked edges inside the matching. The restriction is on the **testing** edge. The two generating labels must lie in the same dense square for the supply from finite options. Neither an arbitrary mark on both generating edges nor a prescribed ordered pair of labels is asserted.

## 4. Simultaneous support on every rectangle

Use [angular support §§1–7](ramsey/angular-support.md) with $M=\min(n,\lceil R\log(2+R)\rceil)$ on the square $S^2$. Here $R\to\infty$ by [weighted descent (12)](weighted-descent.md). Discarding tips of higher multiplicity loses $o(1)$ discrepancy mass on the full square by fresh flip, hence also in (5) simultaneously for every mark and subsquare. Write
$$
      W_b(p,s)=n^{-1}\sum_{\tau:\ b,s\ {\rm fixed}}1_{U_\tau}(p),
      \qquad W(p,s)=\mathbb E_b W_b(p,s)
$$
on the retained list. After extraction let $L$ be the invariant support on $X\times Y$ and $L'$ the corresponding support on $Z\times Y$ in the transposed system. In particular $\mathbb E W(1-L)=o(1)$ and the corresponding assertion holds in the other orientation. Both satisfy
$$
 \boxed{\quad
   \inf_{|P|,|B|\ge\gamma n}\mathbb E_{p,s}1_P(p)1_B(s)L(p,s)
                   \ \text{has positive lower limit}\quad}       \tag{6}
$$
for every fixed $\gamma>0$, with $P$ on the appropriate part. There is **no** restriction $B\subseteq S$.

Indeed for $B\subseteq S$ apply (5) with $C=B$ and the real cells on $P\times B$, of positive density by the cut of $F$. This gives the lower bound first for $W$ and then for $L$. For general $B$, at a fresh symbol $t$ write $M_t p=y$ at a real cell $(p,y,t)$. The angular move sends $(p,s)$ to $(M_t^{-1}s,M_t p)$ when defined. The image of the defined part of $P\times B$ contains
$$
                       M_t^{-1}B\times (M_t P\cap S).
$$
For almost all $t$ the first factor has size at least $\gamma n/3$ by the cut of $H$. The mean size of the second factor is $n^{-1}\sum_{p\in P,s\in S}F(p,s)\ge(\gamma\rho_0/2-o(1))n$, so both factors are large simultaneously on a positive fraction of symbols. The preceding rectangle bound and the angular invariance in mean give (6), by injectivity at fixed $t$. The same proof gives a positive integral of the one-step angular average of $W$ over every such rectangle. The dual proof uses §1 in the transposed system, which is why we use the count hypothesis here.

For $\xi>0$, let $B_J(k)=\sum_{j\le\lceil k\rceil}\sigma_j(J/n)^2$. It follows that
$$
       \liminf_n\inf_{|P|,|B|\ge\gamma n}
                         B_{1_P f 1_B}(R^\xi)>0                   \tag{7}
$$
and likewise for $h^\top$. Indeed $fL$ is approximable in mean square at rank $M^{o(1)}=R^{o(1)}$. Restrict its approximant on both axes to capture at least the mass in (6) up to vanishing error. If (7) failed one could start the extraction on the offending subsequence. Thus (7) holds without an extraction in its statement.

## 5. All four patterns on a marked edge rectangle

For every dense $C\subseteq Y$ put
$$
                   \Gamma_C(p,z)=\mathbb E_s1_C(s)L(p,s)L'(z,s).
$$
Then, uniformly for $|C|\ge\gamma n$,
$$
 \lim_{\epsilon\downarrow0}\limsup_n
           \Pr_{p,z}\{\Gamma_C(p,z)\le\epsilon\}=0.                \tag{8}
$$
For any fixed small error fraction, (6) first gives a positive lower bound on $|C_z|/n$, where $C_z=\{s\in C:L'(z,s)=1\}$, outside that fraction of $z$. Apply (6) once more for $L$ separately on each such $C_z$. The second error fraction may be chosen just as small, uniformly in the sets. This proves (8) with the full product denominator, so it remains valid on arbitrary dense sets of real edges.

In particular let $D$ be **any** dense subset of $E$ and use the measure $n^{-2}$ per edge $e=(p,b,z)$. Let $Q(e,s)=L(p,s)L'(z,s)$, $\chi_{ij}(e,s)=f(p,s)^i h(s,z)^j$ for $i,j\in\{0,1\}$. By (8) the integral of $Q$ on $D\times C$ is bounded below. By [angular support (8)–(9)](ramsey/angular-support.md) each of the four patterns has one quarter of this mass up to $o(1)$. The double positive pattern gives an actual triangle $(a,s,z),e,(p,s,c)$ with both outer marks $L(a,b)=L'(c,b)=1$ outside $o(n^3)$ errors. This applies even when $C$ and the labels of $D$ are outside the original square.

More generally for arbitrary bounded vectors $u(e),v(s)$ in $\mathbb R^4$ let $Y_b(p,s)=1_D(e)1_C(s)\sum_{i,j}u_{ij}(e)v_{ij}(s)\chi_{ij}(e,s)$ on real edges and zero otherwise. Then
$$
 \mathbb E_b B_{Y_b}(R^\xi)
    \ \ge\ \int_{D\times C} Q(e,s)\sum_{i,j}u_{ij}(e)^2 v_{ij}(s)^2-o(1)
                                                                    \tag{9}
$$
for every fixed $\xi>0$. Indeed $QY$ is approximable in this family norm by the multiplier assertions, and the off-diagonal terms of its squared norm are negligible by the sign cut bound on the edge and label axes. The right side has positive lower limit whenever the same integral **without $Q$** has positive lower limit. Some index then has positive unweighted product integral, so both bounded factors are bounded away from zero on dense subsets of their respective marks, and (8) applies. Finite sums of separable coefficients allow the same expansion, but a general joint selector is not justified by this argument. Neither (6) nor (8) proves that the invariant supports have full density.

## 6. Checks

[DATA] [Finite checks](code/check_codex_local_discrepancy.py) on 352 boards verified 18,662 nonempty letter fibres, 1,334 distinct-output tests of (4), 264 off-diagonal repetitions, 5,175 class error budgets and 3,520 rectangle moves. The two successive threshold argument in §5 was checked on 192 pairs of masks, 120 with positive final threshold. The finite checks do not prove the asymptotic implications.

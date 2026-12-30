# Four actual positions when the commutator exponent is divisible by three

[PROOF mod LIT and the local box and sampling proofs, provisional hand proof. Independent review requested.] The new ingredients are [several copies](horizontal-copies.md) and [conditional record matching](horizontal-coupling.md). The method need not identify the three crossed walks on the actual ternary group. It allows unrelated private nonternary polynomials at every ternary sum. For the two-position problem alone see also the shorter [mixed pivots](ramsey/mixed-pivots.md).

## 1. Statement

Fix $l\ge1$, $D>1$ prime to six and $j\in\{1,2,3\}$. In the notation of [ring product §1](horizontal-product-rings.md) set
$$
     b=\max_{p^k\Vert D}\lambda_{p,k},\qquad
     c=\max(\lambda_{3,l}, b^j).
$$
For finite groups of class at most two with $\exp G'\mid 3^lD$, allowing unbounded ambient exponent, the simultaneous thresholds of [horizontal product §1](horizontal-product.md) satisfy
$$
 \boxed{\quad
     \max(\lambda_{3,1},b^j)
            \le\Gamma_j(3^lD)\le\Delta_j(3^lD)\le c .\quad}        \tag{1}
$$
In particular this is an **exact** four-position formula at $l=1$. The upper endpoint is also exact at one pivot for every $l$, with lower examples from the maximizing primary ring. The parameters themselves are unknown here. For $l>1$ and several pivots the comparison between different ternary precisions remains relevant.

The upper bound holds for the entire [finite incidence rule (1)–(2)](horizontal-incidences.md), with different rules at the tested pivots. On the cover with projected cell $s$ and central product $T\times P$ (ternary and remaining parts) use an ordinary test $A_s$ as in [conditional matching §1](horizontal-coupling.md). Then
$$
             \mathbb E_s\sup_{A_s}
                (\mathbb E_{u,v} A_s(f_s-c))_+=o(1)                 \tag{2}
$$
at fixed test complexity, for $[0,1]$ tests. This is the quadratic test family. The use of quartics indexed by a ternary sum **inside** the proof does not enlarge the tests in (2).

The proof uses the inputs of [ring product](horizontal-product-rings.md), [ring charts §3](ramsey/ring-charts.md) and [power box](ramsey/power-box.md). In particular the field three-direction input is [Ziegler v2, Theorem 1.1](https://arxiv.org/pdf/2612.23315v2#page=2), a preprint. The analytic regularity arguments below are conditional on that chain. The proof of (1) does not assume any numerical spectral estimate.

## 2. Supports and conditional smoothing

Fix the graph $J$ from [copies §2](horizontal-copies.md), with independence ratio $\sigma$, $n$ vertices, $e$ edges and $a_0=n+2e$ required positions. We prove (2) with $\sigma$ replacing $c$. If that fails there are a fixed $0<\eta<1$, a positive fraction of projected cells and an ordinary indicator $A$ at each such cell with
$$
                       \mathbb E A f>\sigma\mathbb E A+\eta .
$$
This uses level sets, which keep the same readings. Everything in §§2–3 is at one projected cell. The three ordinary axes are permuted up to signs between pivots and primary quadratics remain of that type. Let $q\ge1$ bound the number of types at each pivot. Choose
$$
       \rho=\eta/(100q),\qquad d=\eta/(10\cdot 2^q).
$$
Take $\beta$ of conditional matching at $d$ and fix $\xi>0$ with
$$
                     4e q^2\rho^{-4}\xi<n\rho\beta/8 .             \tag{3}
$$
All these choices precede the partitions.

At each pivot $d'$ take plus and minus partitions of bounded complexity approximating all component marks $f_t$, $t\in I_{d'}$, by their conditional means $M_t,N_t$ with residual norms at most $\xi$ in the respective box norms. This uses the inverse theorem by ordinary energy increment as in [horizontal product §4](horizontal-product.md). The matched plus readings are ordinary. The minus readings use the two input axes, the sum $w_{d'}$ and quadratics. Define
$$
        L_{d'}=\{t:M_t\ge\rho\},\qquad
        U_{d'}=1_{\{\exists t\in L_{d'}:\ N_t\ge\rho\}}.
$$
The mean lost from $f$ where $U_{d'}=0$ is at most $2q\rho$ by conditional expectation separately for each mark and each partition. With the ordinary readings fixed, $U_{d'}$ is a union of atoms on the extra sum. Expand it by the truth table as a sum of at most $B$ terms
$$
                  C(u,v)\,g(t_0,y),\qquad
                 (t_0,y)=((w_{d'})_T,(w_{d'})_P).                 \tag{4}
$$
Here $C$ is a product of three ordinary unary indicators and a quadratic value test. Fix $B$ also bounding the analogous ordinary expansion lengths for $A$ and all exact events for $L_{d'}$.

For each $t_0$ separately apply strong $U^5(P)$ approximation to the $g(t_0,\cdot)$ at this pivot. Take coarse and fine conditional means $g_0,g_1$ on nested lists of primary polynomials in $y$ of degree at most four, with
$$
 \mathbb E_{t_0}\|g_0-g_1\|_2^2\le\omega^2,\qquad
             \|g-g_1\|_{U^5(P)}\le\epsilon .                       \tag{5}
$$
The norms are at fixed $t_0$. Ordinary inversion at the primes of $D$ is from [phase descent](phase-descent.md). For an arbitrary decreasing positive function $\epsilon(k)$ of coarse list size, we can achieve $\epsilon=\epsilon(k)$ with a **uniform bound on $k$** for the whole family of $t_0$. Use the promotion procedure of [quartic sampling (2)](quartic-sampling.md) on the single energy which is the sum of the squared projection norms averaged over $t_0$, allowing a separate detecting list at each $t_0$. At each fine stage the fixed tolerance permits a bounded refinement at every $t_0$ separately. Promote the fine lists when the average energy gain exceeds $\omega^2$, at most $B/\omega^2$ times. Use a common bound on list lengths per stage and pad.

Write $U'_{d'}$ for the result of replacing all $g$ by $g_0$. Since at each $t_0$ the same coarse partition applies to the whole list, the disjoint-atom sum is still at most one. Also $U'_{d'}=0$ on $L_{d'}=\varnothing$.

For $\omega,\epsilon(k)$ sufficiently small, uniformly in $k$, replacing any one $U_{d'}$ in $\mathbb E A\prod_d U_d$ by $U'_{d'}$ costs at most $\rho$. Here and below a product indexed by $d$ ranges over the tested pivots. Indeed the $L^2$ term costs at most $B\omega$. Fix **both** ternary inputs for the other term and work in $P$. The ordinary axes and extra forms have the six linear parts of [horizontal product (5)](horizontal-product.md), with pairwise unit determinants in $P$. Every already smoothed extra is still one bounded unary on its own form at the fixed ternary inputs. Five differences after expanding the ordinary factors therefore cost at most $B^{j+1}\epsilon(k)$ for the target pivot. This estimate uses no coefficients of a polynomial on another extra. Take a decreasing tolerance function, or use a common upper bound on this cost at every stage.

Consequently
$$
   \mathbb E A\prod_d U'_d\ge\sigma\mathbb E A+\eta-j(2q+1)\rho .
$$
Hölder with measure $A$ gives some pivot with $G=(U'_d)^j$ satisfying
$$
                   \mathbb E A(G-\sigma)\ge 9\eta/10 .              \tag{6}
$$
This is where repeated sampling of **one** pivot replaces a product calculation involving coincident directions. No independence of the ternary sums was used.

## 3. An ordinary event for the whole power

Take a strong *plus-box* approximation of $G$ on the whole centre. Start its coarse partition with all the ordinary readings needed for $A,L_d$. Use the bounded ordinary factors given by plus-box inversion and projection energy as in [central cap §3](central-cap.md). For nested conditional expectations $G_0,G_1$ require
$$
        \|G_0-G_1\|_2<\rho\beta/32,\qquad
        \|G-G_1\|_{\Box,+}\le\theta(m),
$$
where $m$ bounds the coarse complexity. If $L(m)$ bounds the ordinary expansion length of any coarse indicator, take $\theta(m)L(m)^{a_0}<\rho\beta/32$. These complexity bounds can be chosen independently of $k$ in (5), since the input to this second approximation is a single $[0,1]$ function. This step uses no description of $G$ through its possibly very long polynomial lists.

By (6) the integral is unchanged with $G_0$. That function vanishes on the empty-list event. Thus for some fixed nonempty $L\subseteq I_d$ the ordinary indicator
$$
                  H=1_{\{L_d=L,\ G_0>\sigma+\rho\}}                \tag{7}
$$
has mean at least $d_{\rm min}=\eta/(10\cdot 2^q)$, the $d$ of §2. Indeed the contribution of the low values to (6) is at most $\rho$, and there are at most $2^q$ lists. Keep a positive fraction of cells with the same pivot, same $L$ and same bounds on both coarse lengths. The orientation change recodes projected cells bijectively.

For the conditional record of [graph matching](horizontal-coupling.md) take $H$ at all positions, the ordinary readings of (4) at vertices and all coarse polynomial values of (5) at vertices. In the environment the ternary sum at each vertex is fixed. Thus $U'_{d}$ at vertex $i$ is a common function $w_i(\Sigma)$ of the finite record and environment, in every copy. The output numbers $g_0$ need no discretization. Write $L_1(k)$ for an upper bound on the number of record values times the maximum number of terms in expanding a record atom, also times $B$. Here the number of terms refers to products of ordinary unary functions and polynomial constraints, with ternary inputs fixed. Take the uniform bound on the second approximation just obtained and the original $B$ to define this function. In particular it uses **only the coarse** $P$ length, never the fine one. The choices in (5) can now be specified without a dependence loop:
$$
 B\omega<\rho\beta/(64j),\quad
 L_1(k)\epsilon(k)<\rho\beta/(64j),\quad
 B^{j+1}\epsilon(k)<\rho/2
                \quad\text{for every }k .                          \tag{8}
$$

## 4. Vertex comparison

Run the two comparisons of [graph matching §§1–5](horizontal-coupling.md) at $\delta=\rho\beta/16$. Protect the powers of all original type residual norms, the two errors of (5) averaged over the ternary sum, and the two errors for $G$ in §3. These are bounded cell observables. For the $U^5(P)$ term protect the average of its 32nd power using independent increments in $P$ at a common ternary argument. This preserves the averaged norm upper bound by Hölder. For all these estimates the functions are the original restrictions, with no recomputation of any model. The extra sum in the current pivot is $u+v$ and its vertex input is $2w$ up to a translation in the restricted space, so its marginal is uniform.

Under the first law let $D_H$ denote the flag of all the $H$ readings as in the graph lemma. At a vertex $i$, denote the corresponding reading of $G$ by $G_i$. We have
$$
       \mathbb E_{\mu_1}D_H G_i\ge
             (\sigma+\rho)\mathbb E_{\mu_1}D_H-\rho\beta/16-o(1).   \tag{9}
$$
Indeed $G_0>\sigma+\rho$ under the flag at that vertex. The coarse-fine difference costs at most its $L^2$ bound by the true uniform vertex marginal. For the residual use [horizontal squares §5](horizontal-squares.md) after expanding the flag. The three directions kill the other unaries including the substituted symbol arguments, since the linear forms are unchanged, and remove all quadratics. They give the plus norm of the target up to translations and units. The cost is at most $L(m)^{a_0}\theta(m)+o(1)$. This proves (9).

In copy $h$ let $U_{ih}$ be $U_d$ at the true diagonal cell of vertex $i$. We claim
$$
      \mathbb E_{\rm env}\mathbb E_{\mu_h}
           \left|\mathbb E_{\mu_h}(U_{ih}\mid\Sigma_h)
                         - w_i(\Sigma_h)\right|
                  \le \rho\beta/(32j)+o(1).                        \tag{10}
$$
The inner laws here are conditional on the environment. The left side is the sum over all record atoms of the absolute integral of $U_d-U'_d$ on the atom, averaged over the environment. For $g_1-g_0$ use the triangle inequality **before** expanding the atoms, at total cost $B\omega+o(1)$ by uniformity of the vertex sum. For $g-g_1$ fix the environment and expand each record atom. Its extra tests are all polynomials of degree at most four in the remaining central variables. Their affine constants may vary with the vertex and the copy. In the variables $w_P,z_{k,P}$ of the pattern the target is $2w_P$ up to translation. Use a unit change in $w_P$ alone, then a unit change in $w_P$ with every $z_{k,P}$ changed by that same increment, then with their negatives. These kill every ordinary unary in the expansion or (4) at least once. Repeat the first change twice to remove all quartics. The cost per term is bounded by the conditional $U^5(P)$ norm at the actual ternary sum. On averaging it is at most $\epsilon(k)+o(1)$ since that sum is uniform in the ternary subgroup. Now (8) gives (10).

Apply the coupling of [copies §3](horizontal-copies.md) conditional on the environment. Write $\mathcal B$ for its common branch and let $D_H$ be evaluated on the first record. There $w_i^j=G_i$ and the records agree. With $V_i=\prod_h U_{ih}$, (9), (10) and the graph lemma's TV error give
$$
       \mathbb E\,1_{\mathcal B}D_H V_i
            \ge(\sigma+\rho)\mathbb E_{\mu_1}D_H
                                    -\rho\beta/4-o(1).              \tag{11}
$$
No loss here depends on the least nonzero probability of a record.

## 5. Edge cost and conclusion

Orient an edge $ik$ and use the copy $h$ specified on that edge. On the common branch with $D_H=1$ the four $H$ readings of its square in this copy are all one, and all four are on actual positions. In particular every type in $L$ has $M$ value at least $\rho$ at both matched positions. For $V_iV_k=1$ there are types $t,t'\in L$ with $N_t,N_{t'}$ at least $\rho$ on the respective crossed slots. The rule supplies a matched pair $a,b\in L$ for these two types in the required order. Choose one such pair for each ordered pair $t,t'$. Thus, discarding the other copies and using the unchanged $h$ marginal,
$$
  \mathbb E\,1_{\mathcal B}D_H V_i V_k
       \le \rho^{-4}\sum_{t,t'\in L}
                   \mathbb E_{\mu_h} M_a M_b N_t N_{t'}
       \le q^2\rho^{-4}(4\xi+o(1)).                                \tag{12}
$$
In the last inequality the notation includes the environment. For each fixed projected pattern the marginal after averaging the ternary and remaining inputs is the true square law on the restricted central spaces. Replace the four slots individually by the original component marks, at cost at most $\xi+o(1)$ each by the plus or minus estimate against the three bounded partners. The true term vanishes by graph matching §1. The substitution at other edges is never used in this estimate.

Pointwise $\sum_i V_i-\sum_{ik\in E(J)}V_iV_k\le n\sigma$ by deletion of one endpoint of each occupied edge. Multiply by $1_{\mathcal B}D_H$, integrate and bound its mean above by $\mathbb E_{\mu_1} D_H$. Equations (3), (11) and (12) imply
$$
          n\rho\beta\le n\rho\mathbb E_{\mu_1}D_H
                 \le n\rho\beta(1/4+1/8)+o(1),
$$
which is impossible. This proves the claimed relative bound at $\sigma$, hence at $c$ by choosing a graph with ratio arbitrarily close from above or smaller.

As in [ring product §4](horizontal-product-rings.md), first restrict steps on the abelian part away from $3D$ to the identity via the four-slot comparison, then pull the remaining Sylow groups back to their alternating covers. This proves the upper bound in (1), including (2) with the abelian pair frozen. The lower examples are the exponent-three coincident walks of [common third §2](horizontal-common-third.md) and the separate nonternary examples of ring product §2. For the latter one takes independent translates, each preserving its own pivot. The maximum in (1) follows.

For each fixed $j$, the upper bound $c$ also applies to the actual-area version of the partial Latin charts of [horizontal incidences §§3–4](horizontal-incidences.md), under the same one diffuse projection and comparable-order assumptions. Its proof uses only the finite rule and the relative estimate against products of three original axis weights, which are ordinary tests after binning. For ordinary marks the proof of [horizontal factorization §1](horizontal-factorization.md) gives the crossed bound $2(c-\mathbb E f)+o(1)$ at each pivot. This uses only quadratic tests. In particular at $l=1$ four-position near-extremizers also have vanishing two-position counts. The slice consequences in [mixed pivots §6](ramsey/mixed-pivots.md) then apply when the two terms in the maximum are distinct and $j\ge2$.

The proof establishes no comparison between $\lambda_{3,l}$ and $\lambda_{3,1}$ in the decreasing direction. Nor does it extract any of the charts from an arbitrary dense partial Latin table.

## 6. Review and checks

[Independent local review](ramsey/mixed-four.md) gives another proof of the second regularization by taking powers within disjoint ordinary atoms and using ordinary $U^3$ regularity on the remaining whole sum. That review also gives the endpoint reduction to the pure ternary problem when $\lambda_{3,l}>b^j$ and $j\ge2$. The new proof here does not depend on a mixed directional inverse theorem.

[Finite checker](code/check_codex_horizontal_coupling.py) passed 2,400 rational couplings, including 1,331 with a record absent in some law. It tested 3,600 true labelled edges over the paired moduli $(3,5),(9,25),(27,35)$, with 7,200 intentional mismatches and corrected symbol arguments on the other copies. The conditional rank computation on three generators over $\mathbb F_3$ included 703 supported profiles and 303,264 full-rank samples. Of 1,280 Hölder comparisons using a common ternary argument, 1,261 violated the alternative bound by the product of means. These tests are arithmetic only. They do not prove the restriction, inverse or limiting arguments.

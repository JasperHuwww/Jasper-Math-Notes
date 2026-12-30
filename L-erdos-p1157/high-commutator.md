# Arbitrary positive density with diverging commutator ranks

[PROOF mod LIT and the local box and sampling proofs, provisional hand proof. Independent review requested.] This gives a sufficient criterion for cubic counts with no density threshold other than positivity. The new comparison is on the **pair** of crossed unaries at a square. See [cubic descent](cubic-descent.md) and [cubic restriction](cubic-restriction.md) for two inputs. The analytic chain still includes the local [power box](ramsey/power-box.md) reduction and the [three-direction preprint, Theorem 1.1](https://arxiv.org/pdf/2612.23315v2#page=2).

## 1. Criterion

Let $G$ range over finite groups of class at most two with $\exp G'\mid m$ for a fixed odd $m>1$. Put
$$
     R(G)=\min_{\substack{\chi\in\widehat {G'}\\\chi\ne1}}
      [G:\{x:\ \chi([x,y])=1\ \text{for all }y\in G\}],
$$
with empty minimum infinite. Suppose $R(G)\to\infty$. At **one prescribed pivot**, any fixed positive density of marks forces a positive normalized four-position count. This holds for the full [finite incidence rule](horizontal-incidences.md), with arbitrary fixed type bound. Equivalently a sequence with vanishing counts has mean tending to zero. The group exponent and the number of characters can grow without restriction. For $G'$ elementary at $p$ the hypothesis says that the least rank of a nonzero scalar commutator form tends to infinity.

As usual it suffices to work on the abelian-by-central cover with projected finite abelian group $V$ supported on primes dividing $m$, central group $Z=G'$, law
$$
       (i,u)(k,v)=(i+k,u+v+B(i,k))
$$
and alternating biadditive $B$. Remove any other abelian factors by the step comparison in [ring charts §3](ramsey/ring-charts.md). The half-commutator choice of $B$ has the same minimum index, since taking halves permutes the characters, and adding a radical changes no index. The three ordinary central readings are $u,v,u-v-B(i,k)$. The extra sum is $w=u+v$.

## 2. A twisted product of two residuals

Write $s=(i,k)$ for a projected cell. For an independent uniform projected step $h$ put $s'=(i+h,k-h)$. These are the projected crossed positions in a square. The second sum is $w+\Delta$ if the first is $w$, where
$$
        \Delta=B(i-k,h)=\tfrac12 B(r,r'),\qquad
                   r=i-k,\quad r'=i-k+2h .
$$
Indeed use the central step on the row and its inverse on the column. The three variables $i+k,r,r'$ are independent uniform since two is a unit.

Let $|g_s|,|b_s|\le1$ be arbitrary functions on the centre, allowed to vanish on missing cells. If $\|g_s\|_{U^4(Z)}\le\epsilon$ at every cell, then
$$
  \mathbb E_{s,h}
     \|g_s(\cdot)b_{s'}(\cdot+\Delta)\|_{U^3(Z)}^8
                          \le \epsilon^8+R(G)^{-1/2}.              \tag{1}
$$
This holds also with the ends reversed. In fact fix $i+k$ and three central increments $t$. Write $D_t g$ for the eight-term multiplicative derivative. The average over $r,r',w$ is a bilinear pairing of $D_t g$ and $D_t b$ by the horizontal walk. At a nontrivial central character $\chi$ the normalized matrix is $\chi(B(r,r')/2)$. Its product with its adjoint has kernel $1_{\{r-r''\in\operatorname{rad}(\chi B/2)\}}$ by orthogonality. Thus its operator norm is at most $R(G)^{-1/2}$. The sum over all nontrivial modes costs at most this same bound by Parseval and Cauchy. The trivial mode contributes at most $\mathbb E_{r,t}|\mathbb E_w D_t g_s(w)|$ after averaging. Its square is at most $\mathbb E_r\|g_s\|_{U^4}^{16}\le\epsilon^{16}$ by adding one independent increment. This proves (1).

## 3. Fixed tolerances for a bounded list

We make explicit a consequence of [cubic restriction §4](cubic-restriction.md). For fixed $m,d>0$ (with $m$ the odd modulus) take its lower bound $\beta=\beta(m,d)>0$. Given a fixed positive active fraction lower bound, a complexity bound on the cubic indicators $H$ and on the number and arity of all listed objects, and a requested accuracy $\nu>0$, there is $\kappa>0$ such that if

* the mean of every true nonnegative count over projected squares is below $\kappa$, and
* the mean of each additional $U^3$ eighth power over projected squares is below $\kappa$,

then there is a projected square of active positions and a central restriction with $H$ probability at least $\beta$, each true conditional count at most $\nu$, each additional restricted norm at most $\nu$, and errors at most $\nu$ on the prescribed bounded cell means. Functions at inactive positions may be extended by zero as needed. Indeed otherwise take the two input errors tending to zero and apply that lemma. The box dimensions in the proof there grow even for a bounded projected group, since the maps from formal indices need not be injective. This compactness assertion makes no uniformity claim as the complexity bound grows.

## 4. The order of approximation

Suppose to the contrary that the covered marks $f=\sum_{t=1}^q f_t\le1$ have vanishing finite-rule counts and mean at least $\delta>0$. At a fraction at least $\delta/2$ of the projected cells the central mean is at least $\delta/2$. Put
$$
     \rho=\delta/(100q),\qquad d=\delta/(10\cdot 2^q),
                 \qquad \beta=\beta(m,d).
$$
Take $\xi>0$ so small that $8q^2\rho^{-4}\xi<\rho^2\beta/8$.

At each of the high cells take common plus and minus partitions for the type marks separately, with means $M_t,N_t$ and all box residual norms at most $\xi$ as in [mixed positions §2](horizontal-mixed.md). Write
$$
          L=\{t:M_t\ge\rho\},\qquad
          U=1_{\{\exists t\in L:\ N_t\ge\rho\}} .
$$
The lost mass is at most $2q\rho$. The expansion
$$
                            U=\sum_{\alpha=1}^B C_\alpha g_\alpha(w)
                                                                    \tag{2}
$$
uses only a bounded number $B$ of terms, padded as necessary, with $C_\alpha$ a product of unaries on the three ordinary forms and a quadratic value test. At given ordinary readings the accepted extra atoms are disjoint. Also let $B$ bound the expansion length of each indicator of an exact value of $L$. These choices are uniform, depending on the fixed parameters already chosen.

Approximate all $g_\alpha$ at the cell on joint nested cubic factors, with conditional means $g_{\alpha,0},g_{\alpha,1}$ and
$$
 \|g_{\alpha,0}-g_{\alpha,1}\|_2\le\omega,\qquad
 \|g_\alpha-g_{\alpha,1}\|_{U^4}\le\epsilon(k).                      \tag{3}
$$
Here $k\ge1$ bounds the length of the **coarse** polynomial list. For any prescribed positive tolerance function $\epsilon(k)$, these bounds hold with a uniform finite maximum on $k$ by [cubic descent](cubic-descent.md) and projection energy. Refine at the given tolerance, promoting the fine list only when energy gains more than $\omega^2$. The new readings have bounded alphabets. Take $\omega$ with $4B\omega<\rho^2\beta/8$. Let $U'$ replace each $g_\alpha$ by $g_{\alpha,0}$ in (2), and $U''$ use $g_{\alpha,1}$. These are in $[0,1]$ and zero on an empty list.

For $\epsilon(k)$ sufficiently small in terms of $B,\delta$, the mean of $U'$ is at least $\delta/3$. Indeed each $U^4$ residual costs at most $\epsilon(k)$ in the single-cell mean by using four differences killing the ordinary forms and all quadratics. The change between coarse and fine costs at most $B\omega$. Thus there is a nonempty list $L_0$ such that the indicator
$$
                  H=1_{\{L=L_0,\ U'\ge\rho\}}                       \tag{4}
$$
has central mean at least $d$. It uses only ordinary unary colours and bounded primary cubic readings. Its complexity is bounded in terms of $B,k,m,q$ and the earlier partitions. In particular no fine list length enters.

## 5. Selecting one square

The additional functions at a projected square for §3 are the following $2B^2$ products at its two crossed ends, using $r_\alpha=g_\alpha-g_{\alpha,1}$ and suppressing cell subscripts on the right:
$$
     r_\alpha(w)\,g'_\gamma(w+\Delta),\qquad
           g_{\alpha,1}(w)\,r'_\gamma(w+\Delta).                    \tag{5}
$$
A prime denotes the second cell. Use zero outside the selected cells. Formula (1) applies to either orientation. The cell protections are the eighth powers of the original plus and minus residual norms and the squared errors between coarse and fine in (3). These have a fixed number and arity, independent of fine complexity.

Choose a fixed $\nu>0$ small enough that
$$
  (\xi^8+\nu)^{1/8}\le 3\xi/2,\qquad \nu\le\xi,\qquad
  2B\sqrt{\omega^2+\nu}+2B^4\nu <\rho^2\beta/2 .
$$
For each possible integer $k$ call §3 with accuracy $\nu$, active fraction lower bound $\delta 2^{-k}/(4\cdot 2^q)$, the complexity bound for (4) at that $k$ and the stated lists. Choose $\epsilon(k)$ so small that $\epsilon(k)^8<\kappa(k)/2$ in addition to the single-cell requirement. This specifies the whole tolerance function before (3) is run.

By summing the geometric lower bounds there is a choice of $k,L_0$ retaining at least the indicated active fraction. Pass to a subsequence with the same $k,L_0$, possible since the regularity procedure has a finite bound. For (1) extend the $g$ lists by zero outside these cells, using this particular $k$. The mean eighth powers from (5) now meet §3 since $R(G)\to\infty$. The true counts meet it by assumption. Select the square and restricted central space of that section. Write $\mathbb E_*$ for its true central square law. In particular every slot has uniform marginal on its current domain. All original functions in what follows are restricted, with no change in their definitions. The shifts $\Delta$ in (5) are the true ones, lying in the new central subgroup by the chart containment.

## 6. The comparison at this square

Use the flag $D_L$ that **only** the four lists $L$ equal $L_0$. Write $i,j$ for the crossed positions. If $D_L U_i U_j=1$, choose the two types in $L_0$ with minus means at least $\rho$ and then the two permitted matched types in $L_0$ by the rule. The matched means are at least $\rho$. Sum over the at most $q^2$ ordered choices of crossed types. Replacing the two matched $M$ and the two crossed $N$ individually by true type marks in each branch, using the protected box norms against arbitrary partners, gives
$$
           \mathbb E_*D_L U_i U_j
                     \le q^2\rho^{-4}(\nu+6\xi)<\rho^2\beta/8 .     \tag{6}
$$

Now replace the two $U$ by $U''$ one at a time. In the first difference (2) gives the first products of (5), and in the second it gives the second products. At the two crossed positions $L=L_0$ can be incorporated by using expansions (2) **for this particular list**, or by keeping the indicators there also. With the latter convention the total number of terms is at most $2B^6$ instead of $2B^4$. To use $2B^4$ choose (2) from the full common ordinary truth table, including the readings determining $L$. Each term already enforces a particular $L$, so just discard the others at the crossed positions. The two matched list indicators cost $B^2$ together.

All remaining factors are ordinary unaries and quadratic value constraints. In the variables $w_*,z_i,z_j$ of [horizontal squares §4](horizontal-squares.md) the product in (5) is a unary of $2w_*$ up to translation. The other forms are $w_*\pm z_i,w_*\pm z_j,2z_i,2z_j,z_i+z_j$. A unit change in $w_*$ alone and unit changes in $w_*$ with both $z$ variables following it or both following its negative kill all other forms. Three differences remove all quadratics. Translation and doubling preserve $U^3$. Each term therefore costs at most $\nu$ by (5) and §3. Here the cubic flag in (4) has **not** been imposed. Imposing it during this comparison would require a stronger norm.

The final change to $U'$ costs at most $2B\sqrt{\omega^2+\nu}$ by uniform marginal and boundedness. Thus
$$
        \mathbb E_*D_L U'_i U'_j < (1/8+1/2)\rho^2\beta .
$$
But whenever the four $H$ events hold, $D_L=1$ and both $U'$ values are at least $\rho$. The probability of this event is at least $\beta$ by selection. This contradiction proves §1.

## 7. Transfer and examples

By [horizontal incidences §§3–4](horizontal-incidences.md), in any partial Latin table with parts of size at most $N$, a subcollection of $\Omega(N^2)$ triples with group coordinates satisfying $ABC=1$ in a group from §1 of size $O(N)$ forces $\Omega(N^3)$ actual matched rectangles at a prescribed pivot, provided just one part satisfies the diffuse incidence condition there. Indeed use the truncation and representative choice, now using the vanishing conclusion at every fixed type bound. No weighted conclusion beyond positivity is needed. The identity steps contribute only $O(N^2)$. These give four distinct triples on at most seven points with bounded multiplicity. This applies also when $o(N^2)$ errors to the group equation are discarded.

For example take $V=\mathbb F_q^{2d}$ over extensions of a fixed odd prime field and $Z=\mathbb F_q$ additive, with the usual nondegenerate $\mathbb F_q$-alternating form. Every nontrivial scalar character sees radical zero since every nonzero vector pairs onto the field. Thus $R(G)=q^{2d}$, with either parameter allowed to grow. More generally the same criterion applies to any alternating space where every nonzero vector pairs onto $Z$, and to perturbations or subspaces in which the minimum index still diverges. No form classification is needed. The standard example has additional abelian decompositions. The argument does not require them.

On the free horizontal models there are many bounded-rank scalar forms. This theorem therefore does not imply the vanishing of the universal horizontal parameters. It gives a necessary bounded-index scalar direction in any dense counterexample under the stated group chart assumptions.

## 8. Bounded counts at each fixed index

The conclusion of §1, including §7, holds with the weaker hypothesis
$$
       \forall L<\infty\qquad
       \sup_G\#\{\chi\in\widehat {G'}:
                      [G:\operatorname{rad}(\chi)]\le L\}
                                      = N(L)<\infty.               \tag{7}
$$
Include the trivial character. Here the supremum is along the proposed sequence. In fact a fixed character satisfies
$$
 \mathbb E_t|\widehat {D_t g_s}(\chi)|^2
       =\mathbb E_y\chi(y)\,\|g_s(\cdot)\overline{g_s(\cdot+y)}\|_{U^3}^8
       \le \|g_s\|_{U^4}^{16},                                    \tag{8}
$$
using $\widehat f(\chi)=\mathbb E_x f(x)\overline{\chi(x)}$. Expand the square and average over the three increments $t$ before taking absolute values. Nonnegativity of the inner cube mean is essential. Thus the contribution per retained character in §2 costs at most $\epsilon^8$, even with a horizontal phase of modulus one. Applying the operator norm bound to the remaining characters yields
$$
      \mathbb E_{s,h}\|g_s(\cdot)b_{s'}(\cdot+\Delta)\|_{U^3}^8
                 \le N(L)\epsilon^8+L^{-1/2}.                     \tag{9}
$$
At each $k$ of §5 first choose $L=L(k)$ so the second term is below $\kappa(k)/3$. Then choose $\epsilon(k)$ so the first term is also below $\kappa(k)/3$. This is allowed because (7) holds for each fixed $L$ and the tolerance function is specified before running regularity. All other arguments are unchanged.

For example, one can take products of increasing numbers of extraspecial groups with symplectic dimensions $2,4,6,\ldots,2n$ over the same fixed odd field. Every scalar character involving the $i$th component has radical index at least the field size to the power $2i$. Thus (7) holds while the minimum nontrivial index remains bounded. The count conclusion for these examples can also be obtained by earlier product arguments.

In the opposite direction any positive-density vanishing sequence must have unboundedly many bounded-index scalar forms at some fixed index after passing to a subsequence. One can apply this to every subsequence. We do not infer a single index that works eventually on the entire sequence without further hypotheses.

## 9. Checks and dependencies

[Local checker](code/check_codex_cubic_rank.py) passed 2,000 cubic integrations on ternary modules through modulus 81 with 1,649 wrong-precision failures, 120 derivative mode identities in (8) with 100 strict cases, 881 character Gram rows and 1,200 twisted sum identities. The three cube directions killed the quadratic weight in 2,000 tests. The cubic negative control survived 1,151 times. Neither the sampling theorem nor any uniform regularity assertion follows from these checks.

The high-rank comparison (1) and the bounded-mode extension (8)–(9) are independent of inverse theorems. The passage to four actual marks needs [cubic restriction](cubic-restriction.md), [cubic descent](cubic-descent.md), [power box](ramsey/power-box.md) and their cited inputs. The pair-sampling argument in cubic restriction §3 is specific to the indicated degree order.

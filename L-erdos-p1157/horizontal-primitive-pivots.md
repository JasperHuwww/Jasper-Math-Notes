# Primitive steps for several pivots with unrestricted ambient exponent

[PROOF mod LIT, provisional.] Motivated by the one-pivot transfer of [integer charts](ramsey/integer-charts.md). We give a separate short argument for all crossed-pair thresholds and for the local obstruction to four-cell marks. The latter uses the box inverse on the central space only. The final strict gap for unrestricted marks uses the one-pivot relative theorem of integer charts in addition.

## 1. Scope

Fix an odd prime $p$. Allow **all** finite groups of class at most two with derived subgroup of exponent dividing $p$. Write $\lambda=\lambda_p^\infty$. Use $\Gamma_j,\Delta_j$ as in [horizontal pivots §1](horizontal-pivots.md), taking the suprema instead over this larger class. We obtain the same table (1) there, including the strict alternative for $\Delta_j$ if $p>3$, $j\ge2$ and $\lambda>0$. The equality for $\Gamma_j$ and the local obstruction in §4 below do not need the integer chart iteration. At three the lower examples still come from groups of exponent three. We do **not** assert that the three walks coincide on all the larger groups.

Use the cover $V\times Z$ with $V$ any finite abelian group, $Z$ an elementary abelian $p$-group and alternating biadditive $B:V\times V\to Z$. This includes the prime-to-$p$ part in the projected group. Indeed on a class-two group of the indicated kind $x+y=xy[x,y]^{-1/2}$ gives an abelian group, since the central commutator is biadditive and the half power makes sense inside $G'$. With $V$ this group, $Z=G'$, $B(x,y)=[x,y]^{1/2}$, the map $(x,u)\mapsto x+u$ is a surjective homomorphism, as in integer charts §9. All means and averages pull back. On this cover take the usual group inputs and denote their projected cell by $s=(i,j)$, their central sum by $w$. At a crossed step with projected difference $d$,
$$
            (i,j,w)\longmapsto(i+d,j-d,w+B(i-j,d)).                  \tag{1}
$$
This formula involves no division by two in $V$. At the central level each endpoint has an independent uniform lift given its sum, as in horizontal pivots §3.

## 2. A local crossed-pair bound with off-diagonal restrictions

Fix $\epsilon>0$ and a codimension bound $b$. There exists $\kappa>0$ depending only on $p,\epsilon,b$ with the following property. At a positive fraction $S\subset V^2$ of projected cells take sets $E_s\subseteq Z$, each having density at least $\lambda+\epsilon$ in some coset of a subspace $K_s$ of codimension at most $b$. All data may vary with the cell. For independent uniform $i,j,d$ there is positive probability that
$$
 \begin{split}
 &(i,j),\ (i+d,j-d),\ (i+d,j),\ (i,j-d)\ \in S,\\
 &\mathbb E_w 1_{E_{i,j}}(w)\,1_{E_{i+d,j-d}}(w+B(i-j,d))\ge\kappa .
 \end{split}                                                       \tag{2}
$$
The positive probability bound can depend on the density of $S$. **The threshold $\kappa$ does not.** No lower bound is imposed on the order or rank of $V$.

Take the whole finite graph $J=\mathcal H_k$ with $\lambda_k<\lambda+\epsilon/2$, and write its vertices as $(r_l,b_l)$, the latter coordinate an exterior bivector. Let $n_0=|J|$, $e=|E(J)|$, $D=p^{b n_0}$. Take
$$
                   \kappa=\frac{n_0\epsilon}{8eD}.
$$
If the input assumption is possible then $\lambda+\epsilon\le1$ and $k$ can be taken large enough for $e>0$. As in horizontal pivots §3, freeze a fixed list of $M$ central shifts $t_\nu$ such that a positive fraction of triples $(i,j,w)$ are accepted. Require $s\in S$, $w$ in its designated coset, all $t_\nu\in K_s$, and the empirical average of $1_{E_s}(w+y+t_\nu)$ over $\nu$ to approximate the coset mean with $L^1(y\in K_s)$ error at most $\epsilon/(4D)$. Uniform sampling has conditional expected error at most $1/\sqrt M$ given membership of all shifts, whose probability is at least $p^{-bM}$. Each accepted cell still accepts the whole designated coset.

Write $V=V_p\oplus U$ for its primary decomposition at $p$, so $B$ vanishes with either input in $U$. Choose a homomorphism $L:\mathbb Z^k\to V_p$ by independent uniform images $h_a$ of the standard basis vectors. For integer representatives $\widetilde r_l$ put
$$
        d_l=L\widetilde r_l+v_l,\qquad v_l\in U
$$
with all $v_l$ uniform independent. Form $e_l$ by applying to $b_l$ the alternating map on $\mathbb F_p^k$ with entries $B(h_a,h_b)$. This is well defined since multiplication by $p$ in either argument kills $B$. For every edge $ll'$,
$$
               e_{l'}-e_l=B(d_l,d_{l'}).
$$
Independently choose uniform $i,j,w$. Use projected slots $(i+d_l,j-d_{l'})$ for all ordered pairs of vertices, including diagonal slots. Require them all to be accepted at the same $w$. Additionally require, at each such slot $s'=(i',j')$,
$$
     B(i'-j',h_a),\ B(h_a,h_b)\ \in K_{s'}\qquad\text{for all }a,b. \tag{3}
$$
These events hold jointly with positive probability depending only on the fixed parameters and the density of $S$. Indeed for fixed $w$ with positive accepted density and auxiliary inputs $u_1,\ldots,u_k\in V_p$ record the bounded code of
$$
        \psi_s B(i-j,u_a),\qquad \psi_s B(u_a,u_b)
$$
where $\ker\psi_s=K_s$, using at most $b$ linear forms. One code has positive density on $V^2\times V_p^k$. Use the abelian homomorphism counting input [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) on that set. All shifts $(d_l,-d_{l'},(\delta_a h_a)_a)$ with $\delta_a\in\{0,1\}$ are homomorphisms of the common parameters $(h_a,v_l)$. At every fixed slot take single and double differences in the auxiliary coordinates. Alternation gives the repeated-index case. This proves (3). A positive fraction of $w$ have the required density by averaging.

Give vertex $l$ the central sum
$$
                w_l=w+B(i-j,d_l)+2e_l .
$$
By (3) it is still in the designated coset, since at the diagonal slot $i'-j'=i-j+2d_l$. At each edge the difference is
$$
     w_{l'}-w_l=B(i-j+2d_l,d_{l'}-d_l)
$$
as in (1). Add to all sums the same $t_\nu+y$ for uniform $\nu$ and $y$ uniform in the intersection of the vertex kernels. The expected number of accepted membership tests $1_{E_s}$ is at least $n_0(\lambda+3\epsilon/4)$, so the expected number of edges having both ends in their sets is at least $n_0\epsilon/4$. The translation law is dominated by $D$ times uniform on $Z$. Thus at least one edge passes (2), even at twice the stated threshold.

Before conditioning, each fixed ordered edge gives uniform independent projected starts and step. Indeed the two starts have the free translations $i,j$, and the difference $d_{l'}-d_l$ has a unit coefficient modulo $p$ on $V_p$ since the adjacent rows differ modulo $p$. Its $U$ component is an independent uniform difference. Dropping the conditioning and taking a union bound over the finite edge list gives the claimed positive probability in (2). In particular there is no need for the difference of the chosen integer representatives to be primitive at any prime other than $p$.

## 3. Consequences for two or three pivots

At any projected cell in a chart of §1, denote the density by $\rho_s$ and write $a_{d,s}$ for the conditional mean of the mark given the central sum at pivot $d$. The projected changes of chart are invertible on $V^2$ even at the other primes, since they just cycle the projected coordinates of $ABC=1$. The **central** direction formulas (5) of horizontal pivots hold with the same offsets.

For $p>3$, $j\le3$, and fixed $\eta>0$, put $\tau=\epsilon=\min(\eta/20,1/20)$. Whenever $\rho_s>\lambda^j+\eta$, at least one of the tested pivots has
$$
       E_{d,s}=\{w:a_{d,s}(w)>\tau\}
$$
of density at least $\lambda+\epsilon$ on some coset of codimension at most $\lceil\epsilon^{-2}\rceil$. Indeed if not, on the whole space each support has density at most $\lambda+\epsilon$. Their intersection costs at most $(\lambda+\epsilon)^j+\epsilon$ by the large-coefficient argument of horizontal pivots §4, using pairwise independence and for $j=3$ truncating one indicator at Fourier threshold $\epsilon$. In this case necessarily $\lambda+\epsilon<1$ whenever the density hypothesis is feasible: for $0\le\lambda\le1$ one has $1-\lambda^j\le j(1-\lambda)$. Adding $j\tau$ still contradicts the assumed density. At three use just one pivot and the threshold $\lambda+\eta$.

Thus if there is a positive fraction of such cells, select a single pivot on a positive fraction $S$ of them. At that pivot §2 gives a positive fraction of projected squares with all four positions in $S$ and conditional crossed mark product of mean at least
$$
                        c=\tau^2\kappa>0 .                           \tag{4}
$$
Indeed the two sum fibres have independent uniform lifts under the conditional step. Here $c$ depends only on $p,\eta$, independent of the original positive fraction. This proves $\Gamma_j\le\lambda^j$ for $p>3$ and $\Gamma_j\le\lambda$ for $p=3$. The lower examples from horizontal pivots §2 lie in this larger class. The same upper proofs give vanishing mean positive excess above these thresholds at individual projected cells.

## 4. Local holes and a strict four-cell gap

If the four-mark counts vanish at the $j$ pivots, then [horizontal pivots (6)](horizontal-pivots.md) holds on this general cover with the same quantifiers for $p>3$ and $j\ge2$. Indeed set $a=c/4$ with (4). For prescribed $0<\delta<1$ form on each cell and at each tested pivot the plus-box approximant with residual norm below $c\delta^2/8$, as in horizontal pivots §6. This uses the inverse-theorem input [central cap §3](central-cap.md). If a positive fraction of high cells violate the desired conclusion, then each approximant is below $\delta$ on less than fraction $a$ of its central cell. Use just these cells in §3. Every square supplied by (4) has both matched projected slots among them, as well as both crossed slots. The true conditional four-mark count on this square is at least
$$
             \delta^2(c-2a)-2(c\delta^2/8)>0
$$
by matched-slot replacement. Its positive projected probability contradicts the hypothesis. This also supplies an alternative to the projected subboard localization on exponent-$p$ groups.

For the remaining assertions about $\Delta_j$ use the relative one-pivot input [integer charts (2)](ramsey/integer-charts.md) on the Sylow $p$-group cover. There one has (8) of horizontal pivots by the same complementary test on each hole. For the ambient group take its direct product decomposition into the Sylow $p$-group and an abelian factor. Replace the step in the abelian factor by identity at each pivot by the comparison of [integer charts §9](ramsey/integer-charts.md). Conditioning on the projected cell in the abelian factor now gives the same set of slices for all three pivots, up to a bijective change of the two indices. If the total density exceeds the asserted bound by a fixed margin, a positive fraction of slices exceed it by half that margin. Choose a slice where the sum of all the tested normalized counts vanishes along the sequence. Its order must grow by the identity-step lower bound and Jensen. This contradicts the Sylow conclusion. At three the sharp lower example still has exponent three. This proves (1) of horizontal pivots for the larger class, conditional in the four-cell upper direction on the cited analytic inputs and the integer chart proof.

## 5. Checks on the integer chart argument

The following points were checked by hand in [integer charts §§3–6](ramsey/integer-charts.md).

* After selecting the formal initial grid, one only needs uniform central parameters on each primitive *formal* square. Repeated images in the group do not affect that maximum estimate. A fixed codimension cut costs at most $p^{3L}$, and the next output dimension must be fixed before paying this loss.
* At a fixed new cell, the four auxiliary matrices in §4 can be changed independently of the two formal inputs. Each nonempty subset sum can therefore be increased by the proposed direction while keeping its code value, by changing one member of that subset. The fourth mixed difference on the degree-at-most-three derivative recovers the missing empty subset. Polarization is over the elementary central group, even when the projected inputs have higher exponent.
* The position alphabet in §5 must be a **pair** of words. The off-diagonal positions use independent entries from the variable block at a fixed pair of slots. One good line suffices per choice of the random parameters because the estimate is averaged over all lines. No line needs to work for every parameter.
* In the label part of §6 the difference vectors have the indicated matching sign. If $v=R_j^*-R_i^*=C_i^*-C_j^*$ and $\Delta L v=-cJ_0$, the second occurrence moves by $(cI-cJ_0,cJ_0-cJ_0)$. For the row argument, the single-coordinate affine functional furnished by an integer adjugate takes the designated value $c$ and all other values zero **over the integers**, so no lifted modular equality between different formal partner cells is needed. The successful parameter alphabet has fixed width before the dimension grows.

These checks do not certify the underlying inverse theorem or the full iteration. The all-pairs argument in §2 of the present note requires neither partner freezing nor independence of incident differences.

## 6. A local hole by a single conditional average, without an inverse theorem

The following version of §4 has a different test class. It needs no box inverse or integer chart argument. Fix a projected square from (4). Write $A_1,A_2$ for the central states of the matched positions and $C_1,C_2$ for the other two. Write $f_i$ on the two matched positions and $F$ for the product of the two marks at $C_1,C_2$. Thus $\mathbb EF\ge c$ and $0\le F\le1$. Each $A_i$ has the uniform law on its own central cell. Suppose the conditional four-cell count is below $\delta^2c^3/64$, where $0<\delta<1$.

At one of these two matched cells there is a set of uniform mass at least $c/4$ and mark density at most $\delta$, of the form
$$
          \left\{A_i:\ \mathbb E[g(A_{3-i})F\mid A_i]\ge t\right\},
                   \qquad t\ge\delta c^2/16,\quad 0\le g\le1 .        \tag{5}
$$
In fact let $U=\{A_1:\mathbb E[f_2(A_2)F\mid A_1]\ge\delta c^2/16\}$. If $\Pr(U)\ge c/4$, the mean of $f_1$ on $U$ is at most
$$
            \frac{\delta^2c^3/64}{(\delta c^2/16)(c/4)}=\delta .
$$
Otherwise define $V=\{A_2:\mathbb E[1_{U^c}F\mid A_2]\ge c/4\}$. The conditional expectation has mean at least $c/2$, so $\Pr(V)\ge c/4$, and $\mathbb E f_2 1_V\le(\delta c^2/16)/(c/4)=\delta c/4$ by the choice of $U$. This gives the desired bound on $V$ and proves (5).

Consequently except for a vanishing fraction of projected cells, every cell above the threshold in §3 has a hole (5) at some tested pivot. Otherwise start §3 with a positive fraction of exceptions. Both matched slots of each resulting square are in that fraction, and a positive fraction of projected squares pass (4), contradicting the vanishing count. The other functions in (5) may depend on the tested cell. The set $V$ uses the test $g=1_{U^c}$, which need not equal a mark. This observation does not give bounded unary or polynomial complexity of (5). That separate conclusion in §4 retains its stated dependencies.

## 7. Local arithmetic

[Checker](code/check_codex_primitive_pivots.py). On projected coordinate moduli $(p^2,p^3,q)$ with $(p,q)=(3,2),(5,6),(7,10)$, 45,000 sampled edge computations agreed with the two endpoint and central equations. Omitting the factor two failed 24,660 times. The scalar difference law passed all 12 nonzero-residue tests on the indicated first and last moduli. A separate exact zero-count check on relations of size three by three exercised the first hole choice 7,177 times and the second 5,768 times. These check arithmetic only.

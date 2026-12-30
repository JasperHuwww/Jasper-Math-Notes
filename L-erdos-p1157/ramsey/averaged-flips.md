# Averaging the marked matchings before taking a norm

[PROOF, provisional hand proof for priority review] The dimension-free averaged identities in §1 and the unnormalized trace estimate in §2 complement [matrix flips §§1–3](../matrix-flips.md). They give an absolute power bound in terms of the shadow and flip errors on **all finite group tables**, without a degree bound on the derived subgroup. The trace argument uses the transported three-factor kernel from that note. The large-degree argument does not require transporting it.

## 1. Averaged orthogonality in arbitrary dimension

Use a partial marked Latin table with parts $X,Y,Z$ of size $n$. Let $F(x,y),G(x,s),H(y,s)$ denote the three marked shadows and $f=2F-1$. Write $P_s$ for the partial matching from rows to columns at $s$. All base-space averages have the full uniform denominators. A kernel from $Y$ to $X$ acts with factor $1/n$ in its sum. A matching operator acts by substitution, with **no** such factor.

Let $T_{xy}$ be unitaries between two common complex fibres of the same dimension $r$. Write $T$ for their kernel, $D_{xy}=f(x,y)T_{xy}$, $R_{xy}=F(x,y)T_{xy}$, so $2R=T+D$. At a fixed $s$ write $T_i=T_{i,P_s i}$ for active rows $i$. Use the following three errors:
$$
\begin{aligned}
 \alpha &=\max(\|G-1/2\|_{\rm op},\|H-1/2\|_{\rm op}),\\
 \beta &=\mathbb E_{s,i,j}G(i,s)G(j,s)
                 |f(i,P_s j)+f(j,P_s i)|,\\
 \gamma &=\mathbb E_{s,i,j}G(i,s)G(j,s)
               \|T_{i,P_s j}-T_i T_{j,P_s i}^*T_j\|_{\rm op}.
\end{aligned}
$$
A zero weight omits all undefined expressions. Set $e=\alpha+\beta+\gamma$ and $e_1=\alpha+\sqrt{2(\beta+\gamma)}$. Then in arbitrary dimension
$$
       \|D R^*\|_{\rm op},\ \|R^*D\|_{\rm op}\ \le 4e_1,\qquad
       \|D\|_{\rm op}\le \|T\|_{\rm op}+\sqrt{8e_1}.                  \tag{1}
$$

In fact let $G_s,H_s$ denote the two diagonal membership projections and let $M_s$ be the twisted matching
$$
              (M_s v)(i)=G(i,s)T_i v(P_s i).
$$
Then $M_s M_s^*=G_s,\ M_s^* M_s=H_s$, and $\mathbb E_s M_s=R$ because each marked cell occurs at exactly one pivot. For $K=T$ or $D$,
$$
            \left\|\mathbb E_s G_s K M_s^*-\tfrac12 K R^*
                    \right\|_{\rm op}\le\alpha.                    \tag{2}
$$
Indeed for a unit field $a$ on $X$ we have
$$
 \mathbb E_s\|K^*(G_s-1/2)a\|_2^2
 =\mathbb E_{y,s}\left\|\mathbb E_x
              (G(x,s)-1/2)K_{xy}^*a(x)\right\|^2\le\alpha^2.
$$
For each $y$ apply the scalar operator on each coordinate of the input field and sum squares. The field is independent of $s$ and has squared norm one. Pair with $M_s^* b$ for an arbitrary unit field $b$ and use Cauchy. There is only one matching-dependent direction in this argument.

The $(i,j)$ kernel block of $G_s K M_s^*$ is $G(i,s)G(j,s)K_{i,P_s j}T_j^*$. Hence for $K=D$ the block plus the adjoint reversed block has mean norm at most $\beta+\gamma$, and for $K=T$ the difference has mean norm at most $\gamma$. We bound the norm of the averaged kernel by the root mean square of its block norms. Each block error has norm at most two, and its average norm over $s,i,j$ is bounded as just stated. Thus the averaged error kernel has operator norm at most $\sqrt{2(\beta+\gamma)}$ or $\sqrt{2\gamma}$ by scalar Hilbert–Schmidt domination. This gives the square root in the definition of $e_1$.

Specifically, with $A=DR^*$, (2) gives $\|A+A^*\|\le 4\alpha+2\sqrt{2(\beta+\gamma)}$. With $B=TR^*$ we have $\|B-B^*\|\le4\alpha+2\sqrt{2\gamma}$. Since $A+B=2RR^*$ is self-adjoint, $\|A-A^*\|=\|B-B^*\|$. Thus $\|A\|\le4e_1$. Taking adjoints of the cell unitaries and transposing the table gives $\|R^*D\|\le4e_1$ as well. Finally $DD^*=2DR^*-DT^*$ gives $\sigma^2\le8e_1+\sigma\|T\|$ for $\sigma=\|D\|$. This proves (1) with $e_1$.

## 2. A finite trace bound for small degrees

Write $\|\cdot\|_1$ for the **unnormalized** trace norm on the $r$-dimensional fibres. There is an absolute constant $C$ such that
$$
                         \|D\|_{\rm op}^4\le C r e.                \tag{3}
$$
Here $e=\alpha+\beta+\gamma$ uses the original mean errors. We give the proof to specify the dimension cost.

Let $S=DD^*D$, $S_s=4D H_s D^* G_s D$. The following replacements hold:
$$
 \mathbb E_{s,x,y}\|S_s(x,y)-S(x,y)\|_1\le 6r\alpha,\qquad
 \mathbb E_{s,x}G(x,s)\|S_s(x,P_s x)-S(x,P_s x)\|_1\le 6r\alpha.   \tag{4}
$$
Test each trace norm by a contraction depending on all its outside arguments. Removing $2H(j,s)$ costs $4r\alpha$ with $2G(i,s)$ still present. Indeed at fixed $x,i$ and fixed $y$ in the first estimate, pair $D_{xj}D_{ij}^*$ against the product of the test matrix and $D_{iy}^*$ in Hilbert–Schmidt inner product. The former depends on $j$ and the latter on $s$, and both have norm at most $\sqrt r$. The same applies with $y=P_s x$ on the second diagonal. All remaining scalar weights are on the $s$ side. Apply the scalar operator bound on $H-1/2$ coordinatewise in this Hilbert space. For $2G(i,s)$, fix $y,j$ and also $x$ for the first estimate. On the marked diagonal reindex to $y,s$ by the matching. Pair $D_{ij}^*D_{iy}$ on the $i$ side against the product of the test and $D_{xj}$ on the $s$ side, at cost $2r\alpha$. Cyclicity of trace permits these groupings. This is a trace test. It does not yield dimension-free operator error inside either mean.

For fixed $s$ restrict to active indices and put $L_{ij}=T_i^*D_{i,P_s j}$. Its skew-adjoint error has mean operator norm at most $\beta+\gamma$ in full units. With the full internal denominators $T_i^* S_s(i,P_s j)=4(LL^*L)_{ij}$. Reverse the three factors, taking adjoints, and use the skew relation in each factor. The resulting skew error in mean trace norm is at most $12r(\beta+\gamma)$ both on the entire active square and on its diagonal. For the latter the three directed edges of a three-step closed path still each have two freely summed indices. Internal sums over unused indices cost at most one. By (4) the same two estimates for $T_i^* S(i,P_s j)$ have bound $12r e$. In applying the first estimate of (4), changing $j$ to $P_s j$ on active rows gives a submeasure of the full product measure.

Put $U_{xy}=T_{xy}^* S(x,y)$ and $a(x,y)=\|\operatorname{Re} U_{xy}\|_1$, using Hermitian real part. We have $0\le a\le r$ and $\mathbb E F a\le 6re$ by the diagonal estimate. At $A=(i,P_s j), B=(j,P_s i)$ in an active pair, the skew relation and the unitary relation give
$$
                 U_A = -T_j^*T_B U_B^* T_B^* T_j
                                  +\text{error}
$$
with mean trace norm error at most $13re$. Thus $a(A),a(B)$ agree in mean absolute error at that cost. Except on active mass at most $\beta/2$, one of the crosses is marked. Either individual cross has subuniform marginal in ambient units, so the active mean of $a(A)$ is at most $2\mathbb E F a+13re+r\beta/2$. This mean equals
$$
                  \mathbb E_{x,y} a(x,y)\,\mathbb E_s G(x,s)H(y,s).
$$
The second factor differs from $1/4$ in $L^1$ by at most $3\alpha/2$, by applying $G-1/2$ to each row of $H$, then bounding the remaining row means of $H-1/2$. It follows that $\mathbb E a\le 110 r e$. Taking the ordinary trace on the full base and fibre gives
$$
   \sigma^4\le {\rm Tr}((D^*D)^2)
      =\mathbb E_{x,y} f(x,y)\operatorname{tr}(\operatorname{Re} U_{xy})
      \le \mathbb E a .
$$
The factors of $n$ in the base trace come from the normalized kernel convention. This proves (3), for example with $C=110$.

## 3. Application without any group restriction

Let $L$ be a finite group, with table $B(u,y)=uy$. Use the transposed convention in §§1–2, output $y$, input $u$, and $T_{yu}=\pi(uy)$ for any irreducible unitary representation of degree $r$. For $uy=xv=s$ we have $xy=s(uv)^{-1}s$, so $\gamma=0$ in this convention. The unsigned operator is
$$
           (T h)(y)=\mathbb E_u\pi(u)\pi(y) h(u).
$$
It has norm exactly $1/r$. Indeed in an orthonormal basis
$$
    \mathbb E_y\|Th(y)\|^2
      =\frac1r\sum_{i,j,k}\big|\mathbb E_u \pi_{ij}(u) h_k(u)\big|^2
      \le \frac1{r^2}\sum_k\|h_k\|_2^2
$$
by matrix coefficient orthogonality, with equality for fields using conjugate coefficients. This orthogonality follows by averaging $\pi(g)A\pi(g)^*$ to $(\operatorname{tr}A/r)I$ and evaluating at matrix units. The order of the two arguments in $T_{yu}$ matters.

Let $e=\alpha+\beta\le1$. For $r\le e^{-1/5}$, (3) gives $\|D\|\le 110^{1/4} e^{1/5}$. For larger $r$ use (1) with $e_1$ to get $\|D\|\le e^{1/5}+\sqrt{8(1+\sqrt2)}\,e^{1/4}$. The case $e=0$ follows directly by (3). Thus uniformly in the representation the norm is at most $6e^{1/5}$, also valid trivially when $e>1$.

For the whole matched test the pullback on the local fibre is $P_s h(x)=h(x^{-1}s)$. It equals inversion on the output applied to the right translation $R_s h(t)=h(ts)$. The right translations form a unitary representation and decompose orthogonally into irreducibles, by successively taking invariant orthogonal complements. Apply the preceding estimate to the direct sum before restoring inversion. There is no sum of errors over its constituents. We have proved
$$
  \left|\mathbb E_{u,y,x} f(u,y) h(u,x^{-1}uy)\overline{k(x,y)}\right|
                   \le 6e^{1/5}\|h\|_2\|k\|_2.                   \tag{5}
$$
This is the unrestricted group version of [matrix flips (6)](../matrix-flips.md). In particular $\alpha$ only involves the two shadows meeting the selected pivot, and $\beta$ the active flips at that pivot. The proof does not give small $\|D\|$ on all arbitrary high-dimensional arrays satisfying the transport relation when $\|T\|$ is large.

For a mark in a group table suppose its density is at least $1/2-o(1)$ and the number of four-sets of triples spanning at most seven points is $o(n^3)$. By [half cap §§1,7](../half-cap.md) all three marked shadows have cut deviation $o(1)$, hence operator deviation $o(1)$ by the scalar fourth moment. The two crosses on active pairs have sum one in mean absolute error, since both-positive mass is negligible and their expected sum is the active mass up to $o(1)$ by the cut at fixed pivot. Thus $e=o(1)$ in all three orientations. By (5) the cubics with both crosses and one matched sign vanish. For the other cubics fix the pivot and use the cut at the single cross. All linear terms vanish. Consequently in each orientation the difference of the four-hit and four-miss probabilities tends to zero by expansion in signs. The three orientations are covered by writing the relation as $xyz=1$ and cycling the letters.

[DEPENDENCY] Combined with the separate two-colour argument of [group colours](../group-colours.md) this gives an absolute strict half gap with cubic supersaturation on **all finite group tables** in the three-part problem. The separate palette argument is checked in §4 below. The complement comparison here needs only the half-regime hypotheses. It is not a one-orientation gap for arbitrary groups or a general positive-density theorem.


## 4. Checking the separate two-colour input

[LOCAL AUDIT, provisional] I have now read the completed [group colours §§1–7](../group-colours.md), including the one-row argument in §5. I obtain the same implications by the checks below. These are local proofs with the external inputs specified below, without independent review of those external proofs or a formal verification.

1. With $xyz=1$, the opposite at the first pivot sends $x,y$ to $xh^2,h^{-1}y$, and at the second to $xh,h^{-2}y$. At symbol $w$ the line comparison on $x$ uses $(H_z^{-1}H_w)^2 x$ with $H_z x=x^{-1}z^{-1}$. This is a uniform left multiplier squared. Conjugate it past $x$ to get the third operator of (1). [Ramsey switch (2)](../ramsey-switch.md) gives the lower spectral inequality. Given $y,z$, the inner product of the two remaining signs along the fresh matching variable tends to zero in $L^1(y,z)$ by the operator cut estimate on either projection. The two-colour flip then gives the one-sided pointwise bound on $f R_X f$ in mean positive excess. It does not assert small absolute correlation at this stage.
2. On the right indices of $\pi(x)\otimes\rho(y^{-1})$, contraction of the invariant projector in $\pi\otimes\pi\otimes\rho$ over the intervening index gives the first operator. An invariant tensor split into slices along one $\pi$ index gives a scaled isometry from $\pi^\vee$ into $\pi\otimes\rho$. Two different orthogonal tensors give orthogonal copies by applying Schur to the cross Gram matrix and taking its trace. Thus the negative space requires the alternating square. At middle degree two this forces the other outer degree one and fixes its character to the determinant. At degree three equality needs both negatives and the real form. The exterior square of the real three-space is its determinant twist, forcing determinant one by comparing determinants. The unique volume line gives both negative copies simultaneously. All other middle degrees above three have upper bound $3/4$. The cycle of the three identifications can be made on functions of $a,b,c$ invariant under diagonal right translation by writing $x=ab^{-1},y=bc^{-1},z=ca^{-1}$. In particular the $t_X$ term with degrees $2,2,1$ on $a,b,c$ has $R_X=-1/2$ and the other two zero. It is not a degree-two contribution at all pivots.
3. At a quotient cell use centered functions $a(x),b(y),c(z)$ as in (7) of group colours. Distinct determinant groups of characters of order above two are orthogonal on each row coset because conjugation on the pair of distinct inverse characters determines the determinant. The conditional means of $f$ on the three individual variables recover these centered functions plus the cell mean up to the cell error. The three variables are pairwise independent, including for nonabelian kernels. For a second check of (11), take the limiting bounded affine approximants $k_i$ to $R_i f$ on a selected cell. They satisfy $f=C-2\sum k_i$, $f k_i\le0$, and are pairwise independent. A constant nonzero $k_i$ forces a constant sign. If one takes both strict signs the other two vanish. Otherwise all nonzero terms have one common weak sign. Conditional on $k_i\ne0$, the sign is fixed, so conditioning on its value and using independence gives a single possible nonzero value. If two terms vary then on the event that the first is nonzero the other two have fixed sum but unchanged marginal laws. Thus all three vary and the other two indicators are complementary on this event. Cycling gives each probability $1/2$. This supplies the row set needed in (10), where a character of order at least three has a uniform variance lower bound. Passing to the subgroup generated by the $2m$th powers now removes the remaining order-two variations in the other two terms. One cannot skip this refinement.
4. On the retained $K$-rows the distribution of determinant characters has maximal average atom $o(1)$ by the cut estimate on $v(x)\lambda(y)$ and the fixed lower weight cutoff. Independent draws at the 16 points of the four-dimensional binary affine cube can be made even if some projected points coincide. Before imposing retention, each distinct pair of positions is independent uniform, since the two augmented coefficient vectors with first coordinate one are linearly independent. The all-retained lower bound is the fourth iterated cube average of fibre densities. Forcing opposite answers everywhere would give a binary matrix of rank at most ten equal to $I+\mathbf1\mathbf1^\top$ of rank sixteen. The union bound uses the **unconditioned** pair marginals before retention. Equal answers have positive probability, and marginal fairness makes both positive with positive probability. Conditional on two retained row cosets and the first column coset, the rounded row pairs are independent because only the second column coset, determined by these three data, enters them. Their equalities give positive even parity. In the converse direction restrict only one row first. The centered $z$-term is negligible there by (9). The other part of $R_Z f$ is constant within each such cell while the sign has variance bounded below by the high-order character projection at every column outside negligible error. The pointwise one-sided bound forces these constants to vanish. The matched pair correlation tends to zero using the unrestricted endpoint on the matching. Thus each diagonal is equal with probability tending to half. They are almost never both equal by the flip, hence almost never both different either. This last small probability survives restricting the second row. The argument avoids an unjustified assertion of opposite-cell cancellation after both row restrictions.
5. The remaining images have bounded order. The order-60 spatial case is simple by the rotation-axis count in §6 there. In the order-four normal line-preserving case not already cyclic, the three perpendicular half-turn axes give centralizer of order four and automorphism group of order six, too small. The fixed-point count for conjugation by a five-element on the eleven nonidentity elements of a hypothetical normal subgroup of order twelve also works. The subdirect product of the nonabelian simple factors splits from the solvable projection because their common quotient is trivial. On the latter projection the odd Hall subgroup is abelian by the cyclic odd images, and the Sylow two-subgroup has bounded class by the bounded factors. The set product uses uniform multiplicities. Apply [product steps §§2–3,7](product-steps.md) to the simple product times the odd subgroup, retaining the two-subgroup for the final palette step. The two external inputs used here are [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572#page=6) for the abelian comparison and [Bergelson–Leibman, Theorem 0.22](https://people.math.osu.edu/bergelson.1/NilGPHJ.pdf#page=5) for [nilpotent palettes §2](nilpotent-palettes.md). I checked their stated hypotheses. In the latter application use the fixed infinite free nilpotent model squared and finitely many word tests. Compactness supplies finitely many left translators before random evaluation. No measurable recurrence assertion is needed.

[COMBINED LOCAL RESULT, provisional] Consequently there are absolute $\epsilon,c>0$ such that in every sufficiently large finite group of order $n$, any marking of at least $(1/2-\epsilon)n^2$ multiplication cells gives at least $cn^3$ four-sets of marked triples on at most seven vertices of the three separate parts. Indeed a contrary sequence has all three four-hit probabilities tending to zero. By §3 so do all three four-miss probabilities, contradicting group colours. Repetitions cost at most $1/n$ per orientation. Nontrivial samples have bounded multiplicity since the ordered matched edges determine the sample. This proof allows all three orientations and counts six-vertex outcomes. It does not identify an explicit density margin.

[DATA] [check_averaged_flips.py](check_averaged_flips.py), seed 1157819, uses signed permutation representations of orders 8, 12 and 24. It checks 16,064 twist identities, 1,568 unsigned kernel blocks by the cubic identity $TT^*T=T/r^2$ in normalized units (the opposite multiplication order gives $T$), 9,588 active blocks, 4,096 matching averages and 32 trace identities. Exact positive semidefinite elimination for $I-D_Z+R_X+R_Y$ gives nullities 33 and 38 at orders 8 and 12. The finite checks do not prove the asymptotic input.


## 5. Dimension-free cancellation under full transport

[PROOF, provisional, priority for independent review] There is a second way to finish §1. It dispenses with the dimension split, trace estimate and group harmonic analysis for the complementary comparison. In exchange it uses the transport law on the **full table**. It does not derive this law on unmarked pairs from the law on marked pairs.

Assume that the marked table is a subfamily of a full Latin table with full matchings $P_s$, and define $N_s$ by
$$
                (N_s v)(i)=T_{i,P_s i}v(P_s i)
$$
on every row. Then $N_s$ is unitary and $M_s=G_s N_s=N_s H_s$. Put
$$
    \gamma_0=\mathbb E_{s,i,j}
           \|T_{i,P_s j}-T_{i,P_s i}T_{j,P_s i}^*T_{j,P_s j}\|_{\rm op},
    \qquad q=\alpha+\sqrt{2(\beta+\gamma_0)}.
$$
Only $\gamma_0$ uses all pairs. The flip error $\beta$ is still on the active pairs alone. For arbitrary finite fibre dimension,
$$
                     \boxed{\quad \|D\|\le 32\sqrt q .\quad}        \tag{6}
$$
This includes twists having large unsigned operator norm. A permutation need not act as a scalar on any nonzero subspace.

Take $q\le1$ as otherwise (6) is immediate. The two orthogonality conclusions of (1) hold with $q$ in place of $e_1$. Thus
$$
  D^*D\preceq T^*T+16q I,\quad DD^*\preceq TT^*+16q I,\quad
                       \|T^*D+D^*D\|\le 8q .                       \tag{7}
$$
For example expand $T=2R-D$ in $T^*T$, discard $4R^*R$ and bound both cross terms. Define
$$
       B_s=T N_s^*-N_s T^*,\qquad C_s=G_s D M_s^*+ M_s D^*G_s .
$$
By the block calculation of §1, now squaring the norms before the average over $s$,
$$
           \mathbb E_s\|B_s\|^2\le2\gamma_0,\qquad
           \mathbb E_s\|C_s\|^2\le2(\beta+\gamma_0).              \tag{8}
$$
Indeed, for each $s$, scalar Hilbert–Schmidt domination uses the **mean square of the operator norms** of the blocks, each bounded by two. This introduces no factor of the fibre dimension. Also $T^* N_s-N_s^*T=-N_s^* B_s N_s$.

For any fixed unit field $u$ on $X$,
$$
  \left(\mathbb E_s\|T(M_s^*-N_s^*/2)u\|^2\right)^{1/2}
   \le \left(\mathbb E_s\|T^*(G_s-1/2)u\|^2\right)^{1/2}
                          +\tfrac12\sqrt{2\gamma_0}\le q .
$$
We passed $N_s^*$ through $T$ by (8), then used the same vector cut as in (2). Apply the first inequality of (7) to the input $(M_s^*-N_s^*/2)u$ of norm $1/2$. The transposed proof uses the second inequality and $H_s$. For any fixed unit field $v$ on $Y$ this proves
$$
 \begin{split}
 \left(\mathbb E_s\|D(M_s^*-N_s^*/2)u\|^2\right)^{1/2}&\le \sqrt{5q},\\
 \left(\mathbb E_s\|D^*(M_s-N_s/2)v\|^2\right)^{1/2}&\le \sqrt{5q}.
 \end{split}                                                     \tag{9}
$$
The earlier orthogonality is essential here. We have no direct commutation rule for the signed operator $D$ and a full matching.

Now take a singular pair $Dv=\sigma u,\ D^*u=\sigma v$ with $\sigma=\|D\|>0$. By (1), $\|R^*u\|\le4q/\sigma$, whence $\|T^*u+\sigma v\|\le8q/\sigma$. Compare two evaluations of
$$
                      J=\mathbb E_s\operatorname{Re}
                             \langle M_s v,D M_s^*u\rangle .
$$
First, $G_s M_s=M_s$. By the active skew relation in (8) and the vector cut on $D^*(G_s-1/2)u$,
$$
         J\le -\tfrac{\sigma}{2}\mathbb E_s\|M_s v\|^2+q+\alpha
                     \le -\sigma/4+3q.                           \tag{10}
$$
For the last estimate, $\|v(y)\|\le1/\sigma$ by the adjoint singular equation. The function $\|v(y)\|^2$ has $L^2$ norm at most $1/\sigma$, so the active mass differs from $1/2$ by at most $\alpha/\sigma$ by the $H$ cut.

Second, use (9) first on the right, then on the left. With full matchings the sign of the main term is controlled by (7):
$$
 \begin{aligned}
 J&\ge \tfrac14\mathbb E_s\operatorname{Re}
                    \langle N_s v,D N_s^*u\rangle-\tfrac32\sqrt{5q},\\
 \left(\mathbb E_s\|T N_s^*u+\sigma N_s v\|^2\right)^{1/2}
                   &\le q+8q/\sigma,\\
 \mathbb E_s\operatorname{Re}\langle N_s v,D N_s^*u\rangle
    &\ge \frac1\sigma \mathbb E_s\|D N_s^*u\|^2-8q/\sigma
                              -(q+8q/\sigma)\ge-17q/\sigma .
 \end{aligned}                                                    \tag{11}
$$
In the last line the error of substituting $-\sigma^{-1}T N_s^*u$ is paired with a vector of norm at most $\sigma$. Also $\sigma\le1$. If $\sigma\le\sqrt q$ we are done. Otherwise (10)–(11) give $\sigma\le(12+6\sqrt5+17)\sqrt q$ if one uses the coarsest separate bounds. For the stated constant keep the term $17q/\sigma$ intact: if $\sigma> 32\sqrt q$ then $\sigma\le(12+6\sqrt5+17/32)\sqrt q$, impossible. This proves (6), including $q=0$.

## 6. Closed families of matching permutations

In any particular orientation suppose the **full** matching bijections $P_s:X\to Y$ satisfy
$$
                P_s P_b^{-1} P_s\in\{P_a:a\in Z\}
                               \qquad(s,b\in Z).                  \tag{12}
$$
For $P_s u=y,\ P_s x=v,\ P_b u=v$, the composition takes $x$ to $y$, so the index $a$ is the letter at $(x,y)$ by uniqueness. On the pullbacks $U_s h(x)=h(P_s x)$ this says $U_a=U_s U_b^* U_s$ since reversal of the three factors gives the same order. Thus the array $T_{yu}=U_{B(u,y)}$ in the transposed convention has $\gamma_0=0$ in (6). The conclusion of (5) with $x^{-1}uy$ replaced by $P_{B(u,y)}x$ holds with constant $32\sqrt{\alpha+\sqrt{2\beta}}$ in place of $6e^{1/5}$. This also proves the full-group comparison again. For a family satisfying (12) in all three orientations, a uniform two-colour cubic count over the three orientations implies the strict half gap as in §3. These implications also hold when the fraction of failures of (12) among uniform $s,b$ tends to zero, since for fixed $s$ and one fixed row, the opposite letter $b$ is uniform when the other row is uniform. The full error is bounded by twice that failure fraction.

For an algebraic interpretation, normalize the matching set by a fixed bijection so one permutation is the identity. Identify the labels with the images of one base vertex under the permutations. They then act as the right translations of a loop, with that base vertex as identity. Property (12) is equivalent to the right Bol identity in this loop. In fact (12) at the identity permutation gives inversion closure, and evaluation at the base vertex identifies $R_s R_t R_s$ with $R_{(st)s}$. Conversely the Bol identity gives $R_s R_t R_s=R_{(st)s}$. Choosing $t$ with $st=1$ gives $R_s R_t R_s=R_s$ and hence $R_t=R_s^{-1}$.

In particular this applies at all pivots to a Moufang loop multiplication table. For the usual loop identities see [Chein–Goodaire–Kinyon, §1](https://arxiv.org/pdf/0803.2205#page=1). In the convention $(xy)z=1$ the three positions cycle by the inverse property, and in the product convention $xy=s$ the matching is $x\mapsto x^{-1}s$. Right translations are closed under (12) by the right Bol identity, which follows from the right Moufang identity and flexibility. Composing all matchings with inversion on the input preserves (12). Equivalently, if $xy=z^{-1}$ then $y=x^{-1}z^{-1}$ and $yz=x^{-1}$ by the right inverse property. This verifies the cycle without reassociating general three-letter products. We get a complementary comparison for the half regime on **all finite Moufang loops**, conditional only on the indicated near-half and small-count hypotheses. The two-colour input for arbitrary Moufang loops is not supplied by the group proof.


## 7. A weaker transport hypothesis sufficient for the cubic

[PROOF, provisional] For the complementary comparison one may allow the **mean Hamming error** of (12) to tend to zero. More precisely suppose
$$
     \eta=\mathbb E_{s,b}\min_a
                 \operatorname{dist}_{\rm Ham}(P_s P_b^{-1}P_s,P_a)=o(1)
                                                                    \tag{13}
$$
where distance is the fraction of different values. Assume also the same $\alpha,\beta=o(1)$ as in §5. We prove that $D$ in the pullback convention of §6 sends every sequence of scalar functions bounded by one on the input pair space to $o(1)$ in normalized $L^2$. No operator bound for arbitrary $L^2$ inputs is asserted.

For fixed $s,b$ a uniform starting row $x$ gives $v=P_s x,\ u=P_b^{-1}v,\ y=P_s u$. This parametrizes the two rows in the full transport test by independent uniform $s,b,x$. The forced index $a$ is the letter at $(x,y)$. Except with probability the minimum distance in (13), it equals a fixed minimizing index. Thus the mean distance with the forced index is at most $2\eta$. The transpose ordering gives the same assertion by the symmetry exchanging $s$-matched cells. Pullback, inversion and multiplication by permutations preserve normalized Hamming distances.

Equip all fibres with uniform probability measure. Call a field bounded when its scalar values on the entire pair space are uniformly bounded. All of $D,T,R$, their adjoints, and $M_s,N_s$ and their adjoints preserve the unit ball in this norm, since the nonzero blocks are signed permutations with the indicated normalizations. In particular all bounded words of fixed length in these operators applied to bounded fields are bounded, also for varying $s$.

The operator estimates of §1 for orthogonality are valid in the following restricted sense:
$$
        DR^*u,\ RD^*u,\ R^*Dv,\ D^*Rv=o_{L^2}(1)
                            \quad\text{for bounded }u,v.           \tag{14}
$$
Indeed, the bound (2) is unchanged. For the averaged transport errors applied to bounded fields, use Jensen in the input base index. Each permutation discrepancy contributes at most four times its Hamming distance in squared norm on a unit-bounded scalar field, and a wrong flip costs at most four. The estimates are uniform for these fields, and apply also to the adjoint pair because the two defects are symmetric or skew-adjoint. Thus the operator skew and symmetry conclusions hold on bounded fields and adding and subtracting gives (14), also transposed. The same Jensen estimate **before** averaging $s$ gives (8) with its left side replaced by the mean squared output norm at bounded fields possibly depending on $s$, and right side $o(1)$. For the transposed full relation use the identity after (8).

Consequently (7) holds in quadratic form on bounded fields with additive error $o(1)$, uniformly at each fixed bound. This is enough for the proof of (9) with $o(1)$ right side on bounded $u,v$, since the actual inputs to (7) there are bounded even though they depend on the matching. To avoid a singular vector, take an arbitrary unit-bounded field $w$ on the input side and set
$$
                             u=Dw,\qquad v=D^*u .
$$
Then $T^*u=-v+o_{L^2}(1)$ by (14). Define $J$ as in §5. The active computation now gives
$$
                J=-\tfrac12\mathbb E_s\|M_s v\|^2+o(1)
                  =-\tfrac14\|v\|^2+o(1).
$$
The last step uses boundedness and the $H$ cut. The replacement by full matchings gives
$$
  J=-\tfrac14\mathbb E_s\operatorname{Re}
                       \langle T N_s^*u,D N_s^*u\rangle+o(1)
     =\tfrac14\mathbb E_s\|D N_s^*u\|^2+o(1)
$$
by $T^*D=-D^*D+o(1)$ on bounded inputs. Hence $\|D^*D w\|=o(1)$, and $\|Dw\|^2=\langle w,D^*D w\rangle=o(1)$. This proves the claimed cubic estimate. In particular approximate transport need only hold on randomly tested letters for this application. The argument does not infer a nearby exact Bol table.


## 8. Review of the shorter full-table proof

[AUDIT, provisional] The new [round 5 estimate (A)–(B)](../audits/codex/round5-transport.md) supersedes §§5–7 for the bounds stated there. I checked the order and constants directly. From $2R=T+D$ one has
$$
      DD^*=2\operatorname{Re}(DR^*)-\operatorname{Re}(DT^*).
$$
For unit row fields the single incident shadow costs at most $\alpha_X$ in replacing a left $G_s$ by $I/2$ against either $D M_s^*$ or $T N_s^*$ in the average. Test the adjoint of the left kernel at each fixed column before applying Cauchy in the matching index. In the first replacement take the real part **after** testing the active skew relation. Its contribution to the displayed identity is bounded by $4\alpha_X+2\sqrt{2(\beta+\gamma)}$. In the second use $D=\mathbb E_s(2G_s-I)N_s$ and commute $N_s T^*$ to $T N_s^*$ using the full error. This gives $2\alpha_X+\sqrt{2\gamma_0}$. Scalar Hilbert–Schmidt domination is on the matrix of block norms, with no fibre dimension factor. These are precisely the two summands in (A).

On pairing the identity against the same scalar-bounded vector twice, active discrepancy costs $2\beta+4\delta_1$ and full discrepancy $2\delta_0$, since the two permutations differ on exactly the measured fraction of the probability fibre. The forced-letter law is size-biased, so its mean error is $1-\sum p_a^2\le2(1-\max p_a)$. This gives the stated $6\alpha+2\beta+12\eta$ squared bound. The transpose preserves distances after reindexing at a matching and composing by permutations. This last assertion is about scalar-bounded inputs only. Without a full matching extension, the direct $DT^*$ calculation has no such justification.


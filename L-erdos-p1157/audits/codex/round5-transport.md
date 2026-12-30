# A direct estimate by averaging full matchings

**New local deduction.** [Averaged flips §§5–7](../../ramsey/averaged-flips.md) added a full-table proof during this review. The calculation below proves a stronger estimate in that setting and also shortens the [group-only proof](round5-group-operator.md). It uses neither singular vectors nor harmonic analysis. It requires transport on the full host, which is an additional hypothesis beyond transport on marked pairs in §1 of that draft.

## 1. Statement

Use the conventions of averaged flips §1. For a full Latin table with row-to-column matchings \(P_s\), use arbitrary unitary blocks \(T_{xy}\), a binary mark \(F\), \(f=2F-1\), \(D=fT\), \(R=FT\) (entrywise scalar multiplication). The operators \(T,D,R\) average in the input coordinate. Write \(G_s\) for the diagonal projection on rows marked in matching \(s\), and set

\[
 N_s v(i)=T_{i,P_s i}v(P_s i),\quad M_s=G_sN_s,\quad
 \alpha_X=\|G-1/2\|_{\rm op}.
\]

The matching operators use no averaging factor. Let \(\beta\) be the mean of \(G(i,s)G(j,s)|f(i,P_s j)+f(j,P_s i)|\), averaged over uniform \(s,i,j\). Put
\[
 E_s(i,j)=T_{i,P_s j}T_{j,P_s j}^*-T_{i,P_s i}T_{j,P_s i}^*,\qquad
 \gamma_0=\mathbb E\|E_s(i,j)\|,\quad
 \gamma=\mathbb E G(i,s)G(j,s)\|E_s(i,j)\|.
\]
These are precisely the full and active transport errors, by unitary invariance. Then
\[
 \boxed{\quad \|D\|^2\le 6\alpha_X+2\sqrt{2(\beta+\gamma)}
                              +\sqrt{2\gamma_0}.\quad}                   \tag{A}
\]
Transposition permits the smaller incident shadow norm in place of \(\alpha_X\). Exact transport gives \(\|D\|^2\le6\alpha_X+2\sqrt{2\beta}\). In particular \(\|D\|\le3(\alpha_X+\beta)^{1/4}\) using the trivial contraction for \(\alpha_X+\beta>1\). This estimate concerns the comparison of the two colours. It supplies no two-colour count by itself.

## 2. Two averages and a real part

For \(K=D,T\) and a unit row field \(a\),
\[
  \mathbb E_s\|K^*(G_s-I/2)a\|_2^2\le \alpha_X^2 .
\]
Indeed fix the output column of \(K^*\), and apply the scalar shadow operator to the vector field \(K_{xy}^*a(x)\) before averaging the column. This proves by duality and Cauchy that
\[
 \left\|\mathbb E_s (G_s-I/2)K V_s^*\right\|\le\alpha_X
\]
for any family of contractions \(V_s\) from columns to rows.

**Full average.** Each cell occurs once, so \(D=\mathbb E_s(2G_s-I)N_s\). Therefore
\[
 DT^*=\mathbb E_s(2G_s-I)T N_s^*
       +\mathbb E_s(2G_s-I)(N_s T^*-T N_s^*).
\]
The first term costs \(2\alpha_X\) by the preceding estimate. The second has norm at most \(\sqrt{2\gamma_0}\). Its inner difference has blocks \(-E_s(i,j)\), bounded by two. Apply scalar Hilbert–Schmidt domination to the matrix of block norms, then Cauchy in \(s\). The left sign has norm one. In particular with exact transport the mixed term costs only \(2\alpha_X\), for arbitrary fibre dimension.

**Active average.** Write \(C=\mathbb E_s G_s D M_s^*\). Since \(R=\mathbb E_s M_s\), the same estimate gives \(\|C-DR^*/2\|\le\alpha_X\). On active pairs the blocks of \(C+C^*\) before averaging are
\[
 f(i,P_s j)T_{i,P_s j}T_{j,P_s j}^*
 +f(j,P_s i)T_{i,P_s i}T_{j,P_s i}^* .
\]
Their norm is at most two and is bounded by the flip error plus the transport error. Thus \(\|C+C^*\|\le\sqrt{2(\beta+\gamma)}\). In particular
\[
 \|DR^*+RD^*\|\le4\alpha_X+2\sqrt{2(\beta+\gamma)} .
\]
Only this self-adjoint sum is needed. The identity
\[
             DD^*=DR^*+RD^*-\operatorname{Re}(DT^*)
\]
proves (A), where \(\operatorname{Re}B=(B+B^*)/2\). No estimate of the skew part of \(DR^*\) is required.

## 3. Permutation transport in mean Hamming distance

Use probability measure on the fibre. For permutation blocks put \(\delta_0=\mathbb E_{s,i,j}\operatorname{dist}_{\rm Ham}(U,V)\) where \(U,V\) are the two permutation blocks whose difference is \(E_s(i,j)\). Write \(\delta_1\) for the same average multiplied inside by \(G(i,s)G(j,s)\). For any row field with scalar absolute value at most one everywhere, the two averages above give
\[
          \|D^*a\|_2^2\le6\alpha_X+2\beta+4\delta_1+2\delta_0 .       \tag{B}
\]
Indeed pair each expression with \(a\) on both sides. A discrepancy \(U-V\) costs at most twice its Hamming distance, by summing on the disagreeing arguments. An active sign error costs at most its absolute value. The shadow estimates are unchanged because \(\|a\|_2\le1\). This proves (B) directly in quadratic form. For the transposed array the two block products are related to the originals by multiplying on the left and right by matching permutations, swapping indices or taking adjoints. Hence the same Hamming errors apply with the column shadow and the bound then controls \(D\) on scalar-bounded inputs.

In the pullback convention of averaged flips §6 let \(\eta=\mathbb E_{s,b}\min_a d_{\rm Ham}(P_sP_b^{-1}P_s,P_a)\). For fixed \(s,b\), partition the arguments of \(Q=P_sP_b^{-1}P_s\) according to the unique \(a\) with \(Qx=P_a x\). If the proportions are \(p_a\), then the mean discrepancy for the index selected by a uniform argument is
\[
                  1-\sum_a p_a^2\le 2(1-\max_a p_a).
\]
At fixed \(s\), the two free row letters can be parametrized by this argument and \(b\), independently uniform by Latin uniqueness. For instance take \(x,u\) and set \(P_b u=P_s x\). Then \(Qx=P_s u\). Thus \(\delta_1\le\delta_0\le 2\eta\). With \(\alpha\) the larger shadow norm, either scalar-bounded conclusion follows with
\[
                   \boxed{\quad 6\alpha+2\beta+12\eta\quad}
\]
on the right of (B). This is an \(L^\infty\)-to-\(L^2\) estimate. Mean Hamming discrepancy here has not been substituted for operator error on arbitrary unit vectors.

**Scope.** The direct mixed-product calculation subsumes the group case because the matching identity is exact there, including the noncommutative order of multiplication. In the notation of [the group calculation](round5-group-operator.md), use the column as output row and \(H\) as its incident shadow. For a general partial host a decomposition into full matchings, or a separate replacement for the first average, is still needed.

**Checks.** [Integer tests](round5-transport.py) verify the real-part identity, full average and the two scalar discrepancy bounds in both orientations. The 1,600 cases include every binary mark on the cyclic table of order three and samples on \(S_3\), the projective table of order seven, and a cyclic table of order six after a trade. The latter two have aggregate Hamming discrepancies \(1008/2401\) and \(384/1296\). These tests check algebra and normalization only.

# A missing simultaneous mark forces a common band at diverging rank

[JOINT CONSEQUENCE, provisional hand proof] This strengthens the rank location in p1157 [matching scales §§1–4](../matching-scales.md). The new ingredient is a positivity lemma for a single step-approximable factor. It works in any partial Latin system and needs no growth condition on metric balls.

## 1. Statement

Use the half regime, $N=o(n^3)$ and $K(S)=o(1)$ on a dense square, with $R=1+N/n^2$ and the extracted $L,L'$ of [angular rectangles §6](../angular-rectangles.md). Use actual edges $(p,b,z)$ and independent labels $s$, and write $f(p,s)=2F(p,s)-1$, $h^\top(z,s)=2H(s,z)-1$. For any edge and label-pair indicators $U(e),D(b,s)$ put
$$
   \mathcal T(P,Q,T)= n^{-3}\sum_{(p,b,z)\in E,s}
                 U(p,b,z)P(p,s)Q(z,s)T(b,s).
$$
Suppose $\liminf\mathcal T(1,1,D)>0$. If $\mathcal T(L,L',D)=o(1)$, there are a further subsequence, constants $C,\eta>0$ and common ranks
$$
              r\to\infty,\qquad r=R^{o(1)}
$$
such that for **each** of $J=L,L',D$,
$$
             \sum_{r\le j\le Cr}\sigma_j(J/n)^2\ge\eta .           \tag{1}
$$
This holds also with constant or column means subtracted. If only one specified sign pair is missing on the simultaneous marks, the three matrices admitting (1) may instead be chosen one each from
$$
                \{L,fL\},\qquad \{L',h^\top L'\},\qquad \{D\}.    \tag{2}
$$
In either case, after removing a step-approximable part in each slot the remaining trilinear form is bounded away from zero in absolute value. A bounded common rank does not suffice.

## 2. A threshold of a scalar product meets the support

Say that $0\le X(p,s)\le1$ meets all dense rectangles if for each $\gamma>0$ the lower limit of
$\int_{P\times B}X$ is positive uniformly over $|P|,|B|\ge\gamma n$. Let $H(p,s)=\langle u_p,d_s\rangle$ for arbitrary vectors of norms at most one in a common real Hilbert space, possibly changing with $n$. For any fixed $\delta>0$,
$$
 \liminf\Pr(H>3\delta)>0
 \quad\Longrightarrow\quad
 \liminf\int X1_{\{H>2\delta\}}>0 .                               \tag{3}
$$

To prove this choose an orthonormal eigenbasis in decreasing order for
$\mathbb E_p u_p\otimes u_p$ on the finite span of the vectors and pad with zeros. Write $H_m$ for the scalar product in the first $m$ coordinates. The trace is at most one, so
$$
         \mathbb E_p|H(p,s)-H_m(p,s)|^2\le 1/(m+1)
$$
for every $s$. Pass on any contrary sequence to weak limits of the two vector laws $\mu,\nu$ and the measure $\beta$ of the two vectors weighted by $X$. Use the unit ball of $\ell^2$ with its compact coordinate topology for this extraction. Then $\beta\le\mu\times\nu$ and the unweighted joint law is $\mu\times\nu$ by independence. Every bounded Lipschitz function of $H$ passes to the actual scalar product in both limiting laws by first using $H_m$, the uniform mean bound and then bounded convergence.

For all Borel sets $P_*,B_*$ of positive marginal measure, $\beta(P_*\times B_*)>0$. Indeed approximate by finite unions of continuity cylinders in marginal measure, holding the two masses above a fixed positive threshold. The corresponding finite rectangles have a common lower bound for their $X$ integral, independent of the complexity of the approximation. Pass to the limits at each fixed approximation and use domination by the product law.

The norm topology on the ball is separable with the same Borel sets, since the norm is the limit of finite-coordinate norms. In this topology the scalar product is continuous. The limit has positive product mass with scalar product above $5\delta/2$, by a Lipschitz test between $5\delta/2$ and $3\delta$. This open set contains a product of open sets with positive marginal measures by a countable base. It thus has positive $\beta$ mass. A second Lipschitz test between $2\delta$ and $5\delta/2$ contradicts the contrary sequence. This proves (3). We did not assume convergence of vector norms in the extraction.

## 3. Replacing just one factor

Let $Z_c(z,s)\in[0,1]$ be approximable in probability $L^1$ to every fixed tolerance by rectangular steps of bounded complexity. In any partial Latin system, for any $X$ meeting all dense rectangles,
$$
 \liminf\mathcal T(1,Z_c,D)>0
       \quad\Longrightarrow\quad
 \liminf\mathcal T(X,Z_c,D)>0 .                                   \tag{4}
$$
Write
$$
     I(p,s)=\mathbb E_b U(p,b,P_bp)D(b,s)Z_c(P_bp,s)
$$
with undefined terms zero. The first hypothesis gives fixed $\delta,\kappa>0$ with $\Pr(I>4\delta)>\kappa$ eventually. Choose a step approximation $Z_0\in[0,1]$ with entry $L^1$ error below $\delta\kappa/2$. Discard columns $s$ of column error above $\delta$, of mass at most $\kappa/2$. For **every** $p$ and each remaining $s$ the error in $I$ from this replacement is at most $\delta$, by injectivity of $b\mapsto P_b p$.

Take a column class retaining a positive fraction of the event $I>4\delta$, possible since there are boundedly many. Denote the retained columns in this class by $C_0$ and their common step column by $z\mapsto q(z)$. In probability $L^2$ on the $b$ axis put
$$
 u_p(b)=U(p,b,P_bp)q(P_bp),\qquad d_s(b)=1_{C_0}(s)D(b,s).
$$
Both norms are at most one. Their scalar product exceeds $3\delta$ on positive mass, and where it exceeds $2\delta$ one has $s\in C_0$, $I(p,s)>\delta$. Apply (3) and use $I\ge0$. This proves (4). In particular no rate of rectangle positivity was needed before fixing the approximate column class.

## 4. Proof of the escaping band

Set $X=L,Z=L'$ in the unsigned case, and $X=L(1+\sigma f)/2$, $Z=L'(1+\tau h^\top)/2$ for the selected signs in the other case. By [marked sign arrays §1](../marked-sign-arrays.md), $\mathcal T(1,Z,D)$ has positive lower limit. Also $X$ meets all dense rectangles by [angular rectangles (2)](../angular-rectangles.md) and $\|fL\|_\square=o(1)$.

Use [step transfer §2](step-transfer.md) to extract step-approximable $[0,1]$ parts $L_c,L'_c,D_c$ of $L,L',D$ with cut-small differences. Set $X_c=L_c,Z_c=L'_c$ in the first case and $X_c=L_c/2,Z_c=L'_c/2$ in the second, valid because both signed marks have vanishing cut norm. At fixed $b$, the $s$ test is $D(b,s)$ and the $z$ test is the weight of the unique incident edge at $(b,z)$, or zero. Hence $\mathcal T(1,Z_c,D)=\mathcal T(1,Z,D)+o(1)$. Now (4) gives
$$
      \liminf\mathcal T(X,Z_c,D)>0 .
$$
Since $\mathcal T(X,Z,D)=o(1)$, the trilinear form with $Z-Z_c$ stays negative bounded away from zero.

In this last form the contribution of any bounded step-approximable factor in either other slot is $o(1)$. For a single product in the first slot, freeze $b$ and use the matching onto $z$ to test $Z-Z_c$ against a rectangle. For a product in the third slot freeze $p$ instead. For approximations the entry $L^1$ error suffices since the other slots are bounded and the edge projects injectively onto each pair of parts. Consequently
$$
              \liminf|\mathcal T(X-X_c,Z-Z_c,D-D_c)|>0 .           \tag{5}
$$
In the signed case expand and select along a subsequence one of $L-L_c,fL$ and one of $L'-L'_c,h^\top L'$ retaining positive absolute value. No cancellation is assumed between the four terms.

For both choices the first factor has the column spread property [matching scales (9)](../matching-scales.md). Indeed $L_c$ is angularly invariant in mean square by [angular rectangles (3)](../angular-rectangles.md), so $L-L_c$ has the same positive symmetry and $fL$ the negative symmetry in matching scales §4. The proof there applies to either bounded residual with its indicated symmetry. All three factors have column norms at most one. Apply matching scales §§2–3 to obtain a common band $[r,Cr]$ with a fixed positive mass for each residual. Since every residual is cut-small and bounded, its top normalized singular value tends to zero, forcing $r\to\infty$.

For clarity, adding any step-approximable term $J_c$ back to a residual $J_0$ preserves a common escaping interval after changing constants. Write $J=J_0+J_c$. For $m=\lfloor r/2\rfloor$ the singular value sum inequality gives
$$
     \sigma_j(J_0/n)\le\sigma_{j-m}(J/n)+\sigma_{m+1}(J_c/n)
                    \quad(j\ge r).
$$
This follows by subtracting rank $j-m-1$ and rank $m$ approximants to the two summands. The second term costs $o(1)$ in squared sum over the band since $m\sigma_{m+1}(J_c/n)^2=o(1)$, by the vanishing squared tail beyond $\lfloor m/2\rfloor$ of the step-approximable part. Thus $[r-m,Cr]$ works for the original matrices, including after any stated centring, with a possibly smaller common mass. Finally both original angular factors admit rank $R^{o(1)}$ approximations with vanishing normalized squared error by [angular support §§1–3](angular-support.md). This forces the new left endpoint to be $R^{o(1)}$, proving (1)–(2).

## 5. Consequences for tensor tests

In particular the condition
$$
 \lim_{m\to\infty}\limsup_n
        \sup_{m\le j\le n}\sqrt{j}\,
        \min\{\sigma_j(L/n),\sigma_j(L'/n)\}=0                     \tag{6}
$$
suffices to exclude a missing unsigned double mark in §1. Indeed a positive mass in $[r,Cr]$ forces $\sqrt r\,\sigma_r$ bounded below by monotonicity. There is no restriction on fixed ranks in (6). The condition holds if one support is approximable by steps in $L^2$ at every fixed tolerance. It also permits noncompact supports whose positive-energy bands at diverging ranks have no bounded-ratio overlap.

Under (6), the conclusion (2) of [tensor responses](tensor-responses.md) holds on **all** $4^h$ coordinates and (3) there allows arbitrary bounded coefficients. Here is the precise extra input in that proof. By selecting any offending rectangles at each matching as $U,D$, the minimum of the unweighted double-mark integral on every fixed positive matching rectangle stays away from zero in probability. Include these bounds in the selection of $b$. Add to the test matrices the four double-mark corner indicators $LL'X_v$ whose rank approximations are supplied by angular support §§1–4. In the proof of tensor responses (6), if a limit coefficient vector is strictly alternating somewhere then all four absolute values stay bounded below on a product neighbourhood with fixed signs. Test one corner at a time there with its double-mark indicator. All four resulting masses must vanish by (7) of that note, contradicting the added rectangle bound. If there is no such point the original argument applies. Thus the elimination of labels needs no coefficient restriction. This extends [matching scales §6](../matching-scales.md) from its (5) to (6) above.

If one wishes to insert **a prescribed sign pair** along with both marks, the sufficient version of (6) must hold for all four pairs of choices in (2). The unsigned form suffices for the unrestricted tensor projection, because that proof requires some positive double-mark corner, with no prescribed signs. None of these criteria is asserted automatically for the least supports of an actual small-count sequence.

## 6. Checks

[DATA] [Finite checks](check_escaping_bands.py), seed 1157348, included 21,360 uniform error comparisons in 1,800 step columns on partial cyclic tables of orders 3 through 17. Orthogonal finite models gave 2,240 scalar product tail bounds and 5,000 rank-shift checks with a common singular basis in varying orders. These check normalizations and indices. The positivity under extraction and the general singular value argument remain hand proofs. For an obstruction using a common escaping interval on two synthetic marks see [Latin lifts §3](latin-lifts.md).

## 7. Repeated rectangles on the marked edges, in all three orientations

[JOINT CONSEQUENCE, provisional] Use p1157 [centre bands §§3–5](../centre-bands.md), where the clipping and two Cauchy estimates were developed for a different functional. In (1) or (2) we can require **at the same rank** an additional conclusion. Take only the partial Latin table of the edges with $U=1$. Choose any part as entries, and form its ordered rectangles on the two other parts. Write $m_\lambda$ for the number of these rectangles producing a given ordered quadruple $\lambda$ of entries. In **each** of the three orientations, for a common fixed $c>0$,
$$
          \sum_{\lambda:m_\lambda\ge cr}m_\lambda\ge cn^4,
          \qquad
          \sum_\lambda m_\lambda^2\ge c^2rn^4 .                    \tag{7}
$$
One may use only quadruples of four distinct entries. In particular with $\nu_i(U)=n^{-5}\sum_\lambda m_\lambda^2$ in orientation $i$ we must have $r=O(n\min_i\nu_i(U))$.

**Selecting the common band.** Work with the three bounded residual factors $P,Q,T$ of (5) after selecting one term, each of magnitude at most one, with $P$ angularly symmetric or antisymmetric up to vanishing mean square error. For their dyadic singular bands use subscripts $i,j,k$, starting with rank $2^i$ at band $i$. There is an index $i$ with
$$
                     |\mathcal T(P_i,Q,T)|\ge\kappa>0              \tag{8}
$$
along a further subsequence. Here is the selection argument to ensure the **same band** can be used in all orientations. For any set of indices $\mathcal I$ with $\max_{i\in\mathcal I}\|P_i\|_2^2=o(1)$ one has $\mathcal T(\sum_{i\in\mathcal I}P_i,Q,T)=o(1)$. Otherwise [matching scales §§2–3](../matching-scales.md) gives a positive fraction of columns with a fixed positive norm in some retained $P_i$, by using just these indices in the dyadic sum. The column spread and quantile argument on the full $P$ places a positive fraction of those witnesses in one retained index along a subsequence, a contradiction. This is the argument of centre bands (5). Now if $\gamma=\max_i|\mathcal T(P_i,Q,T)|$ tended to zero, the terms with energy greater than $\sqrt\gamma+1/n$ would together cost at most $\gamma/(\sqrt\gamma+1/n)$, and the rest have just been treated. This contradicts (5), proving (8).

Put $r_0=2^i$. In the expansion of (8), terms of width greater than fixed $H$ have total absolute value below $\kappa/2$ for large enough $H$, by [matching scales (8)](../matching-scales.md). Thus some single triple of nearby bands has a contribution bounded below. Applying matching scales (6) to each choice of operator factor gives a common lower bound for $\sqrt{r_0}\lambda_{2^i}(P),\sqrt{r_0}\lambda_{2^j}(Q),\sqrt{r_0}\lambda_{2^k}(T)$, where $\lambda_l(M)=\sigma_l(M/n)$. Taking the smallest of the three start ranks and the preceding half interval gives the common energy in §1 for these residuals. Here $r_0\to\infty$ by cut-smallness and $r_0\asymp r$ after the transfer back to the original matrices in §4.

To test entries in the first part, use $P_i$ as the entry band, leaving $Q,T$ whole. For entries in the second part, remove just the terms with $|j-i|>H$ from (8), expanding $T$ in the error estimate. Then sum $T$ back up on the remaining terms. This gives one $Q_j$ with $|\mathcal T(P_i,Q_j,T)|$ bounded below. For the third part instead discard $|k-i|>H$ and retain $Q$ whole. No column spread of $T$ is needed.

**Counting with the edge mark.** Permuting the parts, these choices give matrices $A(x,s),B(t,s),C(y,s)$ with row and column probability norms at most one, $|C|\le1$, $\lambda_1(B)\le C_0/\sqrt{r_0}$ and
$$
    \left|\mathbb E_{x,y,s}U(x,y) A(x,s)B(t(x,y),s)C(y,s)\right|
                    \ge\epsilon>0 .
$$
Here $t(x,y)$ is the actual entry, $U=0$ off the selected cells. Clip $B$ at $\pm a$ to get $V$. At fixed $s$ the selected cells inject into pairs $(x,t)$, so the change costs at most
$\mathbb E_s(\mathbb E_x|A|)(\mathbb E_t|B-V|)\le1/a$.
For $a\ge 2/\epsilon$ use Cauchy first over $y,s$ against $C$, and then over $x,x',s$ against $A(x,s)A(x',s)$. The second squared norm is at most one by the column bound. The four $U$ indicators remain inside the last expanded square and are independent of $s$. Thus
$$
      (\epsilon/2)^4\le n^{-4}\sum_\lambda m_\lambda
            \left|\mathbb E_s\prod_{d=1}^4 V(t_d,s)\right|.
$$
Replace the first factor by $B$. The cost is at most $a\mathbb E|B-V|$ by bounding the fourth factor by $a$, using at most $n$ lifts of any three entries, and the column bounds of the other two. Indeed one common row index and the three entries recover the rectangle by Latin uniqueness. For a sufficiently long fixed dyadic list starting at $2/\epsilon$ one can keep the cost below half the lower bound, since $\sum_a a(w-a)_+\le2w^2$. The chosen level is bounded by a fixed $a_*$.

Call the resulting averaged product $q'(\lambda)$. Its absolute value is at most $a_*^3$ and at fixed $t_2,t_3,t_4$ its mean square over $t_1$ is at most $C_0^2 a_*^6/r_0$ by the operator bound. Thus where $m_\lambda<\delta r_0$, the normalized weighted sum of $|q'|$ costs at most $C_0 a_*^3\sqrt{\delta}$ by Cauchy and $\sum m_\lambda\le n^4$. Choose $\delta$ small. The remaining positive contribution proves (7). Repeated row or column positions cost $O(n^3)$, and a repeated diagonal entry in an otherwise proper rectangle also costs $O(n^3)$ by Latin uniqueness. Discard these and take the minimum constant over the three choices. Nothing requires the three families of rectangles to be identical.

Consequently, a sequence of marks with $n\min_i\nu_i(U)=O(1)$ cannot satisfy the missing-count hypothesis on any positive-mass selector, even for one prescribed sign pair. More generally the common escaping ranks in the test need only be considered through each fixed multiple of $1+n\min_i\nu_i(U)$.

[DATA] The final part of [check_escaping_bands.py](check_escaping_bands.py) enumerated 45,969 ordered rectangles on the selected edges of 20 partial tables in three orientations. All 120 nonzero fourth-moment comparisons with clipping and 31,716 entry-operator tests passed in integer scaling. This verifies the finite inequalities on those inputs, not the asymptotic single-band selection.

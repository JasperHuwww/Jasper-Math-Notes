# Reversal of one copy of each block in a paired walk

[PROOF, provisional hand proof] This uses [grid transfer §§2–4](grid-transfer.md) to strengthen the test in [pair walk spectrum §§1–3,9](../pair-walk-spectrum.md). The first hypothesis is just $o(n^4)$ nine-point grids in a partial Latin square. We count walks with repetitions, without any randomness of the matching labels. The application at the half-density threshold is in §4.

## 1. Paired words and their reversal

Write $M_j$ for the partial permutation matrix from functions on $Z$ to functions on $X$ given by $(M_j v)(x)=1_{A_j}(x)v(P_j x)$ for label $j\in Y$. The parts all have size $n$. Use probability inner products on both sides. Adjoints are ordinary transposes, traces are ordinary unnormalized traces. All vectors are real.

Fix a word length $l\ge1$. Let $B_w$ be the product of $l$ matching matrices and adjoints with labels $w=(w_1,\ldots,w_l)$, in a fixed alternating order starting on a specified side. For the length-one test take $B_j=M_j$. For the length-two test one may take $B_{ij}=M_i^*M_j$. Use any weights $0\le p_w\le n^{-l}$, which may depend arbitrarily on the whole word. In particular these allow the restrictions of the two operators in pair walk spectrum. Define
$$
     L=\sum_w p_w B_w\otimes B_w,\quad Q_{uv}=B_u^* B_v,\qquad
     T=\sum_{u,v}p_u p_v Q_{uv}\otimes Q_{uv}^*.                     \tag{1}
$$
The sum includes both orders of $u,v$, so $T$ is self-adjoint. We do not assume it is positive semidefinite. Write $\widetilde T$ for the analogous matrix using $B_w^*$ in place of $B_w$. The norms of all three operators are at most one.

**Trace claim.** If the grid count is $o(n^4)$ then uniformly in the weights
$$
                  \operatorname{tr} T^{2m}=o(n),\qquad
                  \operatorname{tr} \widetilde T^{2m}=o(n)
                    \quad\text{for each fixed }m\ge2.              \tag{2}
$$

To see this, expand $\operatorname{tr}T^r$ for fixed $r\ge3$. There are $r$ consecutive blocks of $2l$ letters on each of two cycles. Each block on the second cycle has exactly the letters of the corresponding block of the first cycle, in reverse order. A letter means a named variable here, even if its value coincides with another's. The same letter pairs two triple positions across the cycles, and each cycle vertex variable pairs consecutive positions on that cycle. Thus the intersection graph of the formal triple positions consists of two disjoint cycles of length $2lr$ with a perfect matching of rungs. Each matrix product has nonnegative entries. The expansion is bounded by the unrestricted number of assignments divided by $n^{2lr}$.

This graph is nonplanar. Choose two rungs in the first block and one in each of the next two. The cyclic order of these four on one cycle is $1,2,3,4$ and on the other $2,1,3,4$. Here is an explicit subdivision. Discard all other rungs and suppress the intervening degree-two paths provisionally, naming the two cycles $a_1,a_2,a_3,a_4$ and $b_2,b_1,b_3,b_4$ with rungs $a_i b_i$. Delete the first-cycle edge $a_1 a_2$ and suppress $a_1,a_2$. The remaining graph is $K_{3,3}$ on parts $\{a_4,b_2,b_3\}$ and $\{a_3,b_1,b_4\}$. In the original graph one simply omits the corresponding path.

The graph has $4lr$ nodes, $6lr$ variables and connected counting scale $n^{2lr+1}$. A positive lower bound at this scale would give positive $J$ at any branch table by grid transfer §4. In the walk problem each node table is exactly the original partial Latin square up to permuting coordinates. The argument in that section can use the full domain at every role without requiring distinctness of the values. Reindexing the paths leaves the chosen branch table unchanged. Thus the original square would have $\Omega(n^4)$ genuine grids. This proves (2). The same proof gives the odd trace bound for $r\ge3$, though we only need the fourth power.

## 2. A one-sided test for averaged squares

For probes $u_k,v_k$ on the output and input sides respectively with probability norms at most one, put
$$
  P=\mathbb E_k\sum_w p_w|\langle u_k,B_w v_k\rangle|^2,\qquad
  D_v=\mathbb E_{k,k'}\langle v_k,v_{k'}\rangle^4
$$
and similarly for $D_u$, with independent draws from any common law of the probe index. Then
$$
       \boxed{\quad P^8\le\min\{\operatorname{tr}(T^4)D_v,\
                              \operatorname{tr}(\widetilde T^4)D_u\}.\quad} \tag{3}
$$
This is a finite inequality. Set $V_k=v_k\otimes v_k$, $U_k=u_k\otimes u_k$. By Cauchy,
$$
  P^2\le\mathbb E_k\|LV_k\|^2
       =\mathbb E_k\langle V_k,T V_k\rangle.
$$
Indeed $L^*L$ would normally give $Q_{uv}\otimes Q_{uv}$. The second scalar $\langle v_k,Q_{uv} v_k\rangle$ is unchanged on transposing $Q_{uv}$. This is an equality on the displayed probes, not a matrix identity. Two more applications of Cauchy give
$$
  P^4\le\mathbb E_k \langle V_k,T^2 V_k\rangle
       =\operatorname{tr}(T^2 W_v),\qquad
  W_v=\mathbb E_k |V_k\rangle\langle V_k|.
$$
Use Hilbert–Schmidt Cauchy and $\operatorname{tr}(W_v^2)=D_v$ to obtain (3). Apply the same proof to $L^*$ for the other side.

One has $D_v\le\|\mathbb E_k|v_k\rangle\langle v_k|\|_{\rm op}$ by dropping two powers, taking the squared trace moment of the covariance and using trace at most one. Under grid scarcity it follows that $P=o(1)$ as soon as **one** fourth moment is $O(1/n)$. Even this may be relaxed to vanishing spectral mass at every sublinear rank on one side.

In detail, let $v_k$ be the columns of an $n$ by $n$ matrix $V$ and take $k$ uniform. The covariance has eigenvalues $\sigma_i(V/n)^2$. Write $\tau=\operatorname{tr} T^4$ and let $V_0,V_1$ be the leading $a$ singular terms and the remainder. Both have column norms at most one by projection on the left. The first contribution to $P$ is at most the energy of the head and the second is bounded by (3), giving
$$
          \sqrt P\le
             \left(\sum_{i\le a}\sigma_i(V/n)^2\right)^{1/2}
                      +\left(\frac{\tau}{a+1}\right)^{1/16}        \tag{4}
$$
for $a<n$. Use the triangle inequality in the weighted $L^2$ space on $(k,w)$. In particular when $\tau=o(n)$ and $P$ has positive lower limit, some fixed positive amount of energy lies on $O(1+\tau)$ singular ranks. Both sides satisfy their own version of this conclusion. A positive amount alone is weaker than capturing the entire energy.

## 3. Other consequences for the spectrum

Let $S$ exchange the two factors on the input tensor square. It commutes with $L^*L$. Under the same grid hypothesis,
$$
            \operatorname{tr}\big(S(L^*L)^m\big)=o(n)
                         \quad(2lm\ge3).                          \tag{5}
$$
In this expansion the two copies have identical letter order and the switch connects the two paths at opposite ends. There is one cycle of length $4lm$ with $2lm$ rungs joining antipodal positions. Keeping any three rungs gives a subdivision of $K_{3,3}$, with branch nodes in their alternating order on the cycle. Use the same nonplanar argument with normalization $n^{-2lm}$. When $l=m=1$, the unrestricted numerator counts closed walks with two letters repeated in the same order. Equal letters cost $O(n^2)$ and distinct letters give intercalates with bounded ordering multiplicity. Thus (5) holds here too if there are $o(n^3)$ intercalates. Grid scarcity by itself is insufficient in this last case by [grid transfer §5](grid-transfer.md).

For $L$ self-adjoint obtained by a symmetric pair weight on words $M_i^*M_j$ or $M_i M_j^*$, the same proof applies to $\operatorname{tr}(S L^r)$ with $2r$ letters for every $r\ge2$. The preceding intercalate exception applies to $r=1$. The difference of the two trace moments on symmetric and antisymmetric sectors equals the trace with this switch. In particular with $R_m=\operatorname{tr}[(L^*L)^m]$, the argument of [pair walk spectrum (17)](../pair-walk-spectrum.md) can use only the symmetric sectors since all probes are tensor squares. It yields
$$
          P^{2m}\le \tfrac12\big(R_m+\operatorname{tr}(S(L^*L)^m)\big)
                                      \sqrt{D_u D_v}.
$$
The two restrictions of $L$ between symmetric spaces have the same nonzero squared singular spectrum on their input and output sides. The $o(n)$ difference in (5) is useful at linear trace scale only. Formula (3) does not lose a linear-order term even when $R_2$ itself is linear.

There is also a signed adjacency matrix version. Let $\Gamma$ on the $n^2$ pairs $(x,z)$ have entries $1/n$ if $L_E(x,z')=L_E(x',z)$ are both defined, and zero otherwise, where $L_E$ is the entry function of the square. For any odd $r\ge3$,
$$
                         \operatorname{tr}(\Gamma^r)=o(n).          \tag{6}
$$
The two tracks of the walk switch at every step. Odd length again produces a cycle of length $2r$ with $r$ antipodal rungs. At $r=3$ this is the grid itself. The same absolute trace bound holds with arbitrary entry weights of modulus at most one multiplying these entries. In particular for the symmetric unweighted matrix the spectra at positive and negative values away from zero have the same limiting test integrals in units of $n$. Indeed the operator norm is at most one by the degree bound and $\operatorname{tr}\Gamma^2\le n$. For a continuous odd test vanishing near zero divide by $x^2$, approximate the resulting continuous odd function uniformly by odd polynomials, and apply (6). The approximation error is bounded by the tolerance times $n$.

## 4. Half-density application

Take the tripartite half regime with $N=o(n^3)$ unordered four-edge witnesses from [half cap §7](../half-cap.md). The angle flips there imply $o(n^4)$ grid count. In detail the six cells of [joint box labels (4)](joint-box-labels.md) give three flips in the $XY$ projection at symbols $t,z,v$. Each of the three unoccupied-in-the-pattern pairs $(p,e),(x,s),(y,b)$ must have shadow sign opposite to each of the other two. Thus one flip fails. Each failed angle has at most $O(n)$ completions by propagation along the remaining four-cycle, as in joint box labels §3. Only $o(n^3)$ angles fail. The intercalate hypothesis in §3 is also satisfied since every intercalate is a four-edge witness.

Consider either hypothesis A or B in [pair walk spectrum §1](../pair-walk-spectrum.md) and its signs $f,h$. Under A take $\tau=\operatorname{tr}T^4$ for the restricted one-letter walk there, and under B take it for the two-letter walk on $Z$. In both cases $\tau=o(n)$ unconditionally under these hypotheses. Write $T_f(r),T_h(r)$ for the squared singular tails at rank $r$ as in that note, distinct from the operator $T$. Then
$$
       \boxed{\quad 1+\tau=o(r),\ r\le n
                    \quad\Longrightarrow\quad T_f(r)+T_h(r)=o(1).\quad} \tag{7}
$$
In B one may instead use the two-letter walk on $X$. In particular both signs have all but vanishing energy on **some sublinear number of singular modes**. No assumption on the number of large singular values of $L$ is needed here.

For the proof take a separated cutoff $a\le r$ with $1+\tau=o(a)$ and
$\sqrt a\max(\sigma_{a+1}(f/n),\sigma_{a+1}(h/n))=o(1)$ by the dyadic argument of pair walk spectrum §3, between $\sqrt{(1+\tau)r}$ and $r$. Use the residual probes in §§3.1–3.2 of that note. Their norms are at most one, and the input fourth moment is at most the squared next singular value, hence at most $1/(a+1)$. By (3) their $P$ tends to zero. Under A the selected pairs of positive density give absolute inner products $T_f(a)/2+o(1)$ in mean absolute error. Under B the selected triples have absolute inner products $T_h(a)/4+o(1)$ there. Thus the relevant tail vanishes. The common-tail comparison in that note, (6) in A and §4 in B, gives the other tail, and monotonicity finishes the proof. Only the residual transfer and norm comparisons from that note are used in this application, not its conditional rank conclusion.

Since the cuts force each fixed singular mode to vanish, $\tau$ must diverge under either hypothesis. Otherwise on a bounded subsequence we could choose $r\to\infty$ slowly enough to retain negligible energy in the head as well, a contradiction. This leaves an intermediate rank range and does not establish a strict half-density gap.


## 5. Finite checks

[DATA] [check_crossed_spectrum.py](check_crossed_spectrum.py), seed 1157246, used integer arithmetic on 40 full and thinned cyclic tables of orders two to five. The tests used both starting sides, word lengths up to three, weights in $\{0,1/2,1\}/n^l$ and ternary real probe entries. Both sides of (3) and the symmetric-sector bound for $m=2$ passed on 160 families, of which 156 had $P>0$. There were 1,320 tensor-square identity comparisons, 320 fourth trace and switch tests with 4,564,060 grouped terms in the fourth traces, and 80 independent odd trace checks for $\Gamma$ with 4,334 total ordered three-step returns including degeneracies. Suppressing degree-two vertices after the stated deletions gave $K_{3,3}$ in all 56 graphs with $1\le l\le8,\ 3\le r\le9$. This checks normalizations and finite identities. The limiting statements use the hand proofs.

## 6. Uniform operator bounds outside a common subspace

[PROOF, finite] A stronger way to use (3) is to choose the probes successively. Take any finite distribution of real matrices $B_w$ and define $L,T,\widetilde T$ by (1) with its probabilities. No positivity or permutation property is needed for (3), which is algebraic. Given $\epsilon>0$ there is an input space $V_\epsilon$ of dimension at most $\epsilon^{-16}\operatorname{tr} T^4$ such that
$$
          \mathbb E_w|\langle u,B_w y\rangle|^2
             \le\epsilon^2\|u\|^2\|y\|^2
                \quad(y\perp V_\epsilon,\ \text{every }u).          \tag{8}
$$
There is an output space $U_\epsilon$ with the analogous property for $u\perp U_\epsilon$, of dimension at most $\epsilon^{-16}\operatorname{tr}\widetilde T^4$. Only one perpendicularity is required.

Start with zero space. While (8) fails choose violating unit vectors $u,y$ with $y$ perpendicular to the current space, and adjoin $y$ to that space. After $m>0$ choices the uniform law on them gives $P>\epsilon^2$ and $D_y=1/m$ by orthonormality. Thus $m<\epsilon^{-16}\operatorname{tr}T^4$ by (3). This proves the assertion. The output version uses transposes.

In particular, take a random index $w$ mapping to a **uniform** matching label $i$, and any fixed family of signed partial matchings $B_w$ with $|B_w|\le M_i$ entrywise. Bounds for both dimensions use the same
$$
       \tau_*=\max(\operatorname{tr} T_0^4,
                      \operatorname{tr}\widetilde T_0^4),           \tag{9}
$$
where subscript zero denotes the original unsigned family $M_i$ with weights $1/n$. Indeed taking entrywise absolute values in (1) gives $|T|\le T_0$ and likewise on the dual side, which suffices term by term in each fourth trace. Thus $\tau_*=o(n)$ when there are $o(n^4)$ grids. The spaces may depend on the signed family. Signs chosen separately for every probe at every **entry** would not give this assertion.

For the original unsigned family, dualizing in the matching label gives an equivalent bound for the trilinear form
$$
         \mathcal L(a,b,c)=n^{-2}\sum_{(x,i,t)\in E}a(x)b(i)c(t).
$$
Permute the three parts and choose a space at each part by (8). Then $|\mathcal L|\le\epsilon$ for probability unit vectors whenever **any one** of them is perpendicular to its space. Replacing all three by their projections costs at most $3\epsilon$ by telescoping. Thus grid scarcity permits approximation of this form in the norm obtained by taking the supremum over three unit vectors, using sublinear dimension on each axis with error tending slowly to zero. This does not give approximation in Frobenius norm. Each axis uses its corresponding trace in (9).

## 7. A common space for products of transported signs

[PROOF] Continue with $w\mapsto i$ uniform and $B_w(x,P_i x)=c_w(x)$ on $A_i$, $c_w(x)\in\{-1,1\}$. Write $\lambda_F=\|f/n\|_{\rm op},\lambda_H=\|h/n\|_{\rm op}$ for the two cut errors in operator form. Take an arbitrary pair of sign vectors $u,v$. For a subset $R$ of indices and scalar signs $s_w$ put
$$
 d=\Pr(w\in R),\qquad
 e=\mathbb E_w1_R(w)\mathbb E_x1_{A_i}(x)
        |u(x)-s_w c_w(x)v(P_i x)|^2 .
$$
For the two spaces from (8) one has, simultaneously for all these choices,
$$
 \begin{split}
 \tfrac d2\,\operatorname{dist}(v,V_\epsilon)
                   &\le\epsilon+\sqrt{d e}+\lambda_H/2,\\
 \tfrac d2\,\operatorname{dist}(u,U_\epsilon)
                   &\le\epsilon+\sqrt{d e}+\lambda_F/2.             \tag{10}
 \end{split}
$$
Indeed, for a nonzero residual take $y$ to be the normalized projection of $v$ on $V_\epsilon^\perp$. On selected indices,
$s_w\langle u,B_w y\rangle$ differs from $\langle H(i,\cdot)v,y\rangle$ in aggregate by at most $\sqrt{de}$ by Cauchy. The selected average of the first quantity has absolute value at most $\sqrt d\,\epsilon$ by (8). In the second one replace $H$ by $1/2$ at cost at most $\lambda_H/2$ by the matching-label marginal and the probability unit norm of $v y$. The remaining average is $d\langle v,y\rangle/2$. This gives the first line. Use the same argument with the normalized residual of $u$ on the output side and mask $F$ for the second. There is no assumption on entries of residual vectors.

Let $u_k,v_k$ be any sign families on $X,Z$ indexed by $k\in Y$. Let $S_w\subseteq Y$ be sets on which the transport above holds with scalar signs $s_{wk}$ and mean squared error $\zeta$, averaging over all $w,k,x$ with the two indicators $1_{k\in S_w}1_{x\in A_i}$ included. Apply (8) both to $B_w$ and to $M_i$, and sum the two input spaces, likewise the two output spaces. The resulting spaces $V,U$ each have dimension at most $2\epsilon^{-16}\tau_*$. For an ordered tuple $\mathbf k=(k_1,\ldots,k_b)$ let $v_{\mathbf k}=\prod_a v_{k_a}$ and similarly $u_{\mathbf k}$, taking pointwise products and allowing repetitions. Then for **every** $b\ge1$,
$$
 \mathbb E_w\,n^{-b}\sum_{\mathbf k\in S_w^b}
       \big(\operatorname{dist}^2(v_{\mathbf k},V)
                       +\operatorname{dist}^2(u_{\mathbf k},U)\big)
        \le 4\epsilon+4\sqrt{b\zeta}+\lambda_H+\lambda_F.          \tag{11}
$$
For fixed $\mathbf k$ take as $R$ the indices having all its entries in $S_w$. Multiply the $b$ scalar signs. The row multiplier is $c_w$ for odd $b$ and one for even $b$. A product sign error requires a factor error, hence the mean over $\mathbf k\in Y^b$ of the resulting $e$ is at most $b\zeta$. Average (10), using that each distance is at most one. This proves (11), including the use of one pair of spaces over all degrees.

Under A use $w=i$ and $c_w=1$ with $S_i$ the selected probes. Under B take $w=(i,j)$ uniform, $S_{ij}$ the third labels of selected ordered triangles, and
$$
              c_{ij}(x)=-f_j(x)h_j(P_i x).
$$
Both choices have $u_k=f_k,v_k=h_k$ and $\zeta=o(1)$ by [pair walk spectrum (1),(7)](../pair-walk-spectrum.md). For B this uses the whole-matching identity, and also works for a positive-density list satisfying just that identity. Thus the unrestricted one-letter trace (9) works in both cases.

Suppose $\mathbb E_w|S_w|/n\ge\alpha>0$ and $1+\tau_*=o(r)$ with $r\le n$. Choose $\epsilon$ tending to zero slowly enough that the two dimensions are at most $r$. In the half regime, (11) gives $o(1)$ for each fixed $b$. A positive fraction of $w$ have $|S_w|\ge\alpha n/2$. For all but a vanishing fraction of these, the left side conditional on $w$ still tends to zero after replacing $n^b$ by $|S_w|^b$, for each fixed $b$. Choose one such $w$ by slow diagonalization. Thus on a **single linear-sized label set** all fixed degrees of products lose vanishing energy in the same spaces, on both sides. Density of the original relation alone does not ensure the common-neighbour mass of every tuple is positive.

For degree one this also yields (7) for the full adjacent signs, now using (9) in A or B. Indeed the rank-$r$ estimate on the selected set suffices at any common separated rank $a$ with $1+\tau_*\ll a\le r$ and $(1+\tau_*)/a\to0$, by first applying (11) with a still smaller rank $r'$ satisfying $1+\tau_*=o(r')$ and $r'=o(a)$. The restriction of each global head of rank $a$ still has rank at most $a$. The restricted global residual has normalized operator norm at most $\sigma_{a+1}$ and is approximated with vanishing error by a matrix of rank at most $a+r'$ by subtracting the restricted head. Its energy is therefore at most $(a+r')\sigma_{a+1}^2+o(1)=o(1)$ by singular-value truncation. By [one product (4)](one-product.md) the residual column energies are constant in mean absolute error across the entire label axis. Hence its full energy vanishes as well. Choose $a$ by the same dyadic argument as in §4. The restricted estimate (11) itself requires no separated cutoff or projected angle lemma.

[DATA] [check_transport_spaces.py](check_transport_spaces.py), seed 1157247, tests the signed extension. Integer matrices and rational arithmetic gave 96 trace domination checks, 265 orthogonal selections with the moment bound after each step, 7,620 sign products of degrees one to four, and 217 nontrivial residual mask comparisons. The greedy search in the script uses only residuals arising from the finite lists. The assertion for every direction in (8) uses the proof in §6. The sparse representation available on the single-scale reduction is treated in [sparse columns](sparse-columns.md).

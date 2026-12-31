# Arbitrary linear mixtures of matching matrices and a tree comparison

[PROOF, provisional hand proof] The following argument extends [Catalan moments](latin-catalan.md) to arbitrary orthogonal restrictions in the label space. Those restrictions need not leave matching matrices on individual labels. The only analytic estimates used below are proved here apart from elementary matrix norm facts. See [the projection test](latin-projection-test.md) for the application.

## 1. Framework

Take partial Latin tensors with two parts $X,Y$ of size $n$ and $O(n)$ labels. Write $A_s:X\to Y$ for the matrices with entries of size at most $B/\sqrt n$ on the actual matchings, using complex coordinate spaces. Suppose the ordinary incidence statistic satisfies $\nu=\mathcal N_E/n^5=o(1)$. For any contraction $R$ with label rows put
$$
      B_l=\sum_s R_{sl} A_s,\qquad
      \Phi(U)=\sum_l B_l U B_l^*,\qquad
      \Phi^*(W)=\sum_l B_l^* W B_l .                              \tag{1}
$$
In the application $R$ is a matrix of orthonormal columns. Uniformly
$\|\Phi(I)\|,\|\Phi^*(I)\|\le C$, where we may take $C=\max(1,B^2)$. This follows from contraction in the label slot and the diagonal bounds on the original squared sums. Use $\tau$ for the normalized trace on any square matrix space.

Fix any finite list of $b$ by $b$ matrices $D_j$ with
$\sum D_j^*D_j=\sum D_jD_j^*=I$. With independent standard **real** Gaussian variables, define
$$
 G=\sum_{l,j}g_{lj}B_l\otimes D_j,\qquad
 C_{lj}=\begin{pmatrix}0&B_l\otimes D_j\\B_l^*\otimes D_j^*&0\end{pmatrix},
 \qquad H=\sum_{l,j}g_{lj}C_{lj}.                                 \tag{2}
$$
Write $i=(l,j)$. On the Hilbert space of square summable functions on finite words in these indices, let $L_i$ prepend $i$ to a word. Form the self-adjoint operator
$$
                  H_0=\sum_i C_i\otimes(L_i+L_i^*) .
$$
Let $\mathcal V$ denote compression to the empty word. Since the $L_i$ are isometries with orthogonal ranges, $\|\sum_i C_i\otimes L_i\|^2=\|\sum_i C_i^2\|\le C$, so $\|H_0\|\le2\sqrt C$.

For every fixed integer $h\ge0$,
$$
            \mathbb E\tau(H^h)=\tau\mathcal V(H_0^h)+o(1),          \tag{3}
$$
uniformly over the contractions $R$. In particular no rate of octahedron decay relative to a power of $\log n$ is needed.

## 2. A four-vertex contraction with arbitrary operators on the six edges

At each vertex of $K_4$ take a copy of the coefficient tensor $(A_s)_s$, allowing permutations of its slots and complex conjugation. Join slots along each edge by any matrix of operator norm at most one, of compatible dimensions. The absolute value of the scalar contraction is
$$
                         O_B(n\,\nu^{1/4}).                       \tag{4}
$$
This strengthens the path step in [Catalan moments §2](latin-catalan.md). For clarity, contraction here means summing the products of the four array entries and the six edge matrix entries over the twelve half-edge indices. Transposes and conjugates preserve the required norms.

Choose one external vertex. Absorb the three incident edge operators into its tensor. Its squared Euclidean norm is at most $B^2 n$. Cauchy in the three indices meeting this tensor leaves the squared norm of the open triangle. Double the triangle with its conjugate, summing the external indices. The three resulting matrices are of the form
$$
       L_{xx',yy'}=\sum_z A(x,y,z)\overline{A(x',y',z)}
$$
with slots permuted. The other three edges become operators $J\otimes\bar J$ of norm at most one. Thus the squared norm of the open triangle is at most $\|L_1\|_2\|L_2\|_4\|L_3\|_4$ by trace Hölder, with Schatten norms here. Each $\|L\|_4^4\le B^8 n\nu$ by the cube expansion of [Latin tensor norms (1)](latin-tensor-norms.md). Each $\|L\|_2^2\le B^4 n$ by flattening on the external coordinate. Indeed its incident slices are disjoint, of squared norm at most $B^2$, and the sum of those norms is at most $B^2n$. This proves (4). Absorbing the three external operators at the external vertex leaves all three doubled matrices in their original coordinates.

## 3. Uniform control of large singular values

For $Z=\sum_l g_l B_l$ with independent real standard Gaussians, for every integer $h\ge1$,
$$
                      \mathbb E\tau |Z|^{2h}\le (2h-1)!!\, C^h.    \tag{5}
$$
To check this, use its Hermitian block dilation $J=\sum g_l U_l$, with $\sum U_l^2\le C I$. Gaussian integration by parts gives
$$
   \mathbb E\operatorname{tr}J^{2h}
       =\sum_{d=0}^{2h-2}\mathbb E\sum_l
                   \operatorname{tr}(U_l J^d U_l J^{2h-2-d}).
$$
For $h>1$ diagonalize $J$. Bound each absolute eigenvalue product by the weighted arithmetic mean of the two $(2h-2)$nd powers with weights $d/(2h-2)$ and $1-d/(2h-2)$. Sum against the squared entries of $U_l$. The inner sum is bounded by $C\operatorname{tr}J^{2h-2}$, also for $h=1$ directly. Iterate and use the equality of normalized even traces.

In a normalized trace of a word of length $2h$ in such matrices and their adjoints, replacing any fixed list of factors by their singular value truncations at height $M$ costs $O_{h,C}(1/M)$ in expected absolute error for $M\ge1$. Indeed the normalized Schatten $2h$ moment of a discarded part is at most $M^{-2h}\mathbb E\tau |Z|^{4h}$. Apply Hölder to matrices and then to expectations. Neither independence of the factors nor an operator norm bound on the untruncated matrices is necessary.

## 4. Proof of the tree comparison

Odd moments in (3) vanish on both sides. At even order $2h$, integration by parts pairs the first Gaussian factor successively with each other position. Iteration expresses the expected trace as a sum over pairings with equal indices on each pair, with **no** distinctness conditions on indices of different pairs. The terms of $\mathcal V(H_0^{2h})$ are precisely the noncrossing pairings of this sum. Indeed a walk beginning and ending at the empty word adds letters and removes the last added unremoved letter, with a matching index at each return. This works also when several pairs carry the same index.

For a crossing pairing, fix the auxiliary choice $j$ for each pair and choose two alternating pairs. Each of the two diagonal blocks of the scalar trace gives a cyclic word in the $B_l,B_l^*$ with the auxiliary trace in the $D_j,D_j^*$ factored out. For **each other pair** use its own independent matrix $Z$ from §3 at its two occurrences, with the adjoint taken where indicated. This reproduces the index identification by second moments. Apply the truncation in §3 to these other positions only, leaving the two chosen pairs summed exactly. To justify the error bound before making those two sums, represent the two chosen pairs also by independent Gaussian matrices, leave them untruncated in the telescoping estimate, and then integrate them out.

Condition on all the truncated matrices. The four intervening paths now supply fixed matrices, with total product of operator norm bounds at most $M^{2h-4}$. The two pairs of $l$ indices link the opposite vertices of this four-cycle. Expanding (1) gives an edge matrix on each such link of the form $RR^*$, $RR^{\mathsf T}$ or a conjugate, hence a contraction. By (4), after normalization the contribution is $O_B(M^{2h-4}\nu^{1/4})$. Taking $n$ large first and $M$ large second proves (3). The auxiliary choices and the number of pairings are bounded in terms of the fixed test only.

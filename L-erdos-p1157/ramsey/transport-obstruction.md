# Arbitrary lists of comparisons on signed partial matchings

[JOINT PROOF, provisional hand proof for review] This extends [tensor packing §§1–5](../tensor-packing.md) by the parallel p1157 session, using its finite tensor inequality. The new point is to keep every separated spectral band on the original system, transport each band into a sparse dictionary and trim the resulting frames **separately**. No symmetry of the list, block reduction, or common single scale for the entire matrices is needed.

## 1. Statement

Let $U=(u_k(x)),V=(v_k(z))$ be any two sign matrices of shadows in the tripartite half regime of [half cap §7](../half-cap.md). Each is a sign matrix on an ordered pair of parts, with arbitrary reindexing. Their column indices $k\in[n]$ are identified by an arbitrary fixed bijection. The matrices may be the same, and may even belong to different hosts of the same order. Assume the four-edge witness counts are $o(n^3)$ in both. Put $R=1+N_U/n^2$ using just the host of $U$. Throughout, inner products of functions use probability, matrix actions and traces use ordinary sums, and the singular energies of an array $D$ refer to the ordinary matrix $D/n$.

Draw an index $w$ from a finite law independent of a uniform $k$. It supplies a partial bijection $P_w$ from the output side $X$ to the input side $Z$ with domain and range indicators $a_w,b_w$. Put $M_w y(x)=a_w(x)y(P_w x)$ with zero padding, and $B_w=\operatorname{diag}(c_w)M_w$ for arbitrary prescribed signs $c_w(x)$ on the domain. Use the following hypotheses with fixed $\rho>0$ and $C<\infty$.
$$
\begin{split}
 \Pr(P_w x=z)&\le C/n \quad\text{for every }x,z,\\
 \sup_{\|g\|_2\le1}\mathbb E_w|\langle a_w-\rho,g\rangle|
  +\sup_{\|h\|_2\le1}\mathbb E_w|\langle b_w-\rho,h\rangle|&=o(1).
\end{split}                                                        \tag{1}
$$
In the first line the map must be defined. Use the unsigned crossed operators of [crossed spectrum (1)](crossed-spectrum.md) for this law of $M_w$. Explicitly
$$
     T_0=\mathbb E_{w,w'} (M_w^*M_{w'})\otimes(M_{w'}^*M_w),
     \qquad \tau_U=\operatorname{tr}(\widetilde T_0^4)
$$
where $\widetilde T_0$ uses $M_w^*$ in place of $M_w$, so acts on $X^2$. Suppose
$$
                        (1+\tau_U)R=o(n).                         \tag{2}
$$

**Claim.** For any selected incidence set $I(w,k)\in\{0,1\}$ and scalar signs $s_{wk}$,
$$
 \mathbb E_{w,k}I(w,k)\|a_w u_k-s_{wk}B_w v_k\|_2^2=o(1)
                  \quad\Longrightarrow\quad
                    \mathbb E_{w,k} I(w,k)=o(1).                   \tag{3}
$$
The row sign can vary with $w,x$, the scalar sign with $w,k$. They cannot jointly encode an arbitrary function of $w,x,k$. The dual statement uses $R$ of the other host and the input fourth trace.

For the matching at a uniform label $i$ and $U=f,V=h^\top$, if $N=O(n^2)$ this gives
$$
  \lim_{\epsilon\downarrow0}\limsup_n \mathbb E_i
       \max_{c\in\{\pm1\}^{A_i}}\frac1n
       \#\left\{k:\min_{\sigma=\pm1}\frac1n
              \#\{x\in A_i:f(x,k)h(k,P_i x)\ne \sigma c(x)\}
                                  \le\epsilon\right\}=0 .          \tag{4}
$$
Indeed select a maximizing sign pattern at each $i$ on a contrary subsequence and let the tolerance decrease slowly. The claim excludes concentration near any bounded number of such patterns per pivot. In particular even the **unsigned choice of agreement or opposition** of two matched product profiles has vanishing near-perfect frequency. The stronger point about (4) is the freedom to choose the centre. It does not bound all correlations away from one by a single uniform constant on all but a vanishing fraction. Nor does it give vanishing bias at smaller fixed levels.

## 2. Transfer through common separated cutoffs

Suppose $\mathbb E I\ge\alpha>0$ and the error in (3) vanishes. Here and below pass to subsequences as needed. A rank $l$ is common separated if $\sqrt l$ times either next singular value tends to zero, with the convention of zero after rank $n$. Zero and $n$ are allowed. For any two ranks with diverging ratio a common separated cutoff exists in between, by summing $l(\sigma_{l+1}(U/n)^2+\sigma_{l+1}(V/n)^2)$ over dyadic indices and using disjoint preceding blocks. One can first remove a diverging factor from either end provided a diverging ratio remains.

Take a finite list of such cutoffs from zero to $n$. Denote corresponding bands of $U,V$ on the original scale by $D,E$, respectively, with columns $D_k,E_k$. All their row and column norms are at most one by orthogonal projection. The same is true of heads and tails. By the projected angle argument of [one product §2](one-product.md), the squared column norms of each band are equal in mean absolute error to its energy, and likewise on rows. Also each band is antisymmetric on its matched transpositions up to vanishing mean square error. For the latter use the head estimate before (4) of that note at both endpoints and subtract.

Every band satisfies
$$
            \mathbb E_{w,k} I(w,k)
                   \|a_w D_k-s_{wk}B_w E_k\|_2^2=o(1).             \tag{5}
$$
Indeed for a head of rank $l$, at fixed $w$ mask the columns by $I(w,k)$ and multiply the second array's columns by $s_{wk}$. The difference of the two masked heads after the domain restriction and signed partial permutation has rank at most $2l$. Pair it with the full difference minus the two tails. Its normalized Frobenius norm is at most that of the full difference plus $\sqrt{2l}$ times the sum of the two next singular values. Use nuclear/operator duality as in [pair walk spectrum §3.1](../pair-walk-spectrum.md). Average the squares and subtract the two heads.

We also have
$$
 \mathbb E_{w,k}\left|\langle a_w,D_k^2\rangle
                           -\rho\|D_k\|^2\right|=o(1),             \tag{6}
$$
and similarly for $b_w,E_k$. To see this replace $D_k^2$ by $D_k u_k$ against any column weights depending on $w,k$ of modulus at most one. At fixed $w$ the head below the band has rank at most its lower cutoff, and pairs against a band of operator norm at most the next singular value there in normalized units. For the tail after the band use the upper cutoff on the band and the operator bound on the tail. The row mask and column weights preserve these bounds if placed on the low-rank factor. Both costs vanish by separation. The replaced product has norm at most one for each $k$, so (1) applies and $\langle D_k,u_k\rangle=\|D_k\|^2$. Arbitrary column weights permit the absolute value. Combining (5), (6), and column norm spread shows the two energies of each band differ by $o(1)$.

For completeness there are at most $C/(\rho\alpha)$ positive limiting bands in any such list. For fixed $k$ write $d_k=\mathbb E_w I(w,k)$ and $L_k=\mathbb E_w I(w,k)s_{wk} B_w$. Its entries have modulus at most $C/n$ and the sum of their absolute values is at most $n(\rho d_k+o(1))$ uniformly by (1) with the constant test. On a band of energy tending to $\mu>0$, equations (5)–(6) give
$$
            \langle D_k,L_k E_k\rangle=\rho d_k\mu+o_{L^1(k)}(1).
$$
Normalize the two vectors by their norms. For typical $k$ the normalized vectors are orthonormal across bands on either side. Their rank-one products are orthonormal in Hilbert-Schmidt norm. Hence for $q$ positive bands, $q\rho^2d_k^2\le C\rho d_k+o(1)$ in mean positive excess. Average and use Jensen.

Choose a maximal list of positive limiting bands, allowing all subsequences, as in [band quotient §7](../band-quotient.md). Each band has a common scale $s$ for the two sets of squared singular values. Indeed use the median of the combined mass inside this band. Positive mass arbitrarily far away on the multiplicative scale would allow another separated split with positive masses on both sides, contrary to maximality. This gives tightness on $[s/H,Hs]$ as $H\to\infty$ for each band. In decreasing order **within the band**, the energy in the first $o(s)$ positions also vanishes. To see this first ignore the small mass at original indices below $s/H$, and bound each remaining squared singular value by $H/s$. Each scale diverges by the shadow cut. We do not restrict the host to a block.

## 3. Sparse approximation of a band

Fix one positive band. Let $K=\{k:d_k\ge\alpha/2\}$, of density at least $\alpha/2$. We first justify the use of unbounded band entries on $K$. With $J_k(x)=\mathbb E_w I(w,k)a_w(x)$, (1) gives
$\|J_k-\rho d_k\|_2=o(1)$ uniformly in $k$ by duality. From (5), contraction and the atom bound in (1), every set $A$ of $(x,k)$ satisfies
$$
   \mathbb E_{x,k}1_A J_k(x) D_k(x)^2\le 2C\Pr(A)+o(1).            \tag{7}
$$
Indeed for fixed $x,k$ the expectation of the square of $B_w E_k$ at $x$ is at most $C\|E_k\|^2$. By (6), $\mathbb E_{x,k}(J_k-\rho d_k)D_k^2=o(1)$. The positive part is negligible by (7) on $J_k>\rho d_k+\xi$ and costs at most $\xi$ elsewhere. Let $\xi$ decrease. Thus the negative part is negligible too. On $K$ we can therefore replace $J_k$ by $\rho d_k$ in (7) and obtain uniform integrability of the squares. In particular for sufficiently large fixed $M$, clipping $D$ to $[-M,M]$ costs $o(1)$ in normalized mean square on $K$. In detail take $A$ where $k\in K,|D|>M$. Its mass is bounded by the energy there divided by $M^2$, which can be absorbed as soon as $2C/M^2<\rho\alpha/2$. The same applies to $E$ by transposition.

For any fixed accuracy, the columns of $D$ on $K$ admit the sparse conclusion of [sparse columns §§2–3](sparse-columns.md) with $O(s)$ dictionary vectors, bounded sparsity and bounded coefficient absolute sum. Here are the details of the changes. Discard $o(n)$ probes from $K$ so the errors in (5) averaged over $w$ and the clipping errors above are uniformly vanishing there. Use the adjoint matching and arbitrary residuals $r_k=(I-\Pi_{W_k})D_k$ on a subset of the remaining probes of size at least $\beta n$, with $\|r_k\|\ge\theta>0$. Then
$$
     (\mathbb E_w|\langle E_k,B_w^* r_k\rangle|^2)^{1/2}
                         \ge \rho d_k\|r_k\|^2-o(1).
$$
In fact (5) reduces the selected signed average to $\mathbb E_w I\langle a_w D_k,r_k\rangle$. Clip $D_k$ at cost $o(1)$, then use (1) since the clipped product has probability norm at most $M$. The unmasked inner product is $\|r_k\|^2$.

Now truncate $E$ to original rank indices $[s/H,Hs]$ within its band, retaining a fixed positive mean square lower bound for sufficiently large fixed $H$. This truncation has rank at most $Hs$ and column covariance norm at most $H/s$. In the proof of [sparse columns (3)](sparse-columns.md), the Hilbert-Schmidt square after projection onto the output span on the first tensor factor is at most $CHs$. Indeed its expansion uses the second trace, bounded in absolute value by the number of common entries in two independent partial permutations. The expected number is at most $C$ by (1). The first trace costs at most $Hs$. Thus exactly the residual threshold and bounded-round argument there apply. They only need column norms at most one, the starting residual norm at most one, and the displayed lower bound. At each fixed accuracy the dictionary uses $O(s)$ actual columns of $D$, of norm at most one.

Pass to all **rows** by the pivot sampling in [sparse columns §4](sparse-columns.md) using the host of $U$. The flip for $D$ is available in mean square by §2. For uncovered positions we must bound squared energy instead of counting entries. The probability of no usable pivot at a position is at most $(1-\kappa/8)^m$ off $o(n^2)$ exceptional positions, where $\kappa$ is the retained density and $m$ the fixed sample size. The uncovered indicator at fixed sampled pivots is
$$
          \prod_t(1-1_{\{N_t y\in K\}} H(l,t))
$$
using the notation of sparse columns §4 and including all $m$ draws. Expand into at most $2^m$ separable bounded tests. Thus (6)'s rank calculation replaces $D^2$ by $D U$ there at cost $o_m(1)$. By Cauchy the resulting expected absolute contribution is at most the square root of the expected uncovered fraction. First choose $m$ large and then the column approximation error small. The row dictionary entries after restriction and reindexing retain probability norm at most one by injectivity. This proves sparse approximation of all rows in mean square at each fixed accuracy.

## 4. Trimming and combining the frames

Use [crossed spectrum §6](crossed-spectrum.md) on the output side for the signed and unsigned families. Entrywise domination still bounds the fourth traces by $\tau_U$. With $\zeta$ the error in (3), take $S_w=\{k:I(w,k)=1\}$. As in (10)–(11) of that note, with $\rho$ replacing $1/2$, there is one output space $W$ of dimension at most $2\epsilon^{-16}\tau_U$ satisfying
$$
  \rho\,\mathbb E_w n^{-b}\sum_{\mathbf k\in S_w^b}
       \operatorname{dist}\left(\prod_j u_{k_j},W\right)^2
                  \le\epsilon+\sqrt{b\zeta}+o(1)                 \tag{8}
$$
for each fixed $b\ge1$. The cut replacement there is exactly (1) on the output mask. Take $\epsilon\downarrow0$ slowly so that $\dim W=o(n/R)$ by (2). There is one $S=S_w$ of size at least $\kappa n$, $\kappa=\alpha/2$, on which the average distance squared tends to zero for every fixed $b$, by summing a slowly growing finite list. Write $v_x^S=(U(x,k))_{k\in S}$ in the probability space of $S$. Taking row spans of the approximants gives spaces of dimension $o(n/R)$ in the $b$-fold tensor powers approximating $(v_x^S)^{\otimes b}$ in mean squared norm over $x$. This transpose step uses only rank.

To produce the frame required by [tensor packing (2)](../tensor-packing.md), take the row dictionaries from §3 for **each** band, restricting to $S$. Fix $\epsilon_0>0$ arbitrarily small. For a band of scale $s$, the dictionary of size $\le C_0s$ has members of norm at most $1/\sqrt\kappa$ after restriction. Rescale to unit-ball norm and change coefficients by the reciprocal factor. Choose the initial accuracy to make its normalized mean squared error on $S$ below $\epsilon_0$. For this dictionary only let $P$ project onto the eigenvectors with eigenvalue greater than $L$ of the sum of the dictionary outer products. Then $\operatorname{rank}P\le C_0s/L$. For the **corresponding band** $D$ write $v_{D,x}^S$ for its restricted row. We have
$$
  \mathbb E_x\|P v_{D,x}^S\|^2
       \le \kappa^{-1}\sum_{a\le C_0s/L}\sigma_a(D/n)^2 ,
$$
where singular values are in decreasing order within $D$. This follows by restriction and the variational bound for the trace on a projection. Make this smaller than $\epsilon_0$ by choosing $L$ large **after** $C_0$ by the small-head property in §2. Applying $I-P$ to the dictionary leaves a frame upper bound $L$ and at most $2\epsilon_0$ mean squared error by orthogonality. No multiplication of the discarded energy by the coefficient bound occurs.

Concatenate the trimmed dictionaries and add the approximants. There are finitely many bands. The frame bounds, sparsities and coefficient absolute-sum bounds add, and the sum of the root mean squared errors bounds the total root mean squared error. Thus the original restricted sign rows admit such a frame approximation at any fixed accuracy, despite possibly different scales.

Set $\delta=\kappa/20$. Take accuracy sufficiently small that at least $4n/5$ original unit rows are approximated to within $\delta/16$ in norm. The sparsity has now been fixed. Remove the $o(n)$ rows with large tensor errors in any degree up to this sparsity by (8), as well as atypical degrees into $S$. By [tensor packing §4](../tensor-packing.md) there are $\gg_\kappa n/R$ rows left at pairwise distances at least $\delta$, using the common-input double-positive bound. All those rows have vanishing tensor errors individually. The finite prefix projection inequality [tensor packing (3)](../tensor-packing.md) contradicts the obtained ranks $o(n/R)$. This proves (3). The argument uses no matching between the two hosts other than the specified law of comparisons.

## 5. Alternating walks and changes of axes

For the uniform single letter, (1) follows from cut and Latin injectivity. More generally, fix a word length $l\ge1$ and compose independent uniform matching steps from arbitrary orientations of any fixed list of half-regime hosts of order $n$, with fixed reindexings of intermediate parts. Transposed steps are allowed. The endpoints can be identified with the two probe axes by arbitrary fixed bijections. One can also draw auxiliary randomness conditional on the word, in particular for choosing the row signs. Then (1) holds with $C=1,\rho=2^{-l}$. Indeed conditional on all but one label at most one choice of that label connects any given pair of endpoints, by injection on both sides. For mask mixing, test the domain by a unit vector. At fixed earlier steps remove the domain of the last step at factor $1/2$ by its cut, since the partial pushforward of the vector is a contraction. Continue backwards. Apply the same proof to the reversed word for the range.

The fourth trace is $o(n)$ on both sides. To check this when the steps are from unrelated hosts, the nonplanar graph of [crossed spectrum §1](crossed-spectrum.md) is unchanged, and each formal vertex still carries a particular partial Latin table. Retain the same four rungs and suppress as there. By [grid transfer §4](grid-transfer.md), a positive normalized count would force positive grid density at a branch table. Each possible branch table has $o(n^4)$ grids by the half-regime flips. This includes walks with coincident values. Thus (2) holds if $N_U=O(n^2)$ even if the other hosts only have subcubic counts.

One can also insert, between letters or at the ends, independent uniform choices from any prescribed collections of permutations. The mask and atom arguments are unchanged. In the trace expansion condition first on every permutation in every word occurrence, retaining its paired use, and absorb the fixed permutations into the coordinate orders of the tables. The grid count obstruction is uniform under reindexing. There is no license here to choose those permutations after seeing the letters.

[OPEN] Arbitrary positive interior bias is weaker than asymptotic agreement in (3). The claim also keeps the identification of the probes fixed over $w$. An angular transposition moving a probe by a permutation depending on $w$ does not give (3). The condition (2) still matters when $R$ is unbounded.

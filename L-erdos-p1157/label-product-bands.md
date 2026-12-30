# Independent responses of all products of the label signs

[PROOF, provisional hand proof] We use [marked comparison characters §7](marked-comparison-characters.md) and [comparison traces §§1–3](comparison-traces.md). This gives a per-tuple conclusion about the original singular directions, not only energy in a spectrum averaged over a family. The projection in §2 below is a separate argument for the tensor implication also obtained independently in the Ramsey work on tuple boxes. It allows arbitrary real coefficients after seeing the tuple, and a single spectral basis for all the nonconstant products.

## 1. Statement

Use the half regime, $N=O(n^2)$ and a symmetric simple label graph $D$ with $\mathbb E DK_3=o(1)$. Let $I,J$ have positive lower densities and $\mathbb E_{I\times J}D=1/2+o(1)$. Write $q_i(k)=2D(i,k)-1$ on $I\times J$, zero for $k\notin J$. Choose **any** dense mark $B$ of actual cells labelled in $J$, in coordinates $y,z$ with label $k(y,z)$. Denote by $\tau_B$ the smaller of the two crossed fourth traces of comparison traces (1). Thus $\tau_B\to\infty$ and $\tau_B=o(n)$. We use full uniform measures on rows, symbols and the label coordinate $k$, and the uniform measure on $I$ for the indices $i$. All operators and vector norms use probability normalization.

Fix $h\ge1$ and let $\mathcal S$ be the $d=2^h-1$ nonempty subsets of $[h]$. Write
$$
 V_S(k,\mathbf i)=\prod_{a\in S} q_{i_a}(k),\qquad
 V(k,(\mathbf i,S))=V_S(k,\mathbf i),\qquad
      \mathbf i\in I^h,\ S\in\mathcal S.
$$
The columns of $V$ carry the product probability including a uniform choice of $S$. Use **one** orthonormal basis of left singular vectors of $V$ ordered by decreasing singular value, completed through the row space of dimension $n$ including zero singular values. Let $\Pi_j$ project onto the vectors at ranks $2^j,\ldots,\min(2^{j+1}-1,n)$, $j\ge0$. Every fixed choice in tied spaces works.

For every fixed $\epsilon>0$ there are $c>0,C<\infty$ such that, for all large orders and all but $\epsilon|I|^h$ ordered tuples, we have
$$
 \boxed{\quad
   \min_{\|\beta\|_{\mathbb R^d}=1}
     \ \max_{\,2^j\le C(1+\tau_B)}
       \left\|\Pi_j\sum_{S\in\mathcal S}\beta_S V_S(:,\mathbf i)\right\|_2
                                 \ge c .\quad}                       \tag{1}
$$
The winning band can depend on the coefficients. However, at most $d/c^2$ bands per tuple suffice **simultaneously**. Keep just those with $\sum_S\|\Pi_j V_S(:,\mathbf i)\|_2^2\ge c^2$ in the indicated range. Their sum projection gives a Gram matrix on these $d$ columns bounded below by $c^2$ times the identity, by Cauchy and (1). Every fixed number of initial ranks can be excluded up to a further vanishing exceptional proportion. In particular already at $h=1$ the original label sign has a macroscopic projection of a typical column onto a single dyadic interval of divergent sublinear rank, in the iterated lower-tail sense. The conclusions hold in the reverse orientation as well with the corresponding mark and trace.

## 2. A simultaneous test before taking ranks

Write $F_i(y,z)=B(y,z) q_i(k(y,z))$, using zeros off $B$. For a real array on three axes $(i,y,z)$ put
$$
 \mathcal D(F)=
   \sup_{|U|,|P|,|T|\le1}\left|\mathbb E F_i(y,z)U(y,z)P(y,i)T(z,i)\right|.
$$
Use the analogous definition on replacing $i$ by a tuple. For $S\in\mathcal S$ write $F_S=\prod_{a\in S} F_{i_a}$. The following lower bound holds for every $L\subseteq I^h$ of positive lower density and every choice of unit vectors $\beta(\mathbf i)$ on $L$:
$$
         \liminf \mathcal D\left(1_L\sum_S\beta_S(\mathbf i)F_S\right)>0.
                                                                    \tag{2}
$$
Here and below the tuple denominator is $|I|^h$ including zeros outside $L$. In particular no independence after conditioning on $L$ is needed.

Work on a contrary subsequence. Form nested finite partitions of each of the **pairs** $(y,z),(i,y),(i,z)$, including $B$ as an initial mark. At level $m$ let $S^{(m)}$ be the conditional mean of $F$ on the joint partition of the triples. Require
$$
                 \mathcal D(F-S^{(m)})\le 1/m .
$$
Each level has complexity bounded solely in terms of $m$. Indeed if the inequality fails, use a test with three sign factors by linear maximization in each, and refine the corresponding three partitions by these signs. The increase of squared norm is at least $1/m^2$ by orthogonality. After extraction let the squared norms at every fixed level converge to $e_m$. Use a sufficiently slow diagonal to take $S^*=S^{(m_n)}$ with $m_n\to\infty$, squared norms tending to $e_\infty=\sup_m e_m$. In particular,
$$
  |S^*|\le1,\qquad \mathcal D(F-S^*)=o(1),\qquad
  \|S^*-S^{(m)}\|_2^2=e_\infty-e_m+o_m(1) .                       \tag{3}
$$
Here $o_m(1)$ denotes convergence at fixed $m$ as $n$ increases. All these means vanish off the mark.

We use two properties of $S^*$.

* For any dense $I'\subset I$ and any dense $B'\subset B$,
$$
                   \liminf\mathbb E 1_{I'}1_{B'}(S^*)^2>0 .         \tag{4}
$$
Indeed the three-variable box average of $F1_{I'}1_{B'}$ (the eighth power of its norm) is the marked rectangle average of §7 of marked comparison characters, with the factor $(|I'|/|I|)^2$. It is bounded below. Fixing the opposite three variables, the other seven factors of a box test are a product of functions on the three pairs, so this average is at most $\mathcal D(F1_{I'}1_{B'})$. Both marks can be absorbed in the tests. Thus (3) and Cauchy give (4). This argument applies on every subsequence of the chosen sequence.
* Uniformly for $|a(i)|,|b(y,z)|\le1$,
$$
                 \mathbb E S^*_{i}(y,z)a(i)b(y,z)=o(1).           \tag{5}
$$
First use (3), then the vanishing cut of $D-1/2$ on $I\times J$. Each $k$ has at most $n$ incidences in $B$, so the sum of the $b$ weights on them divided by $n$ is an admissible test. This is a cut on $i$ versus the whole cell.

Put $S^*_T=\prod_{a\in T}S^*_{i_a}$ for nonempty $T$. For every fixed such $T$, the diagonal quantity
$$
                  \mathbb E_{y,z}(S^*_T)^2
$$
stays away from zero in probability on tuples. To prove this start with the weight $1_B$. For any weight $w(y,z)\in[0,1]$ supported on $B$ with mean at least $\eta>0$, all but an arbitrarily prescribed fraction of $i$ have $\mathbb E_{y,z}w(S_i^*)^2$ bounded below uniformly. Otherwise use the offending $i$ as $I'$ and $B'=\{w\ge\eta/2\}$ in (4). Apply this statement successively using the previous product of squares as weight, with a fixed small exceptional allowance at each step. For distinct $T,T'$,
$$
             \mathbb E_{\mathbf i}\left|\mathbb E_{y,z}S^*_T S^*_{T'}\right|
                            =o(1) .                               \tag{6}
$$
Fix all indices except one in the symmetric difference and choose $a$ to be the sign of the inner mean in (5). This uses independent uniform coordinates **before** restriction, with collisions allowed.

There are only finitely many sets. The diagonal lower tails and (6) imply that
$$
                  \mathbb E 1_L\left(\sum_T\beta_T S^*_T\right)^2
                            \gg1 .                                \tag{7}
$$
For instance keep half the density of $L$ with all diagonal entries bounded below by a common constant, taking the off-diagonal errors in full mean. The coefficient norm is one at each retained tuple.

For fixed $m$ test against $H^{(m)}=\sum_T\beta_T\prod_{a\in T}S^{(m)}_{i_a}$, extending the coefficients by zero. This is a bounded sum, in number and coefficients at fixed $m,h$, of products of functions on $(y,z),(y,\mathbf i),(z,\mathbf i)$ bounded by one. In the pairing with $1_L\sum_T\beta_T F_T$ replace $F_T$ by $S^*_T$ at cost $o_m(1)$ by telescoping. For each replaced slot freeze all other indices. Then even the other, unapproximated slot factors are just functions of $(y,z)$, and (3) applies. Finally the $L^2$ distance from $H^{(m)}$ to the sum in (7) is at most $hd\|S^{(m)}-S^*\|_2$ by telescoping. Choose $m$ large **after** the lower bound in (7), keeping it fixed for the test. This proves (2). In particular there is no product of the growing partition complexity with its own discrepancy.

By repeated Cauchy on the three axes, (2) implies the analogous positive three-variable box norm. For the single product of all $h$ factors it gives the square of the rectangle correlation averaged over any dense, possibly correlated list of tuples. The nonconstant products in (2) may also be mixed with the constant product $1_B$ by the same proof with the empty product interpreted on $B$. We exclude that direction from (1) to obtain the fixed-rank exclusion.

## 3. Removing the spectral tail

Write $b_{\mathbf i}=1_L\sum_S\beta_S V_S(:,\mathbf i)$ and use the maximizing tests $U,P,T$ in (2). The map $b$ with columns on $I^h$ factors through $V$ by a map of norm at most $\sqrt d$. Indeed on the input side take $\varphi(\mathbf i)\mapsto d1_L\beta_S(\mathbf i)\varphi(\mathbf i)$. Also each column of $b$ has norm at most $\sqrt d$. These bounds remain true relative to the corresponding restrictions of $V$ by left orthogonal projections.

Project $b$ to ranks above $r$ in the basis of §1 and call the result $b_{>r}$. On dividing by $\sqrt d$, each projected column has norm at most one and the covariance has operator norm at most $\lambda_{r+1}(V)^2\le 1/(r+1)$, since $\|V\|_2^2\le1$ in entry norm. Thus
$$
 \left|\mathbb E_{\mathbf i,y,z} B(y,z) U(y,z)P(y,\mathbf i)T(z,\mathbf i)
                               b_{>r}(k(y,z),\mathbf i)\right|
                  \le\sqrt d\left(\frac{\tau_B}{r+1}\right)^{1/16}.
                                                                    \tag{8}
$$
In the symbol orientation multiply the matching at $z$ by the row weights $U(y,z)$. Cauchy drops $T$, and [crossed spectrum (3)](ramsey/crossed-spectrum.md) on the normalized inputs and the outputs $P$ bounds the squared score to the eighth power by the crossed trace times the fourth inner-product moment. The latter is at most the second moment and so at most the covariance operator norm. The trace with weights is at most the unweighted trace by expanding its entries in absolute value, since all original matchings are nonnegative. Swap axes for the other orientation. This proves (8) with the smaller trace. It also works if the cutoff ends past the dimension.

## 4. Finding a band in the original basis

If (1) fails we can take a subsequence and $L$ of density at least $\epsilon$ carrying unit choices $\beta$ for which the maximum tends to zero through dyadic starting ranks at most $C_n(1+\tau_B)$ with $C_n\to\infty$. Use all bands starting there or below and call their last rank $r$. By (2),(8) the trilinear test with $b_{\le r}$ has absolute value bounded away from zero.

Here are the details of the band argument on the rectangular column space, to make explicit why choosing coefficients separately does not require recomputing singular bases. Normalize $b_{\le r}$ by $\sqrt d$. Decompose the other two matrices $P,T$ by their own dyadic singular ranks with the same probability on $I^h$. For each of the three matrices the pieces $A_j$ have
$$
 \operatorname{rank} A_j\le 2^j,\qquad
 \|A_j\|_{\rm op}\le 2^{-j/2}c_j,\qquad
 \sum_j c_j^2\le3,\qquad
 \sum_j\|A_j(:,\mathbf i)\|_2^2\le1 .                               \tag{9}
$$
Use $c_j=2^{j/2}\lambda_{2^j}$ of the relevant matrix, using **$V$** for the first one, by the factorization above. The preceding band bounds each $c_j^2$ for $j>0$ by twice that band's energy. Each column estimate uses orthogonality in the indicated basis. For the normalized $b_{\le r}$ all individual column norms of the pieces are $o(1)$ uniformly, including zeros off $L$.

Apply [matching scales (6)](matching-scales.md) with weight $U$ on $B$ and with the auxiliary index $\mathbf i$. The proof by restricting two axes to a matching and using nuclear norm against operator norm is unchanged for the rectangular column space. For any width $H$, summing over triples of indices with largest minus smallest greater than $H$ costs at most
$$
                 6\sqrt3\sum_{j>H}(j+1)2^{-j/2}.
$$
Indeed use rank on the lowest and operator on the highest, and Cauchy at fixed offsets against the square-summable $c_j$ of the highest factor. The other sum of squares is bounded by the last inequality in (9) on the lowest and a bound of one on the middle. At bounded offsets use the normalized $b$ last, using rank and operator on the other two. Its uniform $o(1)$ column size gives $o_H(1)$ after the same Cauchy, with prefactor at most $2^{H/2}$. Sending $H$ to infinity contradicts the test lower bound.

For the last assertion of §1 the normalized operator norm of $V$ is at most that of $V_{\{1\}}$. The covariance is an average over subsets and then over the other factors of conjugates by diagonal signs, extended by one off $J$. The single operator norm tends to zero by the label cut. Any fixed-dimensional projection of the tuple columns has negligible mean squared norm, even when summed over $S$. This removes any fixed list of initial ranks after decreasing $c$ if necessary.

## 5. What can and cannot vary

One may first restrict $I,J$ to any positive-density subsets and recompute the basis. Alternatively one may impose a dense restriction on the tuples **after** computing the original basis. For instance, for $h=2$ the three vectors
$$
                 q_i,\qquad q_o,\qquad q_i q_o
$$
have a uniformly nonsingular projected Gram outside an arbitrarily small fraction of pairs, with the original joint basis and at most $3/c^2$ bands per pair. This is stronger than the assertion that one scalar fourth moment is positive on the unrestricted tuple law. It does not assert that a single band carries all directions, that the selected bands are independent of the tuple, or that the remaining energy is negligible.

## 6. Finite accounting

[DATA] [Checks](code/check_codex_label_product_bands.py) include 432 conditional Gram and telescoping identities on nested partitions, with 248 nonzero replacement differences. On partial binary tables with explicitly diagonalizable character columns they checked 4,075 individual band charges and 306 tail bounds with both orientations of the trace, including 127 nonzero scores on proper tails. The rational unit choices include three simultaneous directions and zeros on omitted tuples. These tests do not establish (2) or its asymptotic inputs.

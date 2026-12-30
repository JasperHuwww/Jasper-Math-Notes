# Covering the actual neighbourhoods at the crossed trace scale

[PROOF, provisional hand proof] We use [all cells](all-cells.md), [common label bands](common-label-bands.md) and the finite frame argument of [tensor packing §2](tensor-packing.md). The new estimate in §2 allows a different residual subspace at every probe, assuming only a common rank bound on the residual matrix. The approximation here is in ordinary Hamming distance on the opposite labels, without taking a quotient by signs.

## 1. Statement

Use the half regime, $N=O(n^2)$ and a symmetric simple label graph $D$ with $\mathbb E DK_3=o(1)$. Suppose $I,J$ have positive lower densities and $\mathbb E_{I\times J}D=1/2+o(1)$. Use the actual signs $q_s(k)=2D(s,k)-1$ there. Write $\tau_I,\tau_J$ for the smaller crossed fourth traces of the two label-input orientations with the full marks on the indicated labels, as in [comparison traces (1)](comparison-traces.md).

For any fixed $\delta,\varepsilon>0$, all but at most $\varepsilon n$ indices $s\in I$ can be covered in the ordinary sign norm on $J$ at radius $\delta$ by at most
$$
                              C_{\delta,\varepsilon}(1+\tau_I)     \tag{1}
$$
actual columns $q_s$. The constant is uniform along the sequence. In fact one can delete at most $\varepsilon n$ indices so that every $\delta$-separated subset of the remainder has this size bound. The assertion for $J$ uses $\tau_J$. The trace for covering the columns indexed by $I$ here is on **their index side** because the tensor power projection in §4 is on the other side of a product matrix.

Use full probability norms on $Y$ with zeros off $J$ in the proof. Since $|J|/n$ stays positive this only changes fixed tolerances. The number of disagreements divided by $n$ is one quarter of squared distance. Since $\tau_I=o(n)$, a slow diagonal gives partitions into $o(n)$ classes of vanishing diameter off $o(n)$ indices, and similarly in reverse. This conclusion needs no class structure on the rows or symbols of the host.

## 2. A rank and correlation estimate

Use a partial Latin table with axes $K,Y,Z$ each of order $n$, written $(k,y,z)$, and a separate uniform probe $s$ on a set of order $n$. In the application $k$ is the tested label, $y$ the row and $z$ the symbol. All norms are probability norms unless a trace or rank is explicitly written. Suppose the columns $v_s$ of a matrix $V(k,s)$ have norm at most one, with $\operatorname{rank} V\le r$, $r\ge1$. Suppose $|A(y,s)|,|B(z,s)|,|C(y,z)|\le1$ and
$$
            \left| n^{-2}\sum_{(k,y,z)} C(y,z)
                      \mathbb E_s v_s(k) A(y,s) B(z,s)\right|
                                                 \ge d>0.          \tag{2}
$$
Then, for some $\gamma,c>0$ depending only on $d$,
$$
             \Pr_{s,s'}\{|\langle v_s,v_{s'}\rangle|>\gamma\}
                                          \ge c/r.                 \tag{3}
$$
There is **no** bound on the largest singular value of $V$ beyond the norm conditions. The columns need not have bounded entries.

First truncate $A,B$ to bands starting at rank at most $Lr$, $L$ sufficiently large in terms of $d$. In each tail use [matching scales (6)](matching-scales.md) with rank on $V$, operator on the tail, and the other matrix with column norms at most one. The total loss is at most $2/\sqrt L$. Next keep only band pairs $A_i,B_j$ with $|i-j|\le H$. For $i<j$ the absolute cost is at most
$$
       2^{-(j-i)/2} c_j(B) \|A_i\|_2,\qquad
                  c_j(B)=2^{j/2}\lambda_{2^j}(B).
$$
This uses rank on $A_i$, operator on $B_j$ and column norms of $V$. At fixed difference sum by Cauchy, using $\sum c_j(B)^2\le3$ and $\sum\|A_i\|_2^2\le1$. Use the reverse bound for $j<i$. Choose fixed $L,H$ so some fixed offset $j-i$ accounts in absolute sum for $d_0=d/(2(2H+1))$ or more.

For one such pair let $P_j$ be the orthogonal projection in probe space onto the right singular subspace of $B_j$, of rank at most $2^j$. At label $k$ let $T_k$ act from $Z$ to $Y$ by the matching weighted by $C$, and let $D_k$ multiply by $v_s(k)$ on the probe space. The contribution $t_{ij}$ is
$$
        \mathbb E_k\langle A_i D_k,T_k B_j\rangle_{\rm HS}.
$$
This identity uses the probability kernels of $A_i,B_j$. Since $B_jP_j=B_j$,
$$
 \begin{split}
   |t_{ij}|^2 &\le \|B_j\|_2^2 H_{ij},\\
   H_{ij}&=\mathbb E_k\|A_i D_k P_j\|_{\rm HS}^2
      =\mathbb E_{s,s'} P_j(s,s')G_i(s,s')\langle v_s,v_{s'}\rangle ,
       \qquad G_i=A_i^* A_i .                                     \tag{4}
 \end{split}
$$
The projection kernel here is $n$ times its matrix in the ordinary orthonormal basis. In particular its probability $L^2$ norm is at most $2^{j/2}$. The equality follows by expanding the trace and using $P_j^2=P_j$. Since the chosen offset is fixed, $\sum_i H_{ij}\ge d_0^2$ by Cauchy and $\sum_j\|B_j\|_2^2\le1$.

Let $\omega$ be the probability in (3). Where the inner product in (4) has magnitude at most $\gamma$, use
$\|G_i\|_2\le 2^{-i/2}c_i(A)\|A_i\|_2$.
On the remaining pairs use $|G_i(s,s')|\le1$ by the column norm bound and Cauchy on $P_j$. Thus
$$
           H_{ij}\le \gamma 2^{(j-i)/2}c_i(A)\|A_i\|_2
                                              +2^{j/2}\sqrt\omega.
$$
Summing gives
$$
          d_0^2\le\sqrt3\, 2^{H/2}\gamma+4\sqrt{Lr\omega}.         \tag{5}
$$
For the last sum use distinct powers of two up to $Lr$. Choose $\gamma$ small first. This proves (3). The projection in (4) is what allows linear rather than quadratic dependence on the rank in the pair count.

## 3. Sparse approximation of each band

Extend the matrix $M(k,s)=q_s(k)$ by zero off $J\times I$. Fix a dyadic singular band starting at $r$, and write $u_s$ for its columns, including zeros. In particular $\|u_s\|\le1$ and $u_s$ lies in a fixed space of dimension at most $r$. Fix tolerances $\eta,\alpha>0$. Arbitrarily choose a subspace $W_s$ of this band space for each $s$. For any set of at least $\alpha n$ indices with $\|(1-\Pi_{W_s})u_s\|\ge\eta$, take these residuals as $v_s$ and zero out the other columns. Then
$$
                  \langle V,M\rangle
                       =\mathbb E_s\|v_s\|^2\ge\alpha\eta^2.       \tag{6}
$$
Orthogonality to the other singular bands is used here before restricting the label axis. By all cells (1), the lift of $M$ to $s,y,z$ with the mark of all cells in $J$ is approximable on the three pairs to every fixed accuracy. In the pairing with $V$, insert the real matching and the reciprocal normalized degree as in common label bands §2. Use zero for degrees below $n/3$, losing $o(1)$ by Cauchy since only $o(n)$ such labels support $M$. The lifted residual has norm at most one, so a sufficiently accurate fixed approximation to the weighted lift of $M$ supplies (2) with $d>0$ depending on $\eta,\alpha$ and the sequence only. This is uniform in the chosen band and in all the subspaces. Consequently (3) holds for the residuals just selected.

Start with zero individual spaces. As long as at least $\alpha n$ residuals have norm at least $\eta$, use (3) on these residuals to find one unit direction pairing in absolute value above $\gamma$ with at least $cn/r$ of them. Take the normalization of a contributing centre residual. Append it to a common dictionary, and adjoin it only to the individual spaces of those served. Each served squared projection increases by at least $\gamma^2$, since the orthogonal remainder of the unit direction has norm at most one and is nonzero. No index is served more than $\gamma^{-2}$ times, and the dictionary size is at most $r/(c\gamma^2)$. At termination all but $\alpha n$ columns have approximation error below $\eta$.

For the bounded coefficient requirement in tensor packing, when an index is served use the update that subtracts the orthogonal projection onto the **new** direction after removing its component in the previous local span. That orthogonal remainder has norm at least $\gamma$ by its pairing with the current residual of norm at most one. Gram–Schmidt on at most $\lceil\gamma^{-2}\rceil$ local directions with pivots at least $\gamma$ gives an absolute coefficient sum bound depending only on $\gamma$. Explicitly, if the sum of coefficient norms of the existing orthonormal vectors in the dictionary is $B_0$, the next vector costs at most $(1+B_0)/\gamma$. The final projection of a unit vector has each orthonormal coordinate bounded by one.

Finally trim the dictionary to a frame bound. For dictionary vectors $d_l$ project away from the eigenspaces of $\sum_l d_l d_l^*$ of eigenvalue greater than $L_0$. Here and below outer products are in probability Hilbert space. The removed projection $P$ has rank at most $r/(c\gamma^2 L_0)$. The covariance of $u_s$ has operator norm at most $1/r$ by the starting singular index. Thus
$$
                       \mathbb E_s\|Pu_s\|^2
                                   \le 1/(c\gamma^2 L_0).
$$
Choose $L_0$ large enough that at most $\alpha n$ indices lose more than $\eta$ in norm. The projected dictionary has vectors of norm at most one, frame bound $L_0$ and the original coefficient bounds. All but $2\alpha n$ columns now have error at most $2\eta$. Projection of the entire approximant costs no factor for coefficient size.

## 4. Packing

Write $b_n=\sqrt{|J|/n}$, bounded below. For $s\in I$, $w_s=q_s/b_n$ in full probability coordinates is unit. Given a fixed separation tolerance and an exceptional fraction, we can approximate all but that fraction of these columns within any prescribed fixed norm tolerance, by combinations with bounded support and coefficient sum from one dictionary of bounded frame constant. All three bounds are independent of $n$.

Indeed first choose finitely many bands using [common label bands (1)](common-label-bands.md), with the omitted squared mass small enough for Markov at the required tolerance and loss. Then apply §3 on each chosen band with tolerances divided by a fixed factor depending on their number and $\inf b_n$. Concatenate the trimmed dictionaries and rescale the coefficients. The frame bounds add, and the numbers of terms and coefficient bounds also add. The omitted error and the errors of the approximated bands can be made smaller than the prescribed tolerance in sum. No approximation in one band uses the residual in another band.

Use the finite estimate [tensor packing (3)](tensor-packing.md) on any $\delta$-separated set of the remaining $w_s$, with $\delta$ decreased to at most one, and choose the preceding approximation tolerance at most $\delta/16$. Denote the resulting fixed support size by $b$ and absolute coefficient bound by $C_0$. There are constants $\kappa>0$ and $L_1<\infty$ depending only on these parameters, the separation and the frame bound, such that for any such set $S$ and subspaces $V_a$ in the tensor powers, $1\le a\le b$,
$$
        \kappa |S|\le
           L_1\sum_{a=1}^b\dim V_a+
              2\sum_{a=1}^b\sum_{s\in S}
                    \operatorname{dist}(w_s^{\otimes a},V_a)^2 .    \tag{7}
$$
All constants here are fixed **before** choosing the tensor accuracy. The coordinates of $w_s^{\otimes a}$ are products of $a$ signs tested on the same label $s\in I$. Thus the *reverse* orientation of [matching selectors (1)](matching-selectors.md) gives, for any fixed accuracy, subspaces of dimension $O(1+\tau_I)$ with mean squared error below that accuracy. To see the fixed multiplier version, if no fixed multiplier sufficed one could extract a sequence of diverging multipliers with that same error. The factors $b_n^{-a}$ are uniformly bounded. Delete another prescribed small fraction of indices, using Markov and taking the accuracy sufficiently high that each surviving sum of squared errors is below $\kappa/4$. Equation (7) proves (1), after allocating the exceptional fractions in advance. A maximal separated set gives the covering.

## 5. Scope

At the one-quarter endpoint the neighbourhoods of the labels in $I$ are supported in $J$ and conversely, up to negligible edits. Such edits affect all but a negligible fraction of label profiles by vanishing normalized distance. This gives sublinear covers in full neighbourhood distance. It does not by itself give the common classes on all three parts required in [block diagonal §1](block-diagonal.md). In particular one cannot use an arbitrary small neighbourhood class as if its induced row-symbol subtable already had the half cuts.

## 6. Finite accounting

[DATA] [Checks](code/check_codex_label_covers.py) include 100 exact projection identities (98 proper projections), 720 small- and large-correlation splits in (4), and 1,512 local projection updates including 1,048 at a different centre. The tests use rational Gram–Schmidt. They check the compressed pairing, without asserting that all singular band or limiting conditions are attained on these examples.

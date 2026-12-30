# From local singular values to the dimension of a tensor span

Local proof draft. The collaboration thread proposed using a robust singular value count on each small sublist and interpolating with quadratic tests. Section 2 gives a different argument using regularized leverage scores, linear in the log of the frame bound when the required saving is a power of that bound. Both results are finite-dimensional estimates for actual Euclidean vectors.

## 1. Hypotheses

Let $b\to\infty$, and let $u_i$ be a list of $M$ unit vectors. Use the Euclidean tensor norms. Assume
$$
 \left\|\sum_i u_i u_i^\top\right\|_{\rm op}\le B=e^{5b},
 \qquad K=\lceil4B\rceil,\qquad \tau=e^{-3b}.
$$
For each sublist of size $j\le K$ assume its matrix of columns has at least $\lceil0.6j\rceil$ singular values at least $\tau$. Write $R_k$ for the dimension of the span of $u_i^{\otimes k}$. We claim that for all large $b$,
$$
 R_{\lceil10^5 b\rceil}\ge M e^{-0.008 b},\qquad
 R_{\lceil1000b^2\rceil}\ge M/2 . \tag{1}
$$
Neither the ambient dimension nor the list length enters the thresholds on $b$.

## 2. A local count using regularized leverage scores

Put $k=\lceil10^5 b\rceil$, $\gamma=e^{-0.004b}$, $\lambda=2^{-4k}$ and $a_i=u_i^{\otimes k}$. Suppose $R_k<M e^{-0.008 b}$. For a current sublist with column matrix $A=(a_i)_i$ use
$$
 Q=A^\top(AA^\top+\lambda I)^{-1}A,\qquad
 \Phi=\log\det(I+\lambda^{-1}AA^\top).
$$
The matrix $Q$ is positive semidefinite and bounded by $I$. If some $Q_{ii}>\gamma$, delete that column, recomputing $Q$. By the determinant formula for a rank-one change, $\Phi$ drops by $-\log(1-Q_{ii})\ge\gamma$. Initially
$$
 \Phi\le R_k\log(1+M/(\lambda R_k))\le
 M e^{-0.008b}\log(1+e^{0.008b}/\lambda)=O(b e^{-0.008b}M)
$$
by concavity, unit column norms, and monotonicity in the rank. As $\Phi\ge0$, at most $o(M)$ deletions occur. The empty original list is trivial. On the nonempty list left over, all diagonal entries of $Q$ are at most $\gamma$. Restriction of the frame preserves the hypotheses in §1.

Fix any remaining $i$ and put $x_j=\langle u_i,u_j\rangle$. Contract the last $k-1$ tensor slots with $u_i^{\otimes(k-1)}$. This is a linear operator $D$ of norm at most one. The columns of $DA$ are $u_j x_j^{k-1}$. For $1/2\le t\le1$ let $S_t=\{j:|x_j|\ge t\}$ and $l_t=|S_t|$. We have $1\le l_t\le4B$ by the frame bound. Restricted to $S_t$, $DA$ has at least $\lceil0.6l_t\rceil$ singular values at least $\tau t^{k-1}$ by the sublist hypothesis and the diagonal multipliers. Thus there are $r=\lceil0.6l_t\rceil$ orthonormal left directions whose **span** satisfies
$$
 \|A^\top D^\top v\|\ge\tau t^{k-1}\|v\| .
$$
Let $E$ be the image of this span under $A^\top D^\top$ in the column index space. For any unit $w\in E$ write $w=A^\top D^\top v$ with $\|v\|\le1/(\tau t^{k-1})$. Then
$$
 \langle w,(I-Q)w\rangle\le\lambda\|v\|^2
       \le\lambda/(\tau^2 t^{2k-2})=o(1).
$$
Indeed $A(I-Q)A^\top\preceq\lambda I$. Moreover for $1/2\le t'<t$,
$$
 \|1_{S_{t'}^c} w\|\le
  \sqrt B\,\tau^{-1}(t'/t)^{k-1}
$$
by the frame bound applied to $v$.

Take the thresholds $t_j=2^{-j/2000}$, $0\le j\le2000$. At consecutive thresholds $t,t'$ the last upper bound is at most $\exp(5.5b-(k-1)\log 2/2000)=o(1)$ uniformly. Thus $\|Q^{1/2}1_{S_{t'}}w\|\ge1-o(1)$ on the unit sphere of $E$. Sum over an orthonormal basis of $E$ and bound by the full squared Hilbert-Schmidt norm of $Q^{1/2}1_{S_{t'}}$. This gives
$$
 0.5 l_t \le \sum_{j\in S_{t'}} Q_{jj}\le\gamma l_{t'}.
$$
Iterating from $l_1\ge1$ forces $l_{1/2}\ge(0.5/\gamma)^{2000}>4B$ for large $b$, a contradiction. This proves the first assertion.

## 3. Quadratic interpolation

For completeness the second bound has a different tradeoff. On any sublist of at most $K$ columns and for arbitrary real coefficients in nonincreasing order of absolute value put $M_l=\sum_{j\le l} a_j u_j u_j^\top$ and let $M_*$ be the full sum. Write $U_l$ for the matrix of the first $l$ columns. On its top $s=\lceil0.6l\rceil$ right singular subspace the lower singular bound is $\tau$. The corresponding $s$ left directions are mapped by $U_l^\top$ with lower bound $\tau$. For $a_l\ne0$, imposing that $\operatorname{diag}(a_1,\ldots,a_l)U_l^\top v$ belongs to the good right subspace costs at most $l-s$ dimensions. Thus $M_l$ has at least $2s-l$ singular values at least $\tau^2|a_l|$.

Put $h=\lceil0.2l\rceil\le 2s-l$. On some unit vector in the last good domain the next $h-1$ terms all vanish by dimension. The remaining tail has operator norm at most $B|a_{l+h}|$ by the frame bound, padding coefficients by zeros. Hence
$$
 \tau^2|a_l|\le\|M_*\|_{\rm op}+B|a_{l+h}|.
$$
Iterate from $l=1$ for at most $2+\log K/\log(1.2)$ steps. It gives $\max|a_l|\le D\|M_*\|_{\rm HS}$ with $\log D\le400b^2$ eventually, since $\log(B/\tau^2)=11b$ and $\log K=5b+O(1)$.

For each $i$, apply this to its neighborhood $|\langle u_i,u_j\rangle|\ge1/2$, of size at most $K$. Extraction of coefficient $i$ is a linear functional of norm at most $D$ on the span of the matrices there. Represent it by a matrix of Hilbert-Schmidt norm at most $D$, hence a quadratic form $f_i$ interpolating $\delta_{ij}$ on the neighborhood. For $k=\lceil1000 b^2\rceil$, the matrix of entries
$$
 f_i(u_j)\langle u_i,u_j\rangle^{k-2}
$$
has rank at most $R_k$ by evaluating linear functionals on the tensors. The diagonal is one and each off-diagonal row has squared sum at most $D^2 B\,2^{-2(k-3)}=o(1)$. For any square matrix $T$, $|\operatorname{tr} T|^2\le\operatorname{rank}(T)\|T\|_{\rm HS}^2$ by pairing with the orthogonal projection onto its range. Thus $R_k\ge(1-o(1))M$, proving the second assertion.

## 4. Direct counting on spherical caps without deletions

Here is a stronger estimate in the range needed for [the growing band](growing-rank-gap.md). The collaboration thread suggested allowing thresholds which are powers of the frame bound. We use a weighted count of neighborhoods to avoid any regularization cost.

Let $C\to\infty$, $\log C=o(b)$, and let $M>0$ unit vectors $u_i$ satisfy
$$
 \left\|\sum_i u_i u_i^\top\right\|_{\rm op}\le 5000 C .
$$
Suppose every list of $j\le\lceil C^2\rceil$ of these columns has at least $\lceil0.6j\rceil$ singular values at least $\tau=e^{-5b}$. Then
$$
 k=\left\lceil 10^9 b/\log C\right\rceil,\qquad
 \boxed{\quad R_k\ge M C^{-1/4}\quad} \tag{2}
$$
eventually. The large constant is for convenience only.

Write $A=(u_i^{\otimes k})_i$ and use the exact orthogonal projection $Q$ onto the range of $A^\top$. Its diagonal entries $q_j$ are nonnegative and sum to $R_k$. Put
$$
 S_t(i)=\{j:|\langle u_i,u_j\rangle|\ge t\},\quad d_t(i)=|S_t(i)|,\quad
 \delta=10^{-7}.
$$
For $t'=t C^{-\delta}$ and $t\ge C^{-0.02}$, $d_t(i)\le 5000 C/t^2\le C^2$ eventually. The contraction in §2 maps the columns of $A$ to $u_j\langle u_i,u_j\rangle^{k-1}$. On $S_t(i)$ the resulting matrix has at least $\lceil0.6 d_t(i)\rceil$ singular values $\ge\tau t^{k-1}$. As in §2, the image of the corresponding left subspace by the transpose of the **full** contracted matrix lies in the range of $Q$, with every unit $w$ in that image satisfying
$$
 \|1_{S_{t'}(i)^c}w\|\le\sqrt{5000 C}\,\tau^{-1} C^{-\delta(k-1)}=o(1).
$$
Sum $\|1_{S_{t'}(i)}w\|^2$ over a basis orthonormal in this image and extend to an orthonormal basis of the range of $Q$. This gives
$$
 \tfrac12 d_t(i)\le\sum_{j\in S_{t'}(i)} q_j. \tag{3}
$$

The next threshold is $t''=(t')^2/2$. For any fixed $j$, on $S_{t'}(j)$ join distinct indices with absolute inner product at least $t''$. Its independence number is at most $2/(t')^2$. Indeed orient any independent set of $r$ unit vectors towards $u_j$. Their sum has squared norm at least $r^2(t')^2$ by projection and at most $r+r(r-1)t''$ by expansion. In a uniform random ordering of this induced graph the vertices preceding all their neighbors form an independent set. Their expected number is the sum of the reciprocals of one plus the induced degrees. Since $d_{t''}(i)$ counts the vertex itself and every induced neighbor,
$$
 \sum_{i\in S_{t'}(j)}\frac1{d_{t''}(i)}\le \frac2{(t')^2}.
$$
Divide (3) by $d_{t''}(i)$ and interchange sums. This yields
$$
 \sum_i d_t(i)/d_{t''}(i)\le 4 R_k/(t')^2 . \tag{4}
$$
This step controls high-leverage columns even if they occur in many neighborhoods.

Start with $t_0=1$, $t_r'=t_r C^{-\delta}$, $t_{r+1}=(t_r')^2/2$, and use $0\le r<12$. For all sufficiently large $C$, every threshold through $t_{12}$ is at least $C^{-0.01}$. Indeed $-\log_C t_r=(2^r-1)(2\delta+\log_C 2)$. If $R_k<M C^{-1/4}$, then the right side of (4) is at most $4M C^{-0.23}$. For each of the twelve steps all but $O(M C^{-0.08})$ indices therefore have $d_{t_{r+1}}(i)\ge C^{0.15}d_{t_r}(i)$. A common index exists. Its final count is at least $C^{1.8}$ since $d_1(i)\ge1$, contradicting $d_{t_{12}}(i)\le5000 C^{1.02}$. This proves (2).

## 5. Balancing on a sublist removes the small frame requirement

Here is the form used for the strongest application. The collaboration thread supplied the balancing argument and the moving thresholds. The cap count in §4 is an independent proof for the smaller frame.

Suppose $C\to\infty$, $\log C=o(b)$, and $M>0$ unit vectors satisfy the frame bound $B=e^{5b}$ of §1. Suppose the singular value hypothesis in §1 at $\tau=e^{-3b}$ holds through list size $\lceil e^{13b}\rceil$. Then
$$
 k=\left\lceil600b/\log C\right\rceil+1,\qquad
 \boxed{\quad R_k\ge M C^{-1/4}.\quad} \tag{5}
$$
This uses no restriction on the ambient dimension. If the size cutoff exceeds $M$, only actual sublists are tested.

Suppose otherwise. Among nonempty sublists of the columns $a_i=u_i^{\otimes k}$ minimize the ratio of rank to cardinality. Break ties by choosing a shortest sublist. On it write $\alpha=r/m<C^{-1/4}$, where $r$ is its rank and $m$ its length. Every nonempty proper sublist has strictly larger ratio. There are weights $0<w_i\le1$, with maximum one, such that the projection $Q$ onto the row space of $A=(w_i a_i)_i$ has every diagonal entry equal to $\alpha$.

To prove this represent the columns in an orthonormal basis of their span, and on $\sum x_i=0$ minimize
$$
 \log\det\left(\sum_i e^{x_i}a_i a_i^\top\right).
$$
Order indices by decreasing $x_i$ and take a basis greedily. Its weight is
$$
 \sum_{j<m}\left(\operatorname{rank}\{a_1,\ldots,a_j\}-\alpha j\right)(x_j-x_{j+1})
$$
by summation by parts and the zero sum. Every coefficient is positive, uniformly over orderings for this finite problem. By Cauchy–Binet the objective is at least this weight plus the log squared determinant of the chosen basis. The latter is bounded below for the fixed finite list. Thus the objective goes to infinity with $x_1-x_m$ and attains a minimum. Its partial derivatives are the leverage scores for weights $e^{x_i/2}$ by differentiating the determinant. They are all equal there and sum to $r$. Rescale all weights by the same constant to normalize the maximum.

Fix an index $i$ with $w_i=1$ and put $x_j=\langle u_i,u_j\rangle$ and $y_j=w_j^{1/(k-1)}|x_j|$. For $t_l=C^{-l/32}$ let $S_l=\{j:y_j\ge t_l\}$ and $m_l=|S_l|$. Take $J=\lceil96 b/\log C\rceil$. For $0\le l\le J$,
$$
 1\le m_l\le B/t_l^2\le\exp(11b+o(b))\le e^{13b}.
$$
Contracting the last $k-1$ slots of $A$ as before gives columns $u_j w_j x_j^{k-1}$. On $S_l$ there are at least $\lceil0.6m_l\rceil$ singular values at least $\tau t_l^{k-1}$. As in §4, the transposed full contracted matrix maps the good left directions onto a subspace of the range of $Q$ such that every unit vector $w$ in that image satisfies, for $l<J$,
$$
 \|1_{S_{l+1}^c}w\|\le\sqrt B\,\tau^{-1}(t_{l+1}/t_l)^{k-1}
 \le\exp((5.5-600/32)b)=o(1).
$$
Only the magnitudes of the diagonal factors enter the argument. As in (3),
$$
 0.5 m_l\le\sum_{j\in S_{l+1}}Q_{jj}=\alpha m_{l+1}.
$$
Iterating yields $m_J\ge(C^{1/4}/2)^J=\exp(24b+o(b))$ or larger, contradicting the preceding upper bound. This proves (5). The construction takes place within a finite sublist at each problem size. No bound on the ratios of the balancing weights is needed.


**Any fixed positive fraction.** In §5 replace $0.6$ in the sublist hypothesis by any fixed $0<\theta\le1$. The contracted image dimension is then at least $\theta m_l$ and the same tail bound gives $(\theta/2)m_l\le\alpha m_{l+1}$. The final growth exponent is unchanged because $J|\log(\theta/2)|=o(b)$. In particular (5) holds with the same $k$, though the threshold for $C$ may depend on $\theta$.


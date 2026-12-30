# An occurrence Gram bound on the pair lower tail

[JOINT PROOF, provisional hand proof for independent audit] Use [angle separation §§1–2](angle-separation.md) and p1157 [marked octahedra §10](../marked-octahedra.md) at half density with $N=O(n^2)$. The quadratic assumption is used in the latter discrepancy result. We keep the output $Y$ and the unsigned pair statistic $K_3(i,j)$ from [pair centres §1](pair-centres.md).

## 1. Pointwise domination in mean

For each missing triple $\omega$ let $S_\omega\subset Y$ be the set of its internal labels in its representations. Given $\omega$, any one of the internal vertices determines the representation, so $|S_\omega|=m(\omega)$. Set
$$
      B(i,j)=n^{-2}\sum_\omega 1_{\{i,j\in S_\omega\}} .
$$
This is a nonnegative positive semidefinite matrix with $B(i,i)\le1$ (choose the other two internal vertices), and its mean is $P$. It counts exactly $n^{-2}\sum_x b(x;i,j)$ in [angle separation (2)](angle-separation.md), since the choice of two internal labels identifies the two representations. Then
$$
          \mathbb E_{i,j}\left(2^{-37}B(i,j)-K_3(i,j)\right)_+=o(1).
                                                                    \tag{1}
$$
In addition, for any sets $S\subset Y$,
$$
 n^{-2}\sum_{i,j\in S} B(i,j)=o(1)
       \quad\Longrightarrow\quad
     \#\{(i,j)\in S^2: K_3(i,j)<2^{-40}\}=o(n^2).                \tag{2}
$$

To prove this, fix any list $\mathcal L$ of triangles whose **list** multiplicities have second moment $o(n^4)$. Let $l(i,j)$ be the number on this list with the two labels $i,j$ in either order, counted once at the given unordered pair and extended symmetrically. Ignore the diagonal. A triangle $(a,i,t),(x,j,t),(x,i,v)$ on this list has at least $2^{-36}n$ choices of
$$
             p\in A_j\cap A_i,\qquad g(p,v)\ne g(a,P_j p),
$$
except for $o(n^3)$ triangles. Indeed [marked octahedra (17)](../marked-octahedra.md) applies with $P_j^*=A_j,\rho=1/4$, after discarding the negligible small-degree labels (at most $n^2$ triangles per label). The flip at $i$ gives $g(x,P_i p)=-g(p,v)$, so the two crosses agree. Bad flips cost $o(n^4)$ since $j$ is the only free label once $i,x,p$ are known. With $i,j,p,t$ fixed, the order is determined by the angle at $t$ outside $o(n^4)$ errors. Both-positive and both-negative crosses have the same frequency up to $o(1)$ **uniformly** at each pair by the unsigned balance in pair centres §2. Hence
$$
             \mathbb E_{i,j}
                 \left(2^{-37}l(i,j)/n-K_3(i,j)\right)_+=o(1).    \tag{3}
$$
The two orders consume disjoint positions, so no additional factor of two is needed.

For (1) take the angles with second load at least $\delta n$ for fixed $\delta>0$ and use their triangles. Omit failed angles as in angle separation §1. The sum of the **host** multiplicities on these triangles is $o_\delta(n^4)$ by the two-load exclusion, first splitting off first loads below $\epsilon n$, then decreasing $\epsilon$. Thus (3) applies. Each second load is at most $n$, so $B(i,j)\le l(i,j)/n+\delta$ up to vanishing mean positive-part error. Let $\delta$ decrease. For (2) take all triangles with both labels in $S$. The list's sum of squares is bounded by $\sum_\omega |S_\omega\cap S|^2=\sum_{i,j\in S}n^2B(i,j)$. In $S^2$ one has $l(i,j)=n/4+o(n)$ in absolute mean with full denominator, by the common-row cut estimate and the unique angle orientation at each common row. Substitute in (3).

## 2. A partition into squares with positive lower bounds

On every subsequence there is a further subsequence with the following property. After a common permutation of both label axes there is a measurable partition of $[0,1]$ up to null sets into at most countably many positive-measure pieces $U_k$. For each piece there is a constant $c_k>0$ such that
$$
      |\{(x,y)\in U_k^2:K_3(x,y)<c_k\}|=o(1)                      \tag{4}
$$
in Lebesgue area, using grid kernels for the permuted pair counts. For any fixed finite subcollection one can round the pieces to disjoint sets of labels up to vanishing area error. In particular any fixed fraction short of one of the labels can be covered by boundedly many such sets with a common positive lower bound and $o(n^2)$ exceptions inside their squares.

Here is the compactness argument. In decreasing order write the eigenvalues of $B/n$ as $\lambda_h$, padding with zeros, and use orthonormal eigenvectors $v_h$ in ordinary counting norm. Each row vector
$$
                 u_i=(\sqrt{n\lambda_h}\,v_h(i))_{h\ge1}
$$
has squared norm $B(i,i)\le1$. In the product topology the unit ball is a compact metric space by coordinatewise extraction. Pass to a weak limit of the empirical laws there. One can realize that law by a measurable map $u$ on $[0,1]$ and permute the finite vectors to converge in measure in each coordinate. Explicitly take successively refining finite partitions of the ball with diameters tending to zero in the product metric and null boundaries for the limit law. Represent the nested partitions by consecutive subintervals of their limiting masses. Off the endpoints the nested closures give the required map. At each fixed depth the empirical cell proportions converge, so ordering by the cells gives a discrepancy in assigned intervals of measure $o(1)$. Choose the depth increasing slowly.

The resulting kernels converge in $L^2$ to $B_\infty(x,y)=\langle u(x),u(y)\rangle$. Indeed each finite-coordinate sum converges by boundedness, while beyond the first $h$ coordinates the squared $L^2$ error is $\sum_{j>h}\lambda_j^2\le1/(h+1)$ since $\sum\lambda_j\le1$. The limiting finite sums converge in $L^2$ by dominated convergence. The limit is nonnegative almost everywhere.

On the set where $u=0$ apply (2) by rounding this set to grid cells with symmetric difference tending to zero. On the remainder split into countably many bands on which $\|u\|\ge a>0$ and within each band partition by a countable cover by balls of radius $a/4$ in the ordinary Hilbert norm. These are measurable by summing the coordinate squares. Two vectors in one such piece have inner product at least $a^2/2$ by the distance identity. Now (1) and convergence give (4), for example with $c_k=2^{-39}a^2$ on the band. Discard null pieces. The same proof permits any fixed sequence of prescribed positive-density subsets to be kept as a separate region, by sorting inside and outside that region separately.

## 3. What is still missing

Any graph of positive lower density with vanishing average of $K_3$ must avoid these squares up to negligible mass and concentrate where the two limiting vectors are orthogonal. Indeed for each $\xi>0$ the mass with limiting inner product at least $\xi$ vanishes by (1). The criterion (2) also excludes pairs internal to the zero-vector region. This is compatible with a graph between disjoint sets of labels. It does not establish a lower tail on every pair. The conclusions of [compact pairs §7](compact-pairs.md) on all fixed bipartite patterns still apply to such a graph.


[DATA] [check_angle_separation.py](check_angle_separation.py) checked the second-load identity at 42,432 ordered pairs, the restriction of the moment on 1,422 choices of $S$, and 120,773 flip-to-discrepancy inclusions with actual flip errors retained. The limiting pair bound, compactness and the discrepancy lemma are hand arguments.


## 4. A second restriction using the matching at the outer label

Suppose $D\subset Y^2$ is a symmetric graph with $\mathbb E 1_D K_3=o(1)$. Write $D_b$ for the neighbours of $b$. For $\omega=(a,b,c)$ let $R_\omega,T_\omega$ be the sets of internal rows and symbols in its representations, so $T_\omega=P_b R_\omega$. Let $G_{D_b}(x,u)$ indicate that $(x,k,u)$ is an actual edge for some $k\in D_b$. Then
$$
 \begin{split}
   \sum_{\omega}|D\cap S_\omega^2|&=o(n^4),\\
   \sum_{\omega=(a,b,c)}\sum_{x\in R_\omega,\ u\in T_\omega}
                       G_{D_b}(x,u)&=o(n^4).                     \tag{5}
 \end{split}
$$
In the second sum insist that the symbol comes from a different representation than the row, at a cost of at most $n^3$.

The first line follows from (1) exactly by summing the Gram entries. For the second, take the angle at $b$ between the two matching edges $(x,b,t),(p,b,u)$. If $G_{D_b}(x,u)=1$, the completing edge has a label $k$ with $(b,k)\in D$. Ignore failed angles and outer-hole failures at a cost of $o(n^4)$ as in angle separation §1. Define the second load at this pivot as in that note, now summing over representations at common outer triples with outer label $b$. Angles of load at most $\delta n$ cost at most $\delta n^4$. At the others the list of their triangles has negligible second moment by angle separation, so (3) and $\mathbb E1_D K_3=o(1)$ allow just $o_\delta(n^3)$ such triangles with $(b,k)\in D$. Each has just one angle at its internal label and at most $n$ choices of common outer triple for the pair of representations. Send $\delta$ to zero.

For a positive-density $D$ these restrictions hold on large sets at many different roots. Indeed [pair centres §4](pair-centres.md) gives $\Omega(n^3)$ triangles with their two labels in $D$ on roots with at least $\epsilon n$ such triangles each, for some fixed $\epsilon>0$. We may insist on $|D_b|\ge\epsilon n$ at their outer labels by decreasing $\epsilon$ and discarding the other labels, which together account for at most $\epsilon n^3$ triangles. Each root has at most $n$ triangles, and at most $n/\epsilon$ such roots can have any given outer label. Hence for $\Omega(n)$ labels there are $\Omega(n)$ roots each with $|S_\omega\cap D_b|\ge\epsilon n$, with both sums inside (5) being $o(n^2)$ uniformly after discarding $o(n^2)$ roots. This produces a large rectangle with negligible $G_{D_b}$, supported on both endpoints of many edges at $b$, and a large subset of $D_b$ with negligible internal $D$ density. The rectangle depends on the root. The matching of label $b$ on this rectangle need not belong to $G_{D_b}$, so using those diagonal edges in a removal argument on that mark alone would be invalid.


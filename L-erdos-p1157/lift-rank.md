# An obstruction to rank-one approximations inside Latin cells

[PROOF, provisional hand proof] This gives a strict density gap with an extra hypothesis on the three vertex partitions, such as approximation by rectangles with different row and column sets in every base cell. No common internal group operation is needed.

## 1. Three versions

Let the partial Latin table have order $n=mb$ and lie over a full base $B$ of order $m$ as in [lift reflections](lift-reflections.md). Assume density tending to half and $o(n^3)$ ordered occupied squares at all three pivots. Assume (L) in all three base orientations. For each base cell look at the $b\times b$ Boolean occupancy $F$ of the actual triples in that cell as seen on **any two** of the parts. Use probability-normalized norms. Define
$$
 \begin{split}
   p&=\mathbb E F,\qquad
   d_1(x)=\mathbb E_y F(x,y),\qquad d_2(y)=\mathbb E_x F(x,y),\\
   A&=\mathbb E d_1^2,\qquad B_2=\mathbb E d_2^2,\\
   R&=\inf_{u,v}\mathbb E_{x,y}|F(x,y)-u(x)v(y)|^2,\\
   H&=\mathbb E_{x,y,x',y'} F(x,y)F(x',y')(1-F(x,y')) .
 \end{split}
$$
The infimum uses arbitrary real functions, newly chosen in each cell. The two sampled occupied cells in $H$ have independent coordinates before imposing their occupancies. They are **not** required to have equal labels.

For $c<\sqrt2-1$ write
$$
            b(c)=(1+c)/4,\qquad
            r(c)=1/2-b(c)^{2/3},\qquad
            h(c)=1/4-b(c)/\sqrt2 .
$$
Both $r(c),h(c)$ are positive. Denote the base-cell average by $\mathbb E_*$.

* For any one fixed projection to two parts,
$$
          \liminf \mathbb E_* R\ge r(37/100),\qquad
          \liminf \mathbb E_* H\ge h(37/100).                    \tag{1}
$$
* Suppose in addition that each of the base orientations used below has the following three-position property. In every set of fixed positive density a uniform base square has probability bounded below of hitting the set on both crosses and a specified one of the matched positions. In particular (D) in all orientations suffices. For $c_*=(3-\sqrt5)/2$,
$$
       \mathbb E_*(r(c_*)-R)_+ + \mathbb E_*(h(c_*)-H)_+=o(1).
                                                                  \tag{2}
$$
The two parts may now be selected **separately in each cell**.
* If the conclusions of [lift reflections (4)](lift-reflections.md) hold on all three parts, then even for a cell-dependent choice,
$$
                  \mathbb E_*|R-1/4|+
                  \mathbb E_*|H-1/8|=o(1).                      \tag{3}
$$
This includes odd group bases with (L) and the other cases of [lift reflections §§6–7](lift-reflections.md). This last assertion needs no three-position hitting assumption.

## 2. Matrix estimates

Writing $\sigma$ for the top singular value of the normalized operator $F$, we have
$$
                 R=p-\sigma^2,\qquad
           \sigma^4\le \|F\|_{S^4}^4
                      \le p^2-H
                      =\langle d_1,Fd_2\rangle
                      \le \sigma\sqrt{A B_2}.                    \tag{4}
$$
The first equality follows by optimizing over the scalar multiplying a product of two unit functions. The fourth Schatten power is the four-cycle integral on the two rows and columns. Dropping one factor gives the three-edge integral shown. Thus $\sigma^2\le(A B_2)^{1/3}$, also when the matrix is zero. Alternatively use $\sigma\le\sqrt p$ in the last bound. Hence in every cell
$$
             R\ge p-(A B_2)^{1/3},\qquad
             H\ge p^2-\sqrt{p A B_2}.                            \tag{5}
$$
No regularity of the singular vectors is needed.

## 3. From degrees to rank

By [triangle lift cap (2)](triangle-lift-cap.md), $\mathbb E_*|p-1/2|=o(1)$. The value of $p$ does not depend on the pair of parts. The normalized degree of an internal vertex in its base cell also does not depend on which of the other two parts is used, by linearity. In particular
$$
                   \mathbb E(2d_1-1)^2=4A-4p+1 .
$$
Apply [lift covariance (2)](lift-covariance.md) separately at each of the two vertices. We obtain $\mathbb E_* A,\mathbb E_* B_2\le b(37/100)+o(1)$. Averaging (5) with Hölder for the first bound and Cauchy after replacing $\sqrt p$ by $1/\sqrt2$ for the second proves (1).

For (2) consider each vertex type separately, designating it $Y$ in the notation of lift covariance. The set of cells where $a_{ij}\ge c_*+\delta$ must have vanishing density at every fixed $\delta>0$. Otherwise use the three-position property on $(k,j),(i,l),(k,l)$ with $B(i,j)=B(k,l)$. On this event the positive violation in [lift covariance (1)](lift-covariance.md) is at least $c_*+\delta-(1-c_*-\delta)^2>0$ for $0<\delta\le1-c_*$. This is impossible. Thus $A,B_2\le b(c_*)$ in mean positive excess. Apply (5), using the union over the three choices.

For (3) the two degrees have vanishing mean absolute error from half in the averaged internal units. In each cell remove the rows and columns whose degrees exceed $1/2+\epsilon$. The removed squared Hilbert-Schmidt mass is $o(1)$ in base mean for fixed $\epsilon$. The remaining operator has norm at most $1/2+\epsilon$ by Cauchy with its nonnegative kernel and the two maximum degree bounds. Since $\sigma\ge p$, we obtain $\sigma\to1/2$ in mean by letting $\epsilon$ decrease. Also $\langle d_1,Fd_2\rangle$ differs from $p/4$ by $o(1)$ in mean by boundedness. Equation (4) proves (3).

## 4. A strict gap criterion in arbitrary partial Latin tables

In any fixed family of bases as in (1), fix $\eta>0$. Suppose the actual vertices in each part admit a partition into $m$ equal groups, labelled by the corresponding base part. Suppose at most $\epsilon n^2$ triples are inconsistent with the base. In one fixed two-part shadow on this partition suppose the mean squared error of the best internal rank-one approximation is at most $r(37/100)-\eta$. Then for some $\epsilon,c'>0$ depending on $\eta$ and the family, density at least $1/2-\epsilon$ forces at least $c'n^3$ ordered occupied squares in the sum of the three orientations. The same holds with the $H$ statistic below $h(37/100)-\eta$.

Indeed otherwise take a contrary sequence with both parameters tending to zero. The [half cap](half-cap.md) forces density tending to half. Discard the misaligned triples. The three counts cannot increase. The mean of $|p_{\rm old}-p_{\rm new}|$ is $o(1)$, as is the mean squared Hilbert-Schmidt distance between the old and new Boolean matrices. This gives $o(1)$ change of the mean rank error by the first formula in (4), or of the three-test statistic by telescoping. This contradicts (1). For a statement counting distinct four-sets, take $n$ sufficiently large and discard the $O(n^2)$ repetitions. Each four-set in the tripartite system can arise a bounded number of times.

Under the extra hypothesis of (2) it suffices to have a fraction at least $\eta$ of base cells failing either of its lower bounds by at least $\eta$, even with a different tested pair per cell. The deletion cost still tends to zero, summing over the three possible readings. In particular a positive fraction of cells cannot have their occupied pairs at vanishing normalized symmetric difference from individual rectangles. A rectangle is itself a product of real functions. These criteria do not supply a partition or a rank bound for general partial tables.

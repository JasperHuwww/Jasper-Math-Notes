# The spectrum of the remaining quartet board

[PROOF, provisional hand proof] Under [majority board §§1–3](majority-board.md) let the two ordinary boards be $f,g$ on $XY,XZ$. The remaining $YZ$ sign is, outside $o(n^2)$ exceptions,
$$
                    h((j,s,v),(k,p,q))=vq C_{jk}(s,p).             \tag{1}
$$
Neither the convergence assumption on $f$ nor the hypothesis on actual entries can be dropped from the argument. Either sign may use its own partial Latin quotient.

## 1. Two local parameters agree in absolute value

Set
$$
     t_j=\frac1{2m}\sum_{k,p} C_{jk}(+,p)C_{jk}(-,p),\qquad
     w_k=\frac1{2m}\sum_{j,s} C_{jk}(s,+)C_{jk}(s,-).
$$
There is a scalar $a_n\in[0,1]$ such that
$$
   \mathbb E_j(|t_j|-a_n)^2+\mathbb E_k(|w_k|-a_n)^2=o(1),
       \qquad  \mathcal E_h=2+2a_n^2+o(1).                         \tag{2}
$$
More precisely the eigenvalues of $hh^\top/n$ differ in mean square from the list
$$
       \underbrace{2(1+a_n),\ldots}_{m},\quad
       \underbrace{2(1-a_n),\ldots}_{m},\quad
       \underbrace{0,\ldots}_{n-2m}                                 \tag{3}
$$
in decreasing order. Where $a_n$ stays above a positive constant, after sign-coordinate changes one has
$$
                    C_{jk}(s,p)=D^+_{jk}+spD^-_{jk}                \tag{4}
$$
outside $o(m^2)$ positions, with two disjoint signed supports partitioning the quotient positions after filling exceptions. Their row and column densities are $(1\pm a_n)/2+o(1)$ in mean absolute error, and
$$
      \|D^\pm (D^\pm)^\top-m(1\pm a_n)I/2\|_*=o(m^2).               \tag{5}
$$
In particular the extra dependence can be taken to be only on the product of the bits in this range. Formula (3) also holds when $a_n\to0$, with no assertion of (4) in that range.

## 2. Intertwining the two blocks

Let $W$ have diagonal blocks on the retained $Y$ quartets given by the Gram matrix divided by $n$ predicted by (1), using $4m$ in place of $n$ for that prediction. Take zero elsewhere. Within the quartet the two unit vectors supported on a fixed $s$ with coordinates $v/\sqrt2$ span its range up to possible rank loss. In that basis the block equals
$$
                 2\begin{pmatrix}1&t_j\\t_j&1\end{pmatrix}.
$$
Define $V$ similarly on $Z$ using $w_k$. Then
$$
          \|hh^\top/n-W\|_F^2+\|h^\top h/n-V\|_F^2=o(n).
$$
Within the quartets this follows from the Hamming error of (1) summed over entries and $4m=n-o(n)$. For different quartets or omitted letters, use the Gram differences of [three Gram matrices §3](three-gram.md). Each such difference has total absolute mass $o(n^2)$ there by the confinement of two-opposite comparisons to cells and the true-hit bound. Its maximum is at most $2n$. On the other board the squared off-block mass is $o(n^3)$ by the fixed-board conclusions at $Y,Z$.

We claim $\|Wh-hV\|_F=o(n)$. One cannot just bound the operator norm of $h$ by a constant times $\sqrt n$ here. Instead let $h_0$ omit the singular values above $3\sqrt n$. The omitted squared mass is $o(n^2)$, since on an eigenvector of $hh^\top/n$ of eigenvalue $\mu>9$ the squared error from $W$ is at least $(\mu-4)^2\ge\mu$. The exact identity $(hh^\top/n)h_0=h_0(h^\top h/n)$ now gives the claim for $h_0$ by the Frobenius estimates. Restore $h$ using $\|W\|,\|V\|\le4$.

We may replace $h$ here by the full expression (1) with zero padding since its Frobenius difference is $o(n)$. In coordinates,
$$
         \mathbb E_{j,k,s,p}\big(t_j C_{jk}(-s,p)-
                                  w_k C_{jk}(s,-p)\big)^2=o(1).  \tag{6}
$$
Hence independent $|t_j|,|w_k|$ have mean squared difference $o(1)$. Their variances and squared mean difference are each $o(1)$, proving the first assertion of (2) with $a_n=\mathbb E|t_j|$. The eigenvalue comparison (3) follows from the Frobenius bound and the symmetric Hoffman–Wielandt inequality, or directly from orthogonal diagonalization, double stochasticity of squared overlaps and rearrangement. Taking squared sums proves the energy identity.

## 3. Complementary signed supports

Change the orientation of $v$ separately on each $j,s$ so that $t_j\ge0$, and of $q$ separately on $k,p$ so $w_k\ge0$. This preserves the ordinary boards. Assuming $\liminf a_n>0$, (6) now gives $C_{jk}(-s,p)=C_{jk}(s,-p)$ for all four choices except on $o(m^2)$ rectangles. Thus (4) holds. Fill exceptions with either type, at cost $o(m^2)$, and discard affected cells when reading the physical tests. The densities are immediate from the definitions.

On quartet $j$ use the orthonormal directions $v/2,sv/2$, and on $k$ use $q/2,pq/2$. The new physical model has the two diagonal blocks $4D^+,4D^-$ between these subspaces, and is zero on their complements. Passing to its Gram from the actual Gram costs $o(n^2)$ in trace norm by factorization and Frobenius Cauchy. The approximation by $nW$ costs $o(n^2)$ in trace norm too. Compress to each direction, where $nW$ is diagonal with entries $2n(1\pm t_j)$, and use (2). This proves (5).

## 4. Finite tests of the intermediate case

In the binary examples of [two-board reduction §5](two-board-reduction.md) take any subset $S$ of the $m$ labels, $m=2,4,8$. Write $d(i)=1_{i\in S}$. On $i+j=k$ use
$$
          f=rs A_{ij},\quad g=up A_{i,i+k},\quad
          h=vq A_{jk}(sp)^{d(j+k)} .                              \tag{7}
$$
This gives both colours on a full table as before. In the $X$ comparison between $(i,j,k),(i,j',k')$ through a physical $x$, the two matched exponents equal $d(i)$ and the two crossed exponents equal $d(j+k')=d(j'+k)$. The extra factor is one because $ss'pp'=1$ from the common $A$ readings. The other comparisons use oddness directly. On a single cell, fixing $x$ negates both $v,q$ for the other lift of its colour. Fixing $y$ negates both $u,p$, and fixing $z$ negates both $r,s$. Thus in each case the two crosses have the other colour, giving $N=0$.

For $h$, $D^\pm$ are the restrictions of $A_{jk}$ to the two classes of translations $j+k$. For two rows $j,j'$ the common supporting positions of either restriction pair under $k\mapsto k+j+j'$, with opposite products by oddness. The two Grams are exactly $(m-|S|)I,|S|I$. Hence (3) holds exactly at $a_n=|1-2|S|/m|$ and the remaining energy is $2+2a_n^2$. The examples allow nonzero intermediate values, already at $m=4$. They are finite examples only.

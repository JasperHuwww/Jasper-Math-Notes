# A limiting monochromatic minimum in uniform Steiner triple systems

[PROOF, provisional, priority independent review] Uses [design entropy](design-entropy.md) and [matching colours](matching-colours.md). We count all unordered sets of four triples spanning at most seven points. The separate comparison for **every** Steiner triple system in §5 uses no random-host hypothesis.

## 1. Statement

Let $N$ be the uncoloured count and $N_k^{\min}$ its minimum monochromatic count over all $k$-colourings of a Steiner triple system. For each fixed $k$ and a uniform labelled STS at admissible orders, $N_k^{\min}/N$ converges in probability to a constant $c_k$ given in §2. For two colours we obtain
$$
     \boxed{\qquad \frac9{10}\ \le\ 8 c_2\
                                 \le\ 1-\frac{11}{17280}.\qquad}  \tag{1}
$$
In units of $n^3$ the lower bound is $3/64-o(1)$ monochromatic sets with high probability. The upper comparison
$$
               N_2^{\min}\le (1-11/17280)N/8                     \tag{2}
$$
holds on **every** STS, also without a size threshold. Unlike [negative four](negative-four.md), the colouring for (2) trades an increase on Pasches against a decrease on the two seven-point types. Both bounds compare with independent fair block colours. The limit is a variational characterization, not an evaluation of the exact infimum.

## 2. Transfer of both types

For a finite probability space put a symmetric probability vector $F(x,y,z)$ on its ordered triples of labels, allowing equal labels. For a pattern $H$ put
$$
        m_H(F)=\sum_{i=1}^k\mathbb E\prod_{e\in H}F_i(X_e)
$$
using independent labels at the different points, shared wherever the point recurs. Denote the split Pasch and sail in [negative four §3](negative-four.md) by $B,S$. Then
$$
         c_k=\inf_F\left(\tfrac35 m_B(F)+\tfrac25 m_S(F)\right).   \tag{3}
$$
The infimum ranges over the finite spaces and fields just specified.

Write $P_6$ for the Pasch count and $J=n(n-1)(n-3)$. Every STS has $J/6$ sails and $J/4-6P_6$ split Pasches. For a sail choose the transversal block and a point off it. The three spokes are forced and disjoint away from their centre by the pair property. For the other count choose two unordered triples through a common point and one of the two ways to pair their four other points across them. There are $2n\binom{(n-1)/2}2=J/4$ choices. The two completing blocks are forced. Each split is seen once and each Pasch six times, once for each choice of two arms. Consequently $N=5J/12-5P_6$. By [typical four §§1–4](typical-four.md) for the full selection, $P_6=o(n^3)$ with high probability.

The same colour field as for the split transfers sails. In the sail tensor a pinned transversal leaves the centre free and one pair sum on each spoke. One pinned spoke allows a choice of one more transversal point, a pair sum for its block and then two pair sums for the other spokes. Two pinned spokes specify two transversal points, and a spoke plus transversal determines every remaining spoke up to a pair sum. This holds for weighted arrays of pair loads at most one, with bounded multiplicities of named roles. Thus [matching colours (2)](matching-colours.md) holds also for sails. Use the tensor counting each unordered pattern once, for example by ordering the four blocks according to a fixed total order, and test the monochromatic words.

For an arbitrary actual colouring the resulting fractional vector on distinct triples is symmetric when read as a function of three ordered points, with the vector assigned to the unordered block. Complete it arbitrarily and symmetrically on repeated points. The reference weight is $1/(n-2)$. In each seven-point pattern the product sum normalized by $n^3$ is its independent-point expectation divided by the number of automorphisms, up to $O(1/n)$ from repeated points and normalization. The two divisors are four for $B$ and six for $S$. This proves the lower limit in (3) with the uniform space on $n$ labels. Conversely for any fixed field assign independent labels to the host vertices and draw the block colours independently conditionally on the labels. On each actual seven-point pattern its monochromatic probability is the displayed expectation, and the Pasch contribution is bounded by $P_6$. Taking an almost minimizing field proves the other direction of (3). The four-block lower bound gives $c_k\ge 3/(5 k^5)$.

## 3. Two colours and fourth products

Write $f=F_1-F_2$, a symmetric function with $|f|\le1$. Use the following functions and scalars, with inner products and operator kernels for the given probability measure:
$$
 \begin{split}
   P(x,y)&=\mathbb E_z f(x,y,z),\qquad u(x)=\mathbb E_y P(x,y),\\
   m&=\mathbb E u,\quad A=\mathbb E u^2,\quad
   B_2=\mathbb E P^2,\quad T=\operatorname{tr}(P^4).
 \end{split}
$$
Here $B_2$ uses the pointwise square, and $T$ uses operator powers. Let $Q,R$ be the four-factor signed product means on the split and sail respectively. Expanding the colour probabilities gives
$$
           8(3m_B(F)+2m_S(F))=5+27A+3m^2+3Q+2R .                 \tag{4}
$$
The split has five intersecting pairs and one disjoint pair, and all six sail pairs meet.

We record two bounds from orthogonal projections. Symmetry gives
$$
             3B_2\le1+3A-m^2,\qquad
             d_x:=\mathbb E_y P(x,y)^2\le(1+u(x)^2)/2 .          \tag{5}
$$
Indeed in the orthogonal expansion of $f$ up to its two-variable terms the squared norm used is $m^2+3(A-m^2)+3(B_2-2A+m^2)$. At fixed $x$, the row and column means of $f(x,\cdot,\cdot)$ are the same function $P(x,\cdot)$, so the corresponding expansion through first order uses $2d_x-u(x)^2$. Both are at most one.

## 4. A lower bound

Put $F_x(y,z)=f(x,y,z)$. Integration of the two private vertices gives
$$
       Q=\mathbb E_x\operatorname{tr}(F_x P F_x P)
                  \ge T-\tfrac12 B_2(1-B_2).                     \tag{6}
$$
To see this expand about $P=\mathbb E_x F_x$. The remaining term in an eigenbasis of $P$ is the sum of $\lambda_i\lambda_j$ times the mean squared entries of $F_x-P$. Each eigenvalue product is at least $-B_2/2$ by $\sum\lambda_i^2=B_2$, and the total squared residual is at most $1-B_2$.

For the sail integrate its three private vertices. With $C(x,y)=\mathbb E_z P(x,z)P(y,z)$ we have
$$
    R^2\le \mathbb E_{x,y} C(x,y)^3
                   \le (T+AB_2)/2 .                              \tag{7}
$$
Indeed $R$ pairs $f(a,b,c)$ with $\mathbb E_x P(x,a)P(x,b)P(x,c)$, whose squared norm is the mean cube in (7). By Cauchy and (5), $C(x,y)\le(d_x+d_y)/2\le1/2+(u(x)^2+u(y)^2)/4$. Multiply by $C^2$ and use $\mathbb E_y C(x,y)^2\le d_x B_2\le B_2$ and $\mathbb E C^2=T$.

Now $3T-\sqrt{2(T+AB_2)}\ge-1/6-3AB_2$ by completing the square. By the tangent at $1/3$ and (5),
$$
              \tfrac32 B_2(1-B_2)\le\tfrac13+\tfrac12 A.
$$
It follows that the right side of (4) is at least $5-1/6-1/3+(27-1/2-3B_2)A+3m^2\ge9/2$. This gives the lower side of (1). All spectral identities here are finite-dimensional with probability-normalized matrices.

## 5. A four-label upper example

Take independent fair signs $X,Y$ per point and put $Z=XY$. On the three point labels use the symmetric score
$$
   f(i,j,k)=\frac{1}{12}
       \left(\sum_{\{a,b\}\subset\{i,j,k\}}
           (X_aX_b+Y_aY_b-2Z_aZ_b)
              +2\sum_{(a,b,c)} X_aY_bZ_c\right).
$$
The second sum is over the six orders of the three positions. The numerator has values $0,4,-12,12$ with counts $24,24,12,4$ on the $64$ strings. Thus $|f|\le1$, with zero single-coordinate means. The signed fourth products on the Pasch, split and sail respectively are
$$
                            (6,-6,-24)/12^4 .
$$
These finite values can be checked as in [negative four §3](negative-four.md) with the coefficient of $Z_aZ_b$ replaced by $-2$. In particular the split value before normalization is $1+1+16+8(1-2-2)=-6$, and the sail gives $6\cdot2\cdot(-2)=-24$.

Use the two probability functions $(1\pm f)/2$. The total fourth correction before dividing by $8\cdot12^4$ is
$$
              6P_6-6(J/4-6P_6)-24J/6=42P_6-11J/2
                                   \le -\tfrac{66}{5}N .
$$
The inequality follows from the count identity in §2 and $P_6\ge0$. Since $(66/5)/12^4=11/17280$, expectation proves (2). The three types need not all decrease in this example. In the typical limit the correction ratio here is exactly $11/17280$.

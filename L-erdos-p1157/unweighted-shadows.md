# Unweighted approximation of both incident shadows

**Later result.** [Discrepancy products §§5–6](discrepancy-products.md) gives the powers argument directly at the multiplicity scale. The full sign conclusion still needs a coverage argument such as (3) below.

**Update.** [Fresh flip](fresh-flip.md) now rules out the joint hypotheses $K_3^Y=o(1)$ and $N=O(n^2)$ at half density. The conditional arguments below are retained for their methods. Statements at arbitrary density or with weaker count hypotheses have separate scope.

[PROOF, provisional hand proof for audit] This follows [rotation weights](rotation-weights.md) and [filtered descent](filtered-descent.md). It uses the common mark lemma of the parallel [marked pivots](ramsey/marked-pivots.md) and its [localized activation estimate (5)](ramsey/simultaneous-weights.md) through the rotation. The new point is a simultaneous comparison for arbitrarily many records through the same cell.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square on parts of size $n$ with $(1/2+o(1))n^2$ edges and $N=O(n^2)$ four-edge sets on at most seven points. If the three-step statistic $K_3^Y$ of [reverse words §3](reverse-words.md) tends to zero, then for **every** fixed $\alpha>0$,
$$
  \sum_{j>n^\alpha}\sigma_j(f/n)^2+
  \sum_{j>n^\alpha}\sigma_j(h/n)^2=o(1),                           \tag{1}
$$
where $f=2F-1$ on $XY$ and $h=2H-1$ on $YZ$. Thus both signs are approximable in normalized mean square by real matrices of rank $n^{o(1)}$, by diagonal selection. We do not require bounded entries of the approximants. In particular any positive lower bound on the squared mass beyond a fixed power of $n$ on either incident sign implies $\liminf K_3^Y>0$ by passing to a subsequence.

We prove the $XY$ assertion. Write $M_t$ for the matching at $t\in Z$ from $X$ to $Y$. A triangle is
$$
          (a,s,u),\quad(r,b,u),\quad(r,s,c)
$$
with all three outer pairs missing. Use $A_b,P_b,B_\omega,w_{ab}$ as in [filtered descent §1](filtered-descent.md). In particular $p\in B_\omega$ means $p\in A_b$ and $g(p,c)\ne w_{ab}(p)=g(a,P_b p)$. Define the unweighted counts
$$
   W(p,s)=n^{-2}\sum_{\tau:\ s(\tau)=s}1_{B_\omega}(p),
   \qquad
   R(x,y)=(AW)(x,y)=\frac1n\sum_t W(M_t^{-1}y,M_t x),             \tag{2}
$$
with undefined terms zero. These matrices lie in $[0,1]$. By [reverse words (6)](reverse-words.md), $W$ has vanishing mass on $F=1$. The flip at a matching thus gives $\|(1-F)R\|_2=o(1)$. By [rotation weights (6)](rotation-weights.md), since $W$ dominates the minorant used there,
$$
     \lim_{\epsilon\downarrow0}\limsup_n
        n^{-2}\#\{(x,y):F(x,y)=1,\ R(x,y)\le\epsilon\}=0.         \tag{3}
$$

We prove that **every fixed entrywise power** $R^k$ for $k\ge1$ is approximable by rank $n^{o(1)}$ in normalized $L^2$. This is a separate application of descent for each $k$. It does not use a closure under products of approximable matrices.

## 2. A joint record at fixed letters

Test $R^k$ against any real array $L(y,x)$ with normalized $L^2$ norm at most one and $\|L/n\|_{\rm op}\le n^{-\alpha}$ for fixed $0<\alpha<1$. We will show
$$
                       \mathbb E_{x,y}L(y,x)R(x,y)^k=o(1).        \tag{4}
$$
Suppose the absolute value stays positive along a subsequence. Expand the power using $k$ independent letters $t_1,\ldots,t_k$. By Cauchy–Schwarz each conditional pairing is bounded by one. We can freeze the letters along a further subsequence so that the absolute pairing stays bounded away from zero and each $t_i$ has only $o(n^2)$ failures of the angle flip. Indeed all but a vanishing fraction of letters have this property at a common vanishing tolerance.

For the rest of the proof put
$$
  s_i(x)=M_{t_i}x,\qquad p_i(y)=M_{t_i}^{-1}y
$$
on the common domains $X_0,Y_0$ respectively. Each of these maps is injective there. Most importantly, outside $o(n^2)$ pairs in $X_0\times Y_0$, **simultaneously for all $i$**,
$$
                 F(p_i(y),s_i(x))=1-F(x,y).                      \tag{5}
$$
The frozen letters need not be distinct. The pairing now tests the product $\prod_i W(p_i(y),s_i(x))$ on these domains.

A joint occurrence consists of $x\in X_0$ and $k$ triangles of the displayed form in §1, with their internal labels $s_i(x)$. Its root is $\mathbf H=((a_i,b_i))_{i=1}^k$ and its coarse label is $\mathbf c=(c_1,\dots,c_k)$. Two elementary injections will be used:
* $x,\mathbf H$ determine all the triangles. For each $i$, first recover $u_i$ at $(a_i,s_i(x))$, then $r_i$ at $(b_i,u_i)$, then $c_i$.
* $x,\mathbf b,\mathbf c$ also determine all the triangles. First recover $r_i$ from $(s_i(x),c_i)$, then $u_i$ from $(r_i,b_i)$, then $a_i$.

Thus there are at most $n^{2k+1}$ occurrences. For fixed $\mathbf b$ restrict the row variable $y$ to
$$
               Y_{\mathbf b}=\{y\in Y_0:p_i(y)\in A_{b_i}
                                                \text{ for all }i\}.
$$
Expand each disagreement bit there as $(1-g(p_i(y),c_i)w_{a_i b_i}(p_i(y)))/2$. For some fixed subset $I\subseteq[k]$, possibly empty, we obtain an absolute pairing bounded away from zero of the form
$$
   \left|n^{-(2k+1)}\sum_{\rm occurrences}
               \left\langle 1_{Y_{\mathbf b}}L_x G_{\mathbf c},
                                  W_{\mathbf H}\right\rangle_Y\right|
                                                    \ge\delta>0, \tag{6}
$$
where
$$
  G_{\mathbf c}(y)=\prod_{i\in I} g(p_i(y),c_i),\qquad
  W_{\mathbf H}(y)=\prod_{i\in I} w_{a_i b_i}(p_i(y)).
$$
Extend these functions by zero off $Y_0$ and take empty products to be one on $Y_0$. The norm and inner product on $Y$ use uniform probability on all $n$ points. In (6) $L_x(y)=L(y,x)$.

## 3. Recovering the product by a single filter

Keep $\Omega(n^{2k+1})$ occurrences with $\|L_x\|_2\le C$ for a fixed $C\ge1$ and absolute inner product in (6) at least $\delta/2$, using the second moment bound and at most $n^{2k}$ occurrences per $x$. For each of them choose the sign in
$$
           U=\pm 1_{Y_{\mathbf b}} L_x G_{\mathbf c}/C
$$
so $\langle U,W_{\mathbf H}\rangle\ge\lambda_0=\delta/(2C)$.

Use [filtered descent §2](filtered-descent.md) on the transposed **missing-cell** weight $(1-F)V$. The proof there applies verbatim because $1-F$ has the same cut limit, this weight is approximable by subtraction from $V$, and (1) of [rotation weights](rotation-weights.md) supplies its lower tail. Thus for fixed small $\epsilon>0$ we have an approximable $D(y,x)$ and a fixed $K\ge1$ such that
$$
  0\le D(y,x)\le K(1-F(x,y)),\qquad
        \left\||S|^{-1}\sum_{x\in S}D_x-1\right\|_2
                     \le\epsilon+o_\zeta(1)                     \tag{7}
$$
for every $S$ of size at least $\zeta n$ avoiding an exceptional set of at most $\epsilon n$ columns. Choose $\epsilon<\lambda_0/8$ sufficiently small that deleting those columns costs less than half the retained mass. Keep a positive fraction of roots having at least a fixed positive multiple of $n$ retained choices of $x$. At each take a uniform draw $d$ on any fixed positive fraction of its list, the full index $d$ being the joint occurrence.

Put $\widetilde Z_d=K^{-1}D_x G_{\mathbf c}$. For a second draw $d'$ at the same root the following comparison holds on $Y_{\mathbf b}$ in mean over the lists:
$$
           D_{x'}G_{\mathbf c'}=D_{x'} W_{\mathbf H}
                                                +o_{L^2}(1).      \tag{8}
$$
Indeed when $D_{x'}(y)>0$, (5) puts every $p_i(y)$ in the actual column $s_i(x')$ up to the stated errors. By [reverse words (6)](reverse-words.md) each factor then agrees on the active test. For a fixed $i$ the map from $x',y,a_i,b_i$ to the tested triangle and its row is injective, by the frozen maps and the first injection in §2. Hence $o(n^4)$ exceptional tests lift to $o(n^{2k+2})$ records by the other $2k-2$ indices. The angle exceptions in (5) cost $o(n^2)n^{2k}$ records. These bounds survive any fixed positive-density selections, and $K$ is fixed. This proves (8).

Project $\widetilde Z_d$ onto $\operatorname{diag}(G_{\mathbf c})E_0$, where $E_0$ is the column space of a rank $n^{o(1)}$ approximant of $D$, and call the result $Z_d$. The loss is $o(1)$ in mean squared norm, since the $x$ marginal has atoms $O(1/n)$ on the retained draws. The norm is at most one and the span at every $\mathbf c$ has dimension at most $n^{o(1)}$. Equations (7)–(8) and the support of $U$ now give for independent draws at each root
$$
                \mathbb E\langle U,Z_{d'}\rangle
                         \ge (\lambda_0-\epsilon)/K-o(1).         \tag{9}
$$
This remains true on every fixed positive fraction of the roots and all the indicated further list selections.

## 4. Projection cost and conclusion

Use simultaneous covariance selection as in [filtered descent §4](filtered-descent.md) to meet (7) there with $\lambda=\lambda_0/(4K)$ and arbitrarily small fixed bad mass $\xi>0$. The positive threshold is fixed before $\xi$. For every family of projections $B_{\mathbf c}$ of ranks at most $l=\lfloor n^\alpha\rfloor$,
$$
                   \mathbb E\|B_{\mathbf c} U\|_2^2
                         \le O_\xi(1)l\, n^{-2\alpha}=o(1).       \tag{10}
$$
In fact the selected draws have atoms $O_\xi(n^{-2k-1})$. At fixed $\mathbf b,\mathbf c$ each $x$ occurs at most once by the second injection in §2. The multiplier $1_{Y_{\mathbf b}}G_{\mathbf c}$ is a fixed diagonal contraction there. Summing the squared projected norms over $x$ and dividing by $n$ gives at most $l\|L/n\|_{\rm op}^2$ before the factor $1/C^2$, by the Frobenius bound. The sign of $U$ is immaterial. This proves (10).

Apply [filtered descent §3](filtered-descent.md) with $B=2k+1$, coarse label $\mathbf c$ and full draw $d$. It contradicts (9) after selection together with (10). This proves (4). In particular testing with the part of the transposed $R^k$ having normalized singular values at most $n^{-\alpha}$ gives a vanishing squared tail there. At most $n^{2\alpha}$ directions remain. Letting $\alpha$ decrease sufficiently slowly proves the approximation of $R^k$.

Finally use the polynomials $P_j(v)=1-(1-v)^j$. For each fixed $j$, the actual values $P_j(R)$ are approximable by adding the separate approximations of the powers. On $F=0$ they have vanishing $L^2$ norm because $0\le P_j(R)\le jR$. On $F=1$, the squared error is bounded on average by $\Pr(F=1,R\le\epsilon)+(1-\epsilon)^{2j}$. First choose $\epsilon$ by (3), then take fixed $j$ sufficiently large. Thus at every prescribed accuracy a rank $n^{o(1)}$ approximation of $F$ exists for all sufficiently large $n$. Equivalently its singular tail beyond every fixed power vanishes. Addition of the constant matrix and scaling give (1) for $f$. Exchange $X,Z$ for $h$ using the symmetry of [reverse words (3)](reverse-words.md).

The argument filters the entire product with **one** common actual or missing bit. The same proof gives approximability of all fixed powers of the unmoved $W$ by taking the identity maps, $Y$ as column variable, $X$ as row variable and the actual-cell filter. It does not prove a general theorem on products or quotients of $L^2$ approximants.


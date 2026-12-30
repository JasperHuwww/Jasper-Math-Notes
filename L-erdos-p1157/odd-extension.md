# Reversal of longer odd words forces full sign extensions

[PROOF, local draft, unrefereed] Adopt the half-density hypotheses and notation of [reverse words](reverse-words.md). Recall that $F,G,H$ are the shadows on $XY,XZ,YZ$, and $\widehat F=2F-1$, etc. A word with letters from $Z$ is applied to an input in $X$, using alternately $M_t$ and $M_t^{-1}$. The output for odd length belongs to $Y$. Write $K_k=K_k(X,Z;Y)$ for the fraction of inputs and words where **both** orders are defined, normalized by $n^{k+1}$. All three parts have size $n$. We keep the order of $X,Z$ in this notation since the symmetry in (3) of the earlier note is only used for $k=3$.

**Later result.** [Five reversals](five-reversals.md) excludes condition 1 in §1 unconditionally in the half regime. See [three reversals](three-reversals.md) for a separate result at length three.

**Update.** [Triangle correlation §§5–7](triangle-correlation.md) now gives the multiplicity input (13) with no separation at all under the odd hypothesis here. In §§3–4 below one can invoke that result in place of (10) of the approximate-label note. This removes the use of DHJ and the extra separation alternative in the product-of-norms argument. In the fixed correlation test the restriction $\rho<1/2$ needed for bounded clustering may be replaced by $\rho<1$ in the proof, though the resulting separation requirement becomes vacuous for large $\rho$.

## 1. Statement

The following three conditions are equivalent.

1. For some fixed odd $k\ge5$, $K_k=o(1)$.
2. There are signs $Z_p(x,y)$ for $p,x\in X$, $y\in Y$ such that
$$
 \begin{split}
 Z_p(x,y)&=\widehat G(x,P_y p) \qquad\text{if } F(p,y)=1,\\
 Z_p(x,y)&=-Z_p(M_t^{-1}y,M_t x)\qquad\text{if the move is defined},
 \end{split}
 \tag{1}
$$
apart from $o(n^3)$ triples and $o(n^4)$ quadruples respectively. Here $P_y p$ is the letter at row $p$, column $y$.
3. For every fixed odd $k\ge3$, $K_k=o(1)$.

Under these conditions let $\tau$ be a uniform loose triangle with missing outer pairs as in (5) of [reverse words](reverse-words.md),
$$
 (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad (a,b,c)\text{ outer}.
$$
Then with an independent uniform $p\in X$,
$$
 \Pr_{\tau,p}\big(F(p,s)=1,\quad Z_p(a,b)\ne\widehat G(p,c)\big)=o(1).
 \tag{2}
$$
In (2) there is **no** condition $F(p,b)=1$. This removal of the restriction permits a new application of the multiplicity estimates.

**Consequence.** Suppose distinct columns of $\widehat F$ have normalized inner product at most $o(1)$ uniformly, and distinct columns of $\widehat G$ have normalized Hamming distance bounded away from zero. Then
$$
 \liminf_n K_k(X,Z;Y)>0\qquad\text{for every fixed odd }k\ge5.
 \tag{3}
$$
Here no scale bound for any of the three operator norms is required, and no second orientation of the reversal hypothesis is used. Section 4 gives a variant. This consequence uses the approximate-label result, hence density Hales–Jewett. It does not assert (3) for $k=3$ alone.

## 2. Saturating an odd power

Let $A$ be the symmetric diagonal walk on $XY$ with undefined moves acting by zero, and let $\beta=1/4$. We also write $A$ for the operator acting separately on each $p$-slice of the space of triples $(p,x,y)$. Inner products on this space include the uniform mean over $p$. Define
$$
 D_p(x,y)=F(p,y),\qquad f_p(x,y)=D_p(x,y)\widehat G(x,P_y p),
 \qquad B=(D+f)/2 .
$$
We have $|f|=D$, $A1=\beta+o_{L^2}(1)$, $AD=\beta/2+o_{L^2}(1)$, and $\mathbb E f=o(1)$. For the third estimate use §2 of the earlier note with $X,Y$ interchanged, applied to each $D_p$ after subtracting its mean, and the degree concentration for $F$. For the last estimate use the cut estimate on $\widehat G$ with the injective relabelling of columns for each $p$.

For $h=k-2\ge1$, the projected trace formula (4) of the earlier note now gives
$$
 4K_k=4\langle B,A^h B\rangle=\beta^h/4+\langle f,A^h f\rangle+o(1).
 \tag{4}
$$
In particular if $K_k=o(1)$ with $k\ge5$ odd, write $g=Af$ and $l=k-4\ge1$. Since $|g|\le AD$ and $l$ is odd,
$$
 \beta^{l+2}/4+o(1)
 =-\langle g,A^l g\rangle
 \le\langle g^2,A^l1\rangle
 =\beta^l\|g\|_2^2+o(1)
 \le\beta^{l+2}/4+o(1).
$$
The first bound uses $-uv\le(u^2+v^2)/2$ on the entries of the nonnegative matrix $A^l$. Equality to within $o(1)$ gives $|g|=\beta/2+o_{L^2}(1)$ since $(AD-|g|)^2\le(AD)^2-g^2$. It also gives
$$
 \mathbb E_{p,u}\sum_v (A^l)_{uv}\big(g_p(u)+g_p(v)\big)^2=o(1)
$$
where $u,v$ range over the grid. By Cauchy–Schwarz and the row-sum bound, $\|(A^l+\beta^l I)g\|_2=o(1)$. The ratio $(t+\beta)/(t^l+\beta^l)$ has a continuous extension to $[-1,1]$ because $l$ is odd. The spectral theorem therefore gives $\|(A+\beta I)g\|_2=o(1)$.

Set $Z=-\operatorname{sign}g$ with arbitrary signs on zeros. Then $g=-(\beta/2)Z+o_{L^2}(1)$ and $AZ=-\beta Z+o_{L^2}(1)$. Expanding the single-step mean of $(Z_p(u)+Z_p(v))^2$ gives the second part of (1). For agreement on the specified positions,
$$
 -\beta/2+o(1)=\langle g,Z\rangle=\langle f,AZ\rangle
 =-\beta\langle f,Z\rangle+o(1).
$$
As $\mathbb E D=1/2+o(1)$ this proves the first part of (1).

Conversely, given (1), $f=DZ+o_{L^2}(1)$. A fixed odd path of length $h$ has opposite endpoint signs except at $o(1)$ unconditioned mass, by the substochastic row and column bounds. Therefore $\langle f,A^h f\rangle=-\langle D,A^h D\rangle+o(1)$, which proves condition 3 via (4). This finishes the equivalence. The proof also gives uniqueness of the extension in mean Hamming distance. Indeed (1) implies $Af=A(DZ)+o_{L^2}(1)=-Z\,AD+o_{L^2}(1)$, which fixes $Z$ up to $o(1)$.

To obtain (2), first use the flip at $t$ between $(a,b)$ and $(r,s)$. When $F(p,s)=1$ the first part of (1) identifies $Z_p(r,s)$ with $\widehat G(r,P_s p)$. The angle at $s$ gives the opposite sign to $\widehat G(p,c)$. Each exceptional triple at the occupied position or bad angle at $s$ has at most $n$ choices of $t$, and the exceptional sign moves have already been counted on the correct $n^4$ scale.

## 3. Multiplicities and full columns

Write $m=m(a,b,c)$ for the number of preimages of an outer triple. Given the outer triple its $m$ internal $s$'s are distinct. Denote their set by $S$. Conditional on this triple the triangle is uniform on the $m$ choices. Assume first the upper inner-product bound on $\widehat F$ from §1, and write $\epsilon_n=o(1)$ for a nonnegative upper bound. Then
$$
 \mathbb E_p\left|\frac1m\sum_{s\in S}\widehat F(p,s)\right|^2
 \le 1/m+\epsilon_n .
 \tag{5}
$$
Condition 1 of §1 implies $K_3^Y=o(1)$. Under the same column hypothesis, (10) of [approximate labels §7](binary-labels.md) implies $m\to\infty$ in probability over $\tau$, since $\|\widehat G\|_{\rm op}=o(1)$. Thus (5) and (2) imply
$$
 \mathbb E_{\tau,p}\,1_{\{Z_p(a,b)\ne\widehat G(p,c)\}}=o(1).
 \tag{6}
$$
Indeed the fraction of $s\in S$ with $F(p,s)=1$ is $1/2+o_{L^1}(1)$ in this law, and the discrepancy in (6) does not depend on the particular preimage chosen.

Resample a uniform triangle at the same outer pair $(a,b)$, writing $c'$ for the new third outer vertex. The marginal of the resampled triangle is uniform. By (6), $\widehat G(\cdot,c)$ and $\widehat G(\cdot,c')$ have mean normalized Hamming distance $o(1)$. Under separation this implies $c=c'$ with probability $1-o(1)$. Let $N(a,b)=\sum_d m(a,b,d)$. The conditional probability of preserving $c$ is $m(a,b,c)/N(a,b)$. The common-neighbour estimate and the three angle estimates give $N(a,b)=(1/4+o(1))n$ in probability in this law, as detailed in [reverse words §9](reverse-words.md). Consequently $m/n\to1/4$ in probability. This contradicts [angle completion §5](angle-completion.md), proving (3) by subsequences.


## 4. Weaker separation tests

Here are two alternatives under which (3) still holds.

**A fixed amount of correlation.** Suppose for some $0\le \rho<1/2$ that the pairwise upper bound on distinct $\widehat F$ columns is $\rho+o(1)$ and the minimum normalized Hamming distance of distinct $\widehat G$ columns has liminf strictly greater than $2\rho/(1+\rho)$.

First the proof of (10) of [approximate labels §7](binary-labels.md) still works for the $\widehat F$ condition with this $\rho$. The only use of its upper inner-product bound was bounded clustering of the $W$ labels on a $b$-matching. If $l$ sign columns are at distance at most $\sigma$ from a common sign vector on the matching, the normalized squared norm of their arithmetic mean on all of $X$ is at least $(1/2-o(1))(1-2\sigma)^2$, by Cauchy–Schwarz against the centre on the matching. Its upper bound is $\rho+1/l+o(1)$. Choose $\sigma>0$ small and then $l$ large to get a contradiction. This proves bounded clustering and hence $m\to\infty$ in probability as in §3.

Given an outer triple put $V(p)=m^{-1}\sum_{s\in S}\widehat F(p,s)$. Its mean is $o(1)$ in mean absolute value over triangles by degree concentration at a random internal $s$. Its second moment is at most $\rho+1/m+o(1)$. Write $D_*$ for the rows at which $Z_p(a,b)$ and $\widehat G(p,c)$ disagree. By (2), $\mathbb E_p 1_{D_*}(1+V)=o(1)$ in mean over the outer triple. Thus for $d=|D_*|/n$, Cauchy–Schwarz on the covariance of $1_{D_*}$ and $V$ gives
$$
 d\le\sqrt{d(1-d)(\rho+1/m+o(1))}+o(1)
$$
outside vanishing mass. Hence $d\le\rho/(1+\rho)+o(1)$ in probability. Applying this bound to both triangles in the resampling in §3 still forces $c=c'$ with probability tending to one.

**A product of operator norms.** Write $\gamma_F,\gamma_G$ for the normalized operator norms of the sign kernels. Assume the hypotheses for (10) of the approximate-label note on $\widehat F$ or $\widehat H$, and suppose
$$
 n\gamma_F^2\gamma_G^2=o(1).
$$
Then the variance bound (5) can be replaced by $n\gamma_F^2/m$, by applying $\widehat F$ to $1_S$. This tends to zero in probability by that (10), and the actual left side of (5) is bounded by one. Thus (6) holds. Only separation of the $\widehat G$ columns is needed to finish. For instance the condition on $\widehat F,\widehat H$ and the product condition both hold if $\gamma_F=O(n^{-1/2})$.

More generally (6) implies that two independent choices of $c$ over the same sampled outer pair have $\widehat G$ columns at mean Hamming distance $o(1)$. Since [angle completion §5](angle-completion.md) prevents the labels from agreeing almost always, without separation the conclusion is a positive mass of distinct near-identical columns in **this weighted sampling law**. It need not be a positive fraction of uniform pairs of columns.

## 5. Simple cycles and disjoint integer relations

For every fixed odd $k\ge3$ with $\liminf K_k>0$ in the half-density regime there are $\Omega(n^{k+1})$ distinct supports of relations (17) of [approximate labels §9](binary-labels.md) with exactly $2k$ different edges and coefficients in $\{-1,1\}$ on their support. They each use $k$ vertices of $X$, $k$ of $Z$ and $k+1$ of $Y$. In particular there are $\Omega(n^2)$ such relations of that one length with pairwise disjoint supports.

Indeed for each simultaneous definition let $E_i$ be the edge traversed in the first order at step $i$ and $E'_i$ that in the reversed order at its step $i$. Use the signed sum
$$
 \sum_{i=1}^k(-1)^{i-1}(r_{E_i}-r_{E'_i})
    =e_{P_wx}-e_{P_{w^*}x}.
 \tag{7}
$$
Within each traversal the internal projected vertices cancel. The two initial vertices coincide, and position $i$ in the first order and $k+1-i$ in the second use the same letter with opposite coefficients since $k$ is odd.

Repeated letters cost $O_k(1/n)$ unconditioned mass. For any two different path positions in the same part, their lists of formal letter indices have different underlying sets except at the two initial positions and the two final positions. Fix $x$ and all letters except one indexed by the symmetric difference. The path value using this letter is injective in it wherever defined by linearity and the partial bijections in the remaining suffix. The other position is then fixed. Thus each unintended equality costs $O(1/n)$. Equality of final outputs costs $o(1)$ by [reverse words (1)](reverse-words.md). This proves the claimed vertex counts and distinctness of the edges. Any one support determines the two ordered paths up to boundedly many choices.

The $XZ$ projection is a single simple cycle. Denote the projected edges in the first order by $A_i$, and those in the second order, indexed by **the same letter** as in the first, by $B_i$. The two edges $A_i,B_i$ meet at letter $i$. The $X$-pairs are $A_1,B_k$ at the initial row, $A_{2j},A_{2j+1}$ and $B_{2j-1},B_{2j}$ for $1\le j\le(k-1)/2$. Starting with $A_1,B_1,B_2,A_2,A_3,B_3$ and continuing in increasing letter order therefore traverses the entire cycle. This also proves minimality for a relation with boundary only in $Y$ on this support. Balance at every $X,Z$ vertex forces its two coefficients to sum to zero. A nonzero relation must use the whole cycle.

Finally a prescribed edge in a prescribed path position fixes the letter at that position, and after the other $k-1$ letters are chosen the initial row is recovered by the inverse prefix. Thus each edge is in $O_k(n^{k-1})$ of the counted supports. Greedy selection gives the disjoint packing.

This produces length ten in particular under §1 or §4. It does not shorten every relation to six edges. The minimum-support observation explains why such a shortening would need information from outside an individual ten-edge support.


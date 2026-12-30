# Locating a single singular interval by using both ends of a cross

[PROOF, provisional hand proof] The trilinear summation here is from [matching scales §2](matching-scales.md). For an actual cross of independent cells it applies twice, with the two roles interchanged. No flip, separation, or uniform distribution of the singular energies over columns is required. This gives a weakening of the spectral assumption of [six at positive density](six-at-density.md).

## 1. A finite two-sided estimate

Take any two partial Latin squares $D,D'$ on parts of size $n$. On an ordered pair $e=(x,y,z)\in D$, $e'=(u,s,v)\in D'$ use a product of the following arbitrary real weights of modulus at most one.

* Individual weights on the two cells.
* Separate weights on each of the five pairs $(x,v),(y,u),(y,v),(z,u),(z,s)$.

These are precisely the other five different-part crosses. Multiply by $A(x,s)$ and sum over the pairs in denominator $n^4$, writing the result as $\mathcal L(A)$. The same statement applies after freezing any fixed number of further cells with the same sorts of weights. A further factor on $(z,v)$ is allowed, as it is an individual source weight in either description of §2.

Let $P$ have row and column probability $L^2$ norms at most one. Let $P_i$ retain the singular indices $2^i,\ldots,2^{i+1}-1$, in the original entry units, with zero padding. Write $a_i=\|P_i\|_2^2$ for the squared probability norm on the full product. For any collection $\mathcal I$ of bands and $\Delta=\max_{i\in\mathcal I}a_i$ we have
$$
 \sum_{i\in\mathcal I} |\mathcal L(P_i)|
       \ll (1+\log(1/\Delta))^{2/3}\Delta^{1/6}.                    \tag{1}
$$
Interpret the right side as zero at zero. In particular a contribution bounded away from zero forces an **individual** contributing band of energy bounded below. This follows by discarding bands of energy below a small fixed threshold using (1), leaving boundedly many. This assertion also holds for an average of absolute contributions over additional frozen cells, by the same uniform estimate.

## 2. Removing the small columns

For $v$ fixed, $e'$ is a partial function of $s$. Thus the functional is an average over $v$ of tests
$$
 n^{-3}\sum_{(x,y,z)\in D,\,s}
                U(x,y,z)A(x,s)B(y,s)C(z,s),                     \tag{2}
$$
with all three other factors bounded by one. The restriction $(x,v)$ is in $U$. In the reverse direction freeze $z$ and use $D'$ with $x$ the independent test. In both descriptions the argument is the actual matrix $A$ or its transpose, with no change to the indices of its singular bands.

For a trilinear test (2) we record the error from small columns, allowing the following generalization. Let $A_i$ be any family with
$$
 \operatorname{rank}A_i\le 2^i,\qquad
 \sum_i2^i\lambda_1(A_i)^2\le3,\qquad
 \sum_i\|A_i(:,s)\|_2^2\le1\quad\text{for every }s,               \tag{3}
$$
where $\lambda_j(A)=\sigma_j(A/n)$. Dyadic bands of a matrix of column norms at most one satisfy these by projection and summing over the preceding bands. So do subfamilies with arbitrary signs and separate restrictions of each band to a set of rows or columns.

Discard from $A_i$ only columns of norm at most $\epsilon$. The sum over $i$ of the absolute errors in (2) is at most
$$
     C_0\epsilon\big(1+\log(1/\epsilon)\big),\qquad 0<\epsilon\le1
                                                                    \tag{4}
$$
for an absolute $C_0$. Here are details. Set $X_i$ equal to the discarded columns with zeros elsewhere, and expand $B,C$ into their dyadic bands $Y_j,Z_k$. All three families satisfy (3). For any permutation $M,N,L$ of a triple of matrices, the corresponding absolute trilinear test is bounded by
$$
   \sqrt{\operatorname{rank} M}\ \lambda_1(N)
     \left(\mathbb E_s\|M(:,s)\|_2^2\|L(:,s)\|_2^2\right)^{1/2}. \tag{5}
$$
Indeed fix the vertex indexing $L$, pull $M$ by the matching to the row axis of $N$, multiply rows by the cell weights and columns by the selected row of $L$. Pair nuclear norm against operator norm, then use Cauchy over the fixed vertex. Dropping the matching restriction bounds the column norms as in (5).

Sort the indices as $l,l+d,l+d+e$, $d,e\ge0$. Fix offsets and order. Put the least index first and largest second in (5). Summing over $l$ costs at most $\sqrt3\,2^{-(d+e)/2}$ by Cauchy, using (3) and dropping the last column norm. If $X_i$ is not in the largest slot, drop its column norm instead at cost $\epsilon$ and retain the other column norm in Cauchy. The resulting bound is $\sqrt3\,\epsilon\,2^{-(d+e)/2}$. If $X_i$ is in the largest slot, use also (5) with the least index first and the **middle** index second. This gives $\sqrt3\,\epsilon\,2^{-d/2}$ after summation over $l$. Thus in every order the cost is at most $\sqrt3\,2^{-d/2}\min(\epsilon,2^{-e/2})$. Sum the geometric tail after $e=2\log_2(1/\epsilon)$ and bound each earlier term by $\epsilon$ in that sum. This proves (4), including absolute values.

## 3. The second end

First apply (4) to $P_i$ on the $s$ axis in the forward description. This leaves $P_i1_{S_i}$, with $S_i$ the columns of original norm above $\epsilon$. Use the reverse description for their transposes. The resulting matrices are restrictions to rows in the new coordinates. They still satisfy (3), regardless of the choice of $S_i$. Thus (4) can be used again. The remaining matrix is supported on $I_i\times S_i$, and
$$
                  |I_i|/n,\ |S_i|/n\le a_i/\epsilon^2 .
$$
Here $I_i$ uses the row norms **after** the first restriction. In the full independent cell denominator the $(x,s)$ marginal is dominated by uniform. Hence the retained sum is at most
$$
                \sum_{i\in\mathcal I}\sqrt{a_i}\,a_i/\epsilon^2
                      \le\sqrt\Delta/\epsilon^2 .                \tag{6}
$$
Take $\epsilon=\Delta^{1/6}(1+\log(1/\Delta))^{-1/3}$ in (4) and (6). This proves (1).

## 4. A weaker spectral criterion for all crosses

In (1) of [six at positive density](six-at-density.md) keep the first line but replace the second by
$$
 \lim_{j\to\infty}\limsup_n\
       \sup_{j\le r\le C k_n}\sqrt r\,\lambda_r(F)=0
                   \quad\text{for each fixed }C>0,               \tag{7}
$$
taking an empty supremum as zero. The same conclusions hold. In particular if $N(D)=O(n^2)$ it suffices to have $\sqrt r\,\lambda_r(F)=o(1)$ along every sequence $r\to\infty$ with $r=o(n)$. This allows a total positive energy spread over many such intervals.

Indeed, use the same positive main term and telescope the $XY$ slots. Freeze all cells except the two incident to a contributing slot, retaining a positive absolute value of the two-cell functional on $R=F-P$. By (1) some individual band of $R$ has a nonvanishing absolute contribution. Put $r=2^i$ for its first index. Thus $\sqrt r\,\lambda_r(R)$ is bounded below and $r\to\infty$ by the cut bound on $R$. By singular value interlacing
$$
 \lambda_r(R)\le\lambda_{\lceil r/2\rceil}(F)
                       +\lambda_{\lceil r/2\rceil}(P).
$$
The second term times $\sqrt r$ tends to zero by the uniform small squared tail of $P$. Now freeze $v$ in (2) at a contributing value for this band. Equations (4)–(6) of [six at positive density](six-at-density.md) apply with $Q=R_i$, since its column norms are at most one and $\lambda_1(Q)\le1/\sqrt r$. Thus at least $c n^4$ rectangles of $D$ have multiplicity at least $cr$, and their four-entry correlation against **this same band** has absolute value at least $c$. The first line of (1) in that note implies $r=O(k_n)$. This contradicts (7).

The estimate can use either orientation of the tested plane. On a failure, the same contributing band gives (6) of that note for the opposite orientation too, with the transposed band, by the reverse description. The rectangle families need not coincide. With no available plane satisfying (7), this argument gives no six-cross conclusion.

## 5. All three planes must participate

Let $E$ have any fixed positive lower density. In this section all six crosses per pair are tested in $E$. Fix $h\ge2$ and let $D\subset E$ have fixed positive lower density. In each orientation permit a different scale in the first line of (1) of [six at positive density](six-at-density.md), and use $k_n$ for their maximum. Formula (2) there works in all orientations, by the cube identification in [arm energy §1](ramsey/arm-energy.md).

**Necessary condition.** Suppose only $o(n^{2h})$ tuples in $D$ have all crosses in $E$. On a further subsequence there are three ranks $r_F,r_G,r_H$ such that, for every permutation $(M,M',M'')$ of the three shadows of $E$,
$$
 \boxed{\quad r_M\longrightarrow\infty,\quad
      r_M=O(k_n),\quad \sqrt{r_M}\lambda_{r_M}(M)\gg1,\quad
                   r_M=O(r_{M'}r_{M''}).\quad}                    \tag{8}
$$
This strengthens §4. In particular with $N(E)=O(n^2)$ all three ranks must be sublinear, and it suffices to exclude a triple as in (8) with $r_M=o(n)$ for all planes. The assertion is conditional on the scarcity of the fully occupied pattern. It does not exclude that scarcity unconditionally.

The full six-factor comparison below uses the argument of [cross scales §§4–5](ramsey/cross-scales.md). The new points are the two-end selection, the positive main term for **each** plane separately, and the combination of the possible two-plane obstructions. We use only individual cell marks throughout this section.

### 5.1. Picking the plane before expanding

Take step-approximable cut models $P_M$ of all three shadows as in §2 of the preceding note. Write $R_M=M-P_M$. All three residuals are bounded by one and have vanishing normalized operator norm. For each chosen plane, say $F$, change **just that plane** to its model on every pair. The resulting count is bounded below by the main-term proof in that note, even with $XZ,YZ$ tests restricted to $D$. Thus if the original count tends to zero, telescoping yields two unfrozen cells with a contributing $R_F$ slot, as in §4. On this pair expand all other slots into models and residuals, keeping any slot already replaced by its model unchanged. Every model factor can be replaced to arbitrary fixed accuracy by a bounded step matrix. Indeed two endpoints on distinct independent cells have joint density at most one in the full denominator. Expand the finitely many step rectangles and absorb their single-endpoint factors into individual cell marks. Choose the approximation accuracy **before** expanding the rectangles, then choose a contributing term. Terms involving the other frozen cells are individual weights or constants.

Thus there is a nonvanishing two-cell monomial in residuals containing $R_F$. If exactly one direction of any plane appears, freeze the two vertices of the remaining part. The other slots separate on the two matching variables. The single residual then costs $o(1)$ by its operator norm after partial injections. For the case of both slots in just one plane, parameterize both cells by the two coordinates of that plane. The count takes the form
$$
       \mathbb E_{x,y,u,s} U(x,y)V(u,s)R_F(x,s)R_F(u,y).
$$
Here $U,V$ include definedness. Freeze $u,y$ to apply the cut bound on $x,s$. This eliminates the case. Hence for each chosen plane only two alternatives remain.

### 5.2. Two planes

Suppose just $F,H$ occur, each in both directions. Write the cells as $(x,y,z),(u,s,v)$. The factors are $R_F(x,s),R_H(s,z),R_F(u,y),R_H(y,v)$. Select one contributing band in each of the **first two** slots. For the first, §1 applies directly. For the second, the first selected band may be unbounded. Clip it at a fixed level $L$. The error is at most $1/L$ even with a union of bands in the second slot, by fixing $s$ and using the product domination of $x,z$ in the first cell. Consequently a union of bands of vanishing maximum energy in the second slot has negligible contribution. If the largest individual absolute contribution is $\gamma=o(1)$, discard the bands of energy $>\sqrt\gamma+1/n$. Their combined contribution is at most $\gamma/(\sqrt\gamma+1/n)$. This leaves a negligible union, a contradiction. Both selected slots now have nonzero energy bounded away from zero by Cauchy. Their ranks tend to infinity. Clip the other selected slot to recover the rectangle bound of §4 for each.

Use $s$ as an independent test and integrate the second cell at fixed $y,s$. This gives a bounded multiplier on $y,s$ and an individual first-cell mark. At fixed $y$ the $x,z$ coordinates of the first cell are matched. The normalized nuclear norm of the band on $x,s$ is at most the square root of its rank bound, and the operator norm of the other is at most the reciprocal square root of its starting rank. Restriction, matching, row and column weights do not increase these bounds. Interchanging the bands forces the two starting ranks comparable. The same proof applies to each choice of two planes. After interlacing as in §4 this gives a common rank for both original shadows, by taking the smaller of the two transferred ranks.

### 5.3. All planes

For reference here are the slots in the order used in [cross scales](ramsey/cross-scales.md), with our coordinate names.
$$
 A=R_F(x,s),\quad B=R_H(s,z),\quad C=R_G(u,z),\quad
 D_0=R_G(x,v),\quad J=R_F(u,y),\quad L_0=R_H(y,v).
$$
Select bands in the first four, keeping the last two bounded. At fixed second cell, absolute values and projection of the first cell onto $x,z$ bound the integrand after summation by
$$
         (\mathbb E_x |A D_0|)\,(\mathbb E_z |B C|).
$$
Each bracket is at most one. For a clipping error keep its bracket and drop the other. The second cell projects injectively onto each of $s,v$ and $s,u$, so averaging leaves a bound by the mean absolute clipping error alone, at most $1/L$ at level $L$. This holds with any bands or unions in the other three slots. Thus the selection and unclipping of §5.2 work successively. Every selected band has positive energy, and after clipping the other three, §4 gives the same multiplicity and rank bounds as before.

Write $a,b,c,d$ for the four starting ranks respectively. Fixing $y,s$ and clipping $A,B$, compare $C,D_0$ on the two matching variables by nuclear and operator norms in both orders. Thus $c\asymp d$. For the other comparisons use (5) with a bounded third factor, which costs only a constant times the probability norm of the rank-controlled factor. The following table specifies each application. The last column is the one additional band to clip.
$$
\begin{array}{c|c|c|c|c}
\text{frozen}&\text{independent test}&\text{operator}&
           \text{rank-controlled product}&\text{clip}\\ \hline
 v&s&A&B C&D_0\\
 u&s&B&A D_0&C\\
 y&z&C&A B&D_0
\end{array}
$$
In the first row $u$ is a partial injection of $s$ at fixed $v$. In the second $v$ is a partial injection of $s$ at fixed $u$. In the last row the source is the **second** cell, and $x$ is a partial injection of $z$ at fixed $y$. Thus the displayed products have ranks at most $bc,ad,ab$ respectively. Their squared norms average to at most one in the frozen parameter. For example in the last row use $y\mapsto x$ injective at fixed $z$ and the column norm of $A$ at $s$, then average $B^2$. The remaining bounded weights are source weights, test weights or the third mask in (5). We obtain
$$
                 a=O(bc),\qquad b=O(ad),\qquad c=O(ab).
$$
Interlacing as in §4 proves (8) with ranks comparable to $a,b,c$.

### 5.4. Combining the alternatives

Pass to successively finer subsequences for the three chosen planes in §5.1. If any has the full monomial we are done. Otherwise each plane belongs to a comparable pair from §5.2, and the pairs cover all three planes. Choose a pair of largest common rank on a further subsequence. Use this same rank for both of its planes and a no-larger common rank from a pair involving the third plane for that third plane. All three product inequalities follow. This proves (8).

For example, if the only possible unbounded sublinear ranks of positive $\sqrt r\,\lambda_r$ are $n^{a+o(1)}, n^{a+o(1)}, n^{b+o(1)}$ on the three planes with $0<2a<b<1$, (8) is impossible at quadratic count. In this example two of the planes may share a scale. No realizability assertion is needed for this comparison of criteria.

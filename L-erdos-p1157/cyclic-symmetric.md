# Fully cyclic symmetric return test for partial Latin squares

[PROOF, local draft] This removes both joins in the symmetric test of [centred-returns §6](centred-returns.md) at every fixed half length $l\ge5$. It uses the two-join estimate of the parallel local [review §5](ramsey/review-12-122.md). The new step is a comparison of the whole unprojected trace with its centred symmetric part. Partial matching domains are allowed throughout.

## 1. Statement

Use $W$ on ordered distinct pairs of rows and columns, $E=E_{++}$, the projection onto separately centred symmetric pairs, and the score $H_n^+$ of (10) of [centred returns](centred-returns.md). Put
$$
T_l=\operatorname{tr}W^{2l},\qquad R_l=\operatorname{tr}(E W^{2l} E).
$$
For each even word $w$, use $R_w,C_w$ for the two partial injections on rows and columns. Write
$$
C_l=n^{-2l}\sum_{w\ \mathrm{cyclically\ reduced}} H_n^+(R_w)H_n^+(C_w)
$$
where no adjacent letters may agree, including the last and first. For arbitrary partial Latin squares of order $n\ge3$ we have
$$
T_l\le C(1+R_l)\qquad(l\ge1)
\tag{1}
$$
with an absolute constant. Consequently, for each fixed $l\ge5$,
$$
|C_l-R_l|=o(1+R_l).
\tag{2}
$$
All errors are uniform in the square. In particular any fixed-density marked subset with $o(n^3)$ boxes forces $C_l$ bounded away from zero in that host. For the actual matching family at the half-density borderline this gives $\liminf C_l\ge3\cdot2^{-8l}$. No upper bound on the unprojected trace is assumed. The signed sum $C_l$ does not have to be nonnegative for short lengths.

## 2. A tensor inequality for a family of matrices

Let $A_s$ be real matrices between two finite-dimensional spaces, with mean $A$, and let $\Sigma$ exchange the two factors. On the tensor product of target and source define the self-adjoint operator
$$
U=\mathbb E_s (A_s\otimes A_s^*)\Sigma .
$$
For every integer $l\ge1$,
$$
\operatorname{tr} U^{2l}\ \ge\
\left(\operatorname{tr}(A^*A)^l\right)^2 .
\tag{3}
$$
Choose orthonormal left and right singular vectors $u_i,v_i$ for the positive singular values $\sigma_i$ of $A$. Put $h_i(s)=\langle u_i,A_s v_i\rangle$. Then
$$
\langle u_i\otimes v_j, U(u_j\otimes v_i)\rangle
=\mathbb E_s h_i(s)h_j(s)=K_{ij}.
$$
By Jensen on each unit vector's spectral measure and orthonormality,
$$
\operatorname{tr} U^{2l}
 \ge \sum_{i,j} \|U(u_j\otimes v_i)\|^{2l}
 \ge \sum_{i,j} K_{ij}^{2l}.
$$
The last sum is the squared norm of $\sum_i h_i^{\otimes 2l}$ in the tensor power of real $L^2(s)$. Taking its inner product with the constant one gives $\sum_i\sigma_i^{2l}$. Cauchy–Schwarz proves (3). There are no assumptions on commutativity, signs or independence of the two occurrences of $A_s$.

## 3. Application to unordered pairs

On **unordered** distinct pairs take $A_s$ to be pullback from column pairs to row pairs by the $s$-matching, zero on undefined inputs. Then $U$ is the uncentred symmetric-symmetric part of $W$. Write
$$
g(\pi)=\binom{f(\pi)}2+c_2(\pi)
$$
for the number of fixed unordered pairs of a partial injection, where $f$ counts fixed points and $c_2$ counts two-cycles. With expectations on all words of length $2l$ put
$$
D_l=\mathbb E g(R_w)=\mathbb E g(C_w),\qquad
S_l=\mathbb E g(R_w)g(C_w).
$$
By expanding the products, $D_l=\operatorname{tr}(A^*A)^l=\operatorname{tr}(AA^*)^l$, and $S_l=\operatorname{tr} U^{2l}$. The equality for either starting side uses the two alternating orders of the maps. In particular (3) gives
$$
S_l\ge D_l^2,\qquad
T_l=\mathbb E(f(R_w))_2(f(C_w))_2\le4S_l .
\tag{4}
$$
The first inequality is specific to the **average** over words. It need not hold for arbitrary couplings of two random partial permutations.

Now the explicit projection correction satisfies
$$
|H_n^+(\pi)-g(\pi)|\le C_0(1+\sqrt{g(\pi)})
\tag{5}
$$
by $d,e\le n$, $f\le1+\sqrt{2g}$ and formula (10) there. No assumption on domain size or overlap is needed. Write $X=g(R_w),Y=g(C_w)$. By (5), Cauchy–Schwarz and (4),
$$
\begin{aligned}
|R_l-S_l|
&\le C_1\big(1+D_l+\sqrt{D_l}+\sqrt{S_l D_l}\big)\\
&\le C_2(1+S_l^{3/4}).
\end{aligned}
\tag{6}
$$
In detail $\mathbb E X\sqrt Y\le\sqrt{\mathbb E X\,\mathbb E XY}$ and $\mathbb E\sqrt{XY}\le D_l$. This proves (1), and also $R_l/S_l\to1$ whenever $S_l$ diverges.

## 4. Removing adjacent repetitions

Let $V_l$ average length-$l$ words with internal repeats assigned zero, still dividing by $n^l$. The two-half statistic is $B_l=\|V_l E\|_{\rm HS}^2$. To compare it to $R_l$ at potentially large trace one needs a Hilbert–Schmidt bound. Entrywise nonnegativity gives
$$
0\le W^l-V_l\le (l-1)W^{l-2}/n
$$
for $l\ge2$, since the square of a matching move is a diagonal domain projection bounded by the identity. Thus
$$
|\sqrt{R_l}-\sqrt{B_l}|
 \le\|(W^l-V_l) E\|_{\rm HS}
 \le (l-1)n^{-1}\sqrt{T_{l-2}}.
\tag{7}
$$
The inequality is entrywise only **before** multiplication by $E$. Use the contractivity of right multiplication by a projection in Hilbert–Schmidt norm after taking the unprojected bound.

For completeness [review §5](ramsey/review-12-122.md) gives
$$
|B_l-C_l|\le 2 T_{l-1}/n .
\tag{8}
$$
Write a two-half word as $\operatorname{rev}(a)b$ with both halves internally reduced. The two remaining equalities are equality of the first letters of $a,b$ or equality of their last letters. With either or both equalities imposed, group the halves by the specified letters. Each group contributes a nonnegative squared Hilbert–Schmidt norm of a matrix sum times $E$. Dropping $E$ increases each such norm weakly. After that all entries are nonnegative, so relax to just one equality and rotate the unprojected trace to that join. The repeated letter costs at most $T_{l-1}/n$. Inclusion–exclusion gives (8) since each single condition and their intersection lies between zero and this bound. This does not assume $B_l\ge C_l$.

For $j=1,2$ spectral Hölder yields
$$
T_{l-j}\le n^{4j/l}T_l^{1-j/l}.
$$
Substitute (1) into this estimate and apply (7)–(8). For $l\ge5$ we get the uniform quantitative form
$$
|C_l-R_l|\le C_l' n^{4/l-1}(1+R_l)
\tag{9}
$$
where $C_l'$ depends only on the half length. The alternative interpolation in the review using $T_1\le n^3$ improves the exponent to $(4-l)/(l-1)$. This proves (2). The threshold $l=5$ corresponds to the ten-letter words.

## 5. Scope

This proves the fully cyclic symmetric dichotomy even for partial squares, and compares the positive projected and unprojected moments without any freeness assumption. The other symmetry types do not directly have the same scalar comparison (5), since a two-cycle carries a negative sign on oriented pairs. The argument does not infer a small upper bound for $R_l$ from absence of boxes. A structured partial system may have many returns.


## 6. Stronger deletion: all symbols distinct and no internal vertex identifications

The trace comparison (1) permits a stronger conclusion. In particular for fixed $l\ge5$,
$$
n^{-2l}\sum_{w\ \mathrm{all\ letters\ distinct}}
 H_n^+(R_w)H_n^+(C_w)
 =R_l+o(1+R_l).
\tag{10}
$$
This includes arbitrary non-neighbour repetitions. One can further require the two row and two column positions **at all stages** to be distinct within each vertex part across times, except between the initial and final states. This last assertion is about a path expansion including the signed endpoint kernel, defined next.

Write $L=2l$, and $N=(n)_2^2$ for the number of ordered states. In the point basis the transition matrix $W=n^{-1}\sum_s W_s$ has nonnegative entries, with $W_s$ the partial permutation move of the symbol. Given a valid path $v_0,\ldots,v_L$ with specified successive symbols, assign it weight
$$
n^{-L} E(v_L,v_0).
$$
The sum of these weights is $R_l$. The matrix $Q=|E|$ here denotes **entrywise** absolute values, and has $\|Q\|_{\rm op}=O(1)$ by the absolute row and column sums of (3) of [centred returns](centred-returns.md). For example each single-index equality term in that kernel has $n-1$ nonzero entries per row of coefficient $O(1/n)$, and the constant term is $O(1/n^2)$. Averaging over position swaps and taking the tensor product preserve an absolute bound.

For each of the following bad events we bound the sum of the **absolute** weights of the paths in it. Thus the union bound is valid for any combination of the exclusions. Use ordinary unnormalized Schatten norms $\|\cdot\|_{S_p}$, so $\|W\|_{S_L}^L=T_l$. In using trace Hölder below, a product with $h$ factors $W$ and other bounded operators costs at most $N^{1-h/L} T_l^{h/L}$ times the product of those operator bounds. The dimension factor is the Schatten norm of an inserted identity. This is the standard finite-dimensional Hölder inequality for singular values.

Here is a short justification of the matrix inequality. For a product of square matrices the product of its first $d$ singular values is at most the product, over the factors, of the first $d$ singular values of each. This follows by submultiplicativity on the $d$-th exterior power and the singular value decomposition. Thus for invertible factors the sorted log singular values of the product have partial sums bounded by those of the coordinatewise sums of the sorted log singular values. The same holds for sums of positive parts after subtracting any common threshold, by maximizing over the prefix length. Integrating these last inequalities against $p^2e^{pt}\,dt$ in the threshold $t$ gives the comparison of sums of $p$-th powers of singular values, for $p>0$. Scalar Hölder now bounds the Schatten norm of the product by the product of the factor norms with reciprocal exponents adding to $1/p$. Noninvertible factors follow by continuity. The absolute trace is at most the sum of the singular values by the singular value decomposition.

**Repeated symbols.** Prescribe any two positions occupied by the same letter. Sum over their common letter, fixing it before averaging the rest. The resulting trace has two contractions $W_s$, $L-2$ factors $W$, and the terminal factor $Q$. The cost of the equality is $1/n$. Thus the total absolute weight for this event is at most
$$
O\left(n^{-1}N^{2/L}T_l^{1-2/L}\right).
\tag{11}
$$
This proves (10) using (1).

**Repeated row or column vertices.** Fix two times $p<q$ and one position in the same part at each time. Exclude the pair of times $(0,L)$, where endpoint relations are tested by $E$ itself. Let $D_i$ and $D_i'$ be the two diagonal projections selecting value $i$ in the respective positions. Both families separately partition the state space. Write $j=q-p$. The restricted segment of length $j$ has matrix
$$
B=\sum_i D_i W^{j-1} W D_i' .
$$
For each $i$, $W D_i'$ has every row sum at most $1/n$ since the source and one specified output vertex fix the symbol if it exists. Its column sums are at most one by the matching property. Hence $\|W D_i'\|_{\rm op}\le n^{-1/2}$ by Cauchy–Schwarz.

For $j=1$ the blocks of $B$ have orthogonal inputs and outputs, so $\|B\|_{\rm op}\le n^{-1/2}$. For $j>1$ take $r=L/(j-1)$. If $r<2$, apply the argument below to the **other** segment across the endpoint kernel as described in the next paragraph. When $r\ge2$,
$$
\|B\|_{S_r}^r
 \le n^{-r/2}\sum_i\|D_i W^{j-1}\|_{S_r}^r
 \le n^{-r/2}\|W^{j-1}\|_{S_r}^r .
\tag{12}
$$
The first step uses the direct sum with respect to the input and output partitions. For the second, for any $A$ diagonalize each compression $D_i AA^*D_i$ on its own range. Scalar Jensen for the power $r/2$ on the spectral measure of each of these basis vectors bounds the sum by $\operatorname{tr}(AA^*)^{r/2}$.

Here is the detail for long segments, including the case in which an endpoint of the repetition abuts $Q$. By cyclicity the other segment is $W^{L-q} Q W^p$ between the two projections in reverse order. It has $j'=L-j\ge1$ transition factors. Choose the shorter segment, so the selected number $k=\min(j,j')$ is at most $L/2$. If the shorter segment crosses $Q$, use it in the form $A W$ when $p\ge1$, or its transpose when $p=0$, since then $L-q\ge1$. Thus there is always a terminal $W$ next to a selected projection. The other factor $A$ has $k-1$ copies of $W$ and at most one $Q$, and satisfies $\|A\|_{S_{L/(k-1)}}\le O(T_l^{(k-1)/L})$ by trace ideal Hölder, with the operator norm interpretation for $k=1$. The argument of (12) applies with this $A$ and the appropriate position projections. On the complementary segment simply use Hölder, with the single $Q$ charged just once in the entire trace. The result is
$$
O\left(n^{-1/2}N^{1/L}T_l^{1-1/L}\right)
\tag{13}
$$
for the absolute weight of the repetition. For $k=1$ the same bound follows directly from the block operator estimate.

Combining (1), (11) and (13), all deleted paths together have absolute weight
$$
O_l\left((n^{4/l-1}+n^{2/l-1/2})(1+R_l)\right)=o(1+R_l)
\qquad (l\ge5).
\tag{14}
$$
The same deletion bounds apply with $E=I$ and $T_l$ in place of $R_l$, without needing (1). In particular a positive lower bound for $R_l$ forces $\Omega(n^{2l})$ **actual** closed paths with distinct letters and no intermediate row or column repetitions, by $T_l\ge R_l$ and the unprojected deletion bound. In the unprojected case the endpoints agree. In the projected case the final state is linked to the initial one by the signed kernel, and an individual path need not close. Confusing the latter sum with an unsigned embedding count would lose the projection correction.

## 7. A direct consequence for configurations

In a dense partial Latin square with $o(n^3)$ boxes, there are $\Omega(n^{10})$ labelled copies of the following pattern. Use ten distinct pivots, and at each of the ten stages two row and two column vertices, all distinct per side across the stages, with stage ten identified with stage zero. The pivot at a stage sends both rows to the next columns and sends both columns back by the inverse matching to the next rows. These are forty distinct triples on fifty vertices. The pattern is four alternating cycles of length ten on the two non-pivot parts using the same ten pivot labels in phase. It has ample vertex slack relative to BES(7,4). The sharper content of (10) and (14) is a positive **signed** excess even on vertex-simple tracks. These results impose an obstruction, without yet extracting a forbidden four-edge subconfiguration.


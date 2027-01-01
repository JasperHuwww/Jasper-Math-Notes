# A four-step test for the actual fourth entry

[PROOF, provisional hand proof] This test uses powers of the row and column transitions separately. It concerns a genuine four-set. It requires a common mass assumption on one actual matching family. The path argument itself is finite and works for arbitrary partial Latin tables and arbitrary symmetric nonnegative substochastic transition matrices.

## 1. Quantities on the board

Use the row and column shadow sign $f=2F-1$. Let $P$ on $X$ and $Q$ on $Y$ be symmetric and substochastic. Write
$$
     \eta(P,Q)=n^{-2}\sum_{x,s,y,t}P(x,s)Q(y,t)
          1_{\{f(x,y)f(s,y)f(x,t)f(s,t)=-1\}}.
$$
For each actual $z$, index the entries through it by $i=(x_i,y_i,z)$ and set $d_{ij}=f(x_i,y_j)$, so $d_{ii}=1$. Take any symmetric nonnegative matrix $C_z$ on this index set such that
$$
        C_z(i,j)\le P(x_i,x_j),\qquad C_z(i,j)\le Q(y_i,y_j).
$$
In particular we can take the pointwise minimum. Its row sums are at most one by the matching property. Set
$$
  \alpha=n^{-2}\sum_{z,i,j} C_z(i,j),\qquad
  q=\sum_{z,i\ne j}1_{\{d_{ij}=d_{ji}=1\}},\qquad
  h_l=n^{-2}\sum_{z,i,j} C_z^l(i,j)1_{\{d_{ij}=d_{ji}=1\}} .
$$
Here $q$ counts ordered genuine successes at the chosen pivot orientation. In particular $q\le 12N$ for the number $N$ of unordered four-sets on at most seven physical vertices. The ordered pair of distinct matched entries fixes the orientation of the two crosses, each of which is a different actual entry.

We claim
$$
     \boxed{\quad \alpha^4\le 20\eta(P,Q)+
                          \sum_{l=1}^4(5-l) h_l .\quad}           \tag{1}
$$
With $P,Q$ positive semidefinite and $k=\min(\operatorname{tr}P,\operatorname{tr}Q)$ this gives
$$
        \alpha^4\le 20\eta(P,Q)+10k/n+10\sqrt{kq/n^3}.            \tag{2}
$$
Thus the nonzero term must pay for a fourth entry once the two stated errors are small. Both $q$ and the repeated-entry term in (2) refer to the original letters.

## 2. Two different kinds of paths

First, for integers $a,b\ge1$,
$$
                     \eta(P^a,Q^b)\le ab\,\eta(P,Q).              \tag{3}
$$
Run independent paths of lengths $a,b$ starting uniformly on the two parts with these transition weights. The outer sign product is the product over the $ab$ successive unit rectangles, since interior signs cancel. At each unit the incoming weights are bounded by uniform by column sums, and extensions have mass at most one by row sums. This proves (3). No matching has been imposed in (3).

Next run a path $i_0,\dots,i_4$ **inside a single actual matching** with weight $n^{-2}\prod_{j=0}^3 C_z(i_j,i_{j+1})$, summed also over $z$. Its total is at least $\alpha^4$. Pad the block diagonal matrix $C$ of all $C_z$ with zero rows and columns up to $n^2$. Apply Cauchy twice to the unit constant vector to get $\langle 1,C^4 1\rangle\ge\langle 1,C1\rangle^4$ in normalized measure.

For an interval $[a,b]$ of length $l\ge2$ in the second path, except on mass at most $(l-1)\eta(P,Q)$,
$$
             d_{i_a i_b}=d_{i_a i_{a+1}}d_{i_{a+1} i_b}.          \tag{4}
$$
Drop the other steps by the two sum bounds. For the first step dominate by $P$ on rows, for the remaining ones dominate by $Q^{l-1}$ on columns. The three surviving arms are indexed by the middle actual entry $(x,y,z)=i_{a+1}$, the first row $s=x_{i_a}$ and the final column $t=y_{i_b}$. Given $x,y$ there is at most one $z$, and at this $z$ each of $s,t$ specifies its own arm. The failure test is exactly the four-corner error of (3) since $f(x,y)=1$. This proves (4). The same bound holds for
$d_{i_b i_a}=d_{i_b i_{a+1}}d_{i_{a+1} i_a}$
using $P^{l-1},Q$ on the two sides. In particular the middle entry has not been sampled independently of its label.

Summing the errors in (4) and its reverse costs at most
$2\sum_{l=2}^4(5-l)(l-1)\eta(P,Q)=20\eta(P,Q)$. On the remaining paths assign to each step its two signs, one in each direction, in the group $\{\pm1\}^2$. Every interval has product exactly the two signs at its ends, by induction from (4). Among the **five** prefix products including the empty one, two coincide. The interval between them has both signs positive. For distance $l$ the weight at any specified interval of such hits costs at most $h_l$, including repeats. This gives (1).

## 3. Repeats and powers before restriction

All entries of $C_z^l$ are bounded by the corresponding entries of $P^l$ in row coordinates, by expanding the paths and forgetting the intermediate restrictions. Likewise for $Q^l$. Suppose $\operatorname{tr}P=k$ is smaller and $P$ is positive semidefinite. Since its spectrum is in $[0,1]$,
$$
         \sum_z\operatorname{tr}C_z^l\le n\operatorname{tr}P^l\le nk,
       \qquad
         \sum_{z,i,j} C_z^l(i,j)^2\le n\operatorname{tr}P^{2l}\le nk .
$$
The first bound uses pointwise domination on the diagonal, with no assertion of positive semidefiniteness for $C_z$. The second gives the off-diagonal contribution by Cauchy against the $q$ successes. Interchange parts if needed to prove (2).

In particular, for symmetric positive semidefinite substochastic $A,B$ one may take $P=A^a$, $Q=B^b$, with $a,b$ positive integers possibly depending on the table. The precise computable estimate is
$$
 \frac q{n^3}\ge
     \frac{(\alpha^4-20ab\,\eta(A,B)-10k/n)_+^2}{100 k}           \tag{5}
$$
for $k=\min(\operatorname{tr}A^a,\operatorname{tr}B^b)>0$. Here the powers allow excursions **outside** the matching, before comparing their two restrictions on its entries. There is no need to normalize the restricted matrices. One may also take convex combinations of positive powers, replacing $ab$ by the product of the two mean lengths by linearity in (3).

## 4. Consequence for page transitions

Use $A=J^X/n^4$, $B=J^Y/n^4$. Their row sums are at most one and their traces are $K$. Write $v,u$ as in [transported rank](transported-rank.md). Its proof of (4), or [transported overlap §2](transported-overlap.md), gives $\eta(A,B)\ll\sqrt v+u$. Thus under
$$
           K=o(n),\qquad \Delta=o(1),\qquad U_{15}=o(n^3/K),
$$
we have $\eta(A,B)=o(1)$ by the raw test bounds. At any fixed positive lengths, a positive lower bound for $\alpha$ forces $\Omega(n^3/K)$ actual witnesses. Equivalently, assuming just the first two conditions, if $\liminf\alpha>0$ then
$$
                       U_{15}+N=\Omega(n^3/K).
$$
The conclusion also holds on rotating the chosen orientation. A test just for $N$ uses the measured $\eta(A,B)$ in (5) without a hypothesis on short missing triples.

In the branch with both $U_{15},N=o(n^3/K)$, all such common masses tend to zero even with varying lengths satisfying $ab\,\eta(A,B)=o(1)$. This compares the two **one-axis** transition laws. [Short triangle reversal](short-triangle-reversal.md) instead compares the orders of a two-axis product inside the matching. Here there is no requirement that the two one-axis tests give double negatives on individual steps. The group of two signs handles this loss of information. Neither calculation supplies the common mass on a general table.

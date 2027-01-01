# Real matrix certificates for actual occupied crosses

[PROOF, provisional hand proof] We return to actual four-entry sets. Two elementary positive-index estimates strengthen [shadow rigidity §§2–4](shadow-rigidity.md) over the reals. The certificates can use different factorizations on different matchings. All ranks are ordinary matrix ranks over $\mathbb R$. In particular a sign board is the matrix of the actual $\pm1$ entries, with no minimization over their magnitudes. We make no priority claim for the matrix bounds.

**Update, 2027-01-01.** Under the simultaneous rank bounds see [quartet equality](quartet-equality.md) for the exact classification and [quartet transport](quartet-transport.md) for stability with subquadratic witness counts. For a single mark these results also require the stated density and triangle assumptions.

## 1. Two local inequalities

For a real matrix $V$ of rank at most $r$ form
$$
      S=(V+V^\top)/2,\qquad P_{ij}=V_{ij}V_{ji}.
$$
Then the numbers of strictly positive eigenvalues are at most $r$ for $S$ and $k=r(r+1)/2$ for $P$. Indeed a positive definite subspace for $S$ meets $\ker V$ only at zero. Writing $V_{ij}=u_i^\top v_j$, the matrix $P$ is the Gram matrix of $u_i v_i^\top$ for the form $(X,Y)\mapsto\operatorname{tr}(XY)$, positive on symmetric matrices and negative on skew matrices. For any real symmetric $G$ of positive index at most $l$ we have
$$
                      (\operatorname{tr}G)_+^2\le l\|G\|_F^2      \tag{1}
$$
by the positive eigenvalues alone. Also the positive index bounds the order of every strictly positive diagonal principal submatrix. Thus for arbitrary nonnegative weights $w_i$, whenever the diagonal of $G$ is positive,
$$
                  \sum_{G_{ij}\ne0} w_i w_j\ge (\sum_i w_i)^2/l   \tag{2}
$$
by [shadow rigidity (1)](shadow-rigidity.md), using the positive-index bound on the independence number in its proof. One may reverse the sign of $V$ before using $S$.

## 2. Arbitrary single mark

At a given pivot let $T$ be an arbitrary partial Latin mark, $F$ its opposite shadow and $Q_T$ the ordered count of matched pairs having both crosses present, including repetitions. For a rank-$r$ real matrix $U$ on that board, put $d=|\{F=1,U\ne0\}|$ and $e=|\{F=0,U\ne0\}|$. Then
$$
       Q_T+2ne\ \ge\ \frac{2d^2}{nr(r+1)} .                       \tag{3}
$$
In each pivot matching retain the $d_s$ certified entries and restrict $U$ to their crossed array $V_{ij}=U(x_i,y_j)$. Use (2) for $P$. A false positive costs at most two ordered pairs per pivot. Sum and apply Cauchy. One can use the stronger sum $\sum_s 2d_s^2/(r_s(r_s+1))$ with the respective local ranks, omitting empty lists. With no distinct hits and $e=0$ each $d_s\le r_s(r_s+1)/2$. For a single-set linear system the left count can be replaced by $6|T|+24N$ as in shadow rigidity §3. Here $N$ counts unordered four-sets meeting at most seven vertices. On a tripartite mark we can always use $Q_T\le |T|+4N$.

There is also a bounded soft certificate. If $|U|\le1$ entrywise, (3) holds with
$$
                  d=\sum_{F=1}U^2,\qquad e=\sum_{F=0}U^2 .
$$
Use (1) on the full matched $P$, whose trace is the sum of the diagonal squares of $V$. Both crossed entries determine the squared weight $V_{ij}^2V_{ji}^2$, bounded by one on a true pair and by each offending square otherwise. The real coefficient replaces the arbitrary-field $1/r^2$ in both the hard comparison and its error threshold.

## 3. One mark with a signed board

Put $D=\sum_s |T_s|^2$ for the total ordered matched mass. Let $L$ be the number of all shadow triangles including actual entries, equivalently the count with just the first cross present. Each such pair gives the queried two letters and pivot and is recovered by the two actual matched entries. If the opposite board sign $2F-1$ has real rank at most $r$, then
$$
                  Q_T\ge L-D/2+D/(2r).                            \tag{4}
$$
Indeed on every matching the sign matrix has positive diagonal and $S_{ij}^2$ indicates agreement of the two cross signs. The total agreements are $D-2L+2Q_T$. Apply (1). When $U$ is a real rank-$r$ predictor which differs from this sign board in $e$ positions, let $d_s$ count correctly predicted entries in matching $s$. Retain them and use (2) to get
$$
                  D-2L+2Q_T+2ne\ge\sum_s d_s^2/r_s
$$
using their local ranks. In particular with $L\ge D/2$ and an exact sign board, $D/(2r)>|T|$ suffices for an actual four-entry set. The condition on $L$ matters here.

## 4. Two colours on a full or almost full Latin square

Use an order-$n$ table with $h$ holes, coloured by signs, and a real rank-$r$ predictor differing from those signs at $e$ occupied positions. Let $Q$ count monochromatic ordered squares at a prescribed pivot, including repetitions. Then
$$
                Q+2nh+ne\ge\frac{(n^2-h-e)^2}{4nr}.              \tag{5}
$$
Indeed restrict to correct matched entries of a common colour, negate the predicted matrix on the negative lists, and use (2) for $S$. The lower bound on total equal-cross tests is $(n^2-h-e)^2/(2nr)$. They cost at most $Q+B+2n(h+e)$, with $B$ counting complete alternating squares. The identity [shadow rigidity (4)](shadow-rigidity.md) gives $B\le Q+2nh$. On a full table $B\le Q$ also follows by summing $(a+b)(c+d)$ over matched signs $a,b$ and crossed signs $c,d$, obtaining twice the sum of all row and column squared sums. Thus an exact rank-$r$ sign matrix on a full table gives $Q\ge n^3/(4r)$ at this pivot. If there are no distinct monochromatic hits here, $n\le4r$.

A squared-error form on a full table follows for any real matrix $U$ of rank $r\ge1$ approximating the sign matrix $f$. Write $E=\|U-f\|_F^2$. Then
$$
     \sqrt{2Q}+\sqrt{nE}\ \ge\
           \frac{\langle U,f\rangle_+}{\sqrt{2nr}}.               \tag{6}
$$
On both sign lists in each matching use (1) for the symmetrized signed restriction of $U$. The summed traces equal $\langle U,f\rangle$. Cauchy over the $2n$ restrictions gives the right-hand side as a lower bound for their concatenated Frobenius norm. Symmetrization is contractive, and every position is read at most once per pivot in these restricted arrays. The norm for $f$ is $\sqrt{Q+B}$. This proves (6).

## 5. Equality at the no-hit endpoint

Suppose $h=e=0$, $n=4r$ and the only monochromatic hits at this pivot are repetitions. Necessarily all row, column and pivot sign sums vanish. For the first two use $Q=B$ and the squared-sums identity. For the pivot use equality in Cauchy across the $2n$ lists. In every colour list the correctly signed restriction $V$ has diagonal one, and $S$ has $r$ positive eigenvalues all equal to two, with no other nonzero eigenvalues by (1). Thus $S^2=2S$. Its entries belong to $\{0,1,-1\}$, so each row has just one nonzero off-diagonal entry. This must be $-1$ by the no-hit assumption. It gives a pairing on the list.

In fact the two rows in each such pair are opposite on the **whole board**, as are their columns. Since $S$ is positive semidefinite, $\ker V\subseteq\ker S$ by the quadratic form, and equality holds by the ranks. The same holds for $V^\top$. Each paired coordinate sum is in $\ker S$, proving the two opposite relations on the list. Its submatrix has rank $r$, already the full rank. The selected columns therefore span all columns and the selected rows span all rows, extending the relations. This does not classify the possible host tables.

## 6. Simultaneous sharp examples

For $r=1,2,4,8$ take the addition table on the binary space of order $r$. Use sign matrices $H$ encoded by these row integers in increasing index order, with bit $j$ the exponent of $-1$ at column $j$:
$$
           (0),\quad (1,0),\quad (3,6,5,0),\quad
                    (51,90,15,105,60,102,85,0).
$$
For each, $HH^\top=rI$. For every $i,j$ and nonzero $d$ the four signs on $(i,j),(i+d,j),(i,j+d),(i+d,j+d)$ multiply to $-1$ by direct evaluation.

Take the full order-$4r$ table
$$
             (i,t,u),\ (j,s,v)\ \longmapsto\
                        (i+j,t+v,u+s)
$$
with binary bits. Give the entry sign $(-1)^{t+s}H(i,j)$. At every pivot, different underlying matched entries in the order-$r$ base force negative sign product on the four slots. For a common base cell at the output pivot equal signs on all four positions require $t=t'$ and $s=s'$, hence the same two lifted entries by the output equation. At the row pivot they require $s=s'$ and then $v=v'$ by the crossed row bit, and at the column pivot similarly $t=t',u=u'$. Thus no distinct monochromatic hit exists in **any** orientation. Each shadow sign matrix has rank $r$. For example at $XZ$ its entries are $(-1)^{t+u+z_2}H(i,i+k)$ for $z=(k,z_1,z_2)$, and the base rows are orthogonal by pairing $k$ with $k+i+i'$ in their inner product. The column version follows identically.

One sign class is regular with $D=n^3/4$, $L=n^3/8$. Indeed at fixed independent base indices the three shadow signs are independent fair signs by the tag equations (the two output tags each affect just one of the last two signs). This gives equality in (4), and both classes together give equality in (5). Taking a product with any full Latin square, keeping only the first-coordinate colours, preserves equality of the normalized bounds. Larger products have nontrivial monochromatic hits. These examples assert no optimality beyond the stated ranks and no general BES conclusion.

## 7. A binary power consequence

The order-32 example is an isotope of addition in $\mathbb F_2^5$ by swapping the two column bits. Taking its $k$-fold product with the **vector** of the $k$ signs as colour gives a partition of the order-$m=32^k$ binary addition table into $2^k$ equal marks. Each mark has
$$
                     m^{9/5}\ \text{entries},\qquad
                  m^{4/5}\ \text{entries at every vertex}
$$
and no four distinct entries spanning at most seven letters. Indeed at every pivot the ordered reciprocal count in that mark is multiplicative and equals $(32^2/2)^k=m^{9/5}$, entirely repetitions. Conversely any four-entry set on at most seven letters in a tripartite linear system supplies such a nonrepeated hit. A letter of degree at least three would already use seven letters in three entries, and a fourth entry on those letters would have to repeat a pair involving that common letter. With degrees at most two, at least five of the six pairs of entries intersect. Take the two entries meeting all others. They share a pivot, and each other entry has to use a different crossing of their outside letters by tripartiteness and linearity.

For a fixed $k$, pulling a mark of density $\alpha=2^{-k}$ back through a further product with any full table gives ordered count exactly $\alpha^6 n^3$ including repetitions at all three pivots. Indeed $m=\alpha^{-5}$ and the new factor contributes the cube of its order. By contrast, the first construction keeps *all* coordinate colours, so the density decreases as the order grows. Neither assertion supplies a fixed-density example avoiding four entries in unbounded order.

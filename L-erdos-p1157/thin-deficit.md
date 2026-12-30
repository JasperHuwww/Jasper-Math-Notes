# A cubic side-length obstruction at the thin threshold

[PROOF, provisional hand proof] We use only the two large-part orientations of [thin tables](thin-tables.md). Write $a\le n$, $d=|E|/(an)$ and
$$
 \xi=\frac1a+(2/3-d)_+
       +\frac{Q_Y^\circ+Q_Z^\circ}{a^2 n}.
$$
Both counts exclude repetitions. We have
$$
 \boxed{\qquad \frac1{81}\le 2\xi+\sqrt{30}\,\xi\sqrt{n/a},
          \qquad \xi\ge\frac1{648}\sqrt{a/n}.\qquad}             \tag{1}
$$
In particular for $a^3/n\to\infty$ the zero-count density is at most $2/3-\Omega(\sqrt{a/n})$. The same holds for $N=o(a^{5/2}\sqrt n)$ since each ordered pair counted has a witness with bounded multiplicity. For $a=3h+1$ at the exact zero-count optimum $w=2h+1$ we give the more precise estimate
$$
             n\ \ge\ \frac{(3h+1)(2h+1)(h-3)_+^2}{4(4h+3)}.      \tag{2}
$$
The right side is $(3/8)h^3+O(h^2)=a^3/72+O(a^2)$. The extremal construction of thin tables is generally much larger. These estimates give no upper bound below $1/2$ on the balanced problem.

## 1. Pair equations on the rows

Retain the sets $C_y,S_z$ of row labels incident at the two ends of the bipartite graph. Use $d_v$ for degree in any part. Let $U$ be the sum of the numbers of labels missing at both ends of each edge, and use $B_Y,B_Z$ for the ordered both-absent counts on distinct pairs. For brevity in this note write $Q=Q_Y^\circ+Q_Z^\circ$,
$$
      D=\sum_{v\in Y\cup Z}(d_v-2a/3)^2 .
$$
Summing the two identities of [thin tables (3)](thin-tables.md) gives
$$
 3D+4U+B_Y+B_Z
       =Q+2|E|-4a^2n(d-2/3)\le4\xi a^2n,\qquad
                   d-2/3\le\xi/2 .                              \tag{3}
$$

For two distinct rows $i,j$ put $C_{ij}=\#\{y:i,j\in C_y\}$ and $S_{ij}=\#\{z:i,j\in S_z\}$. Write $L_{ij}$ for the number of edges of label $i$ missing $j$ at both ends, so $\sum_{i\ne j}L_{ij}=U$. For an unordered row pair let $b_Y(i,j),q_Y(i,j)$ count pivots $y$ with both labels active and respectively neither or both crosses occupied. Thus their sums over ordered $i\ne j$ are $B_Y,Q_Y^\circ$. Then
$$
  C_{ij}+2S_{ij}=d_i+d_j-L_{ij}-L_{ji}-b_Y(i,j)+q_Y(i,j) .       \tag{4}
$$
In fact the total number of occupied crosses at such $y$ is $C_{ij}-b_Y(i,j)+q_Y(i,j)$. On the edges of label $i$ the number with $j$ active at both ends is $C_{ij}+S_{ij}-d_i+L_{ij}$ by inclusion-exclusion. Add the corresponding number for $j$ and rearrange. Use the other equation with $C,S$ exchanged and $Z$ as pivot. Subtracting the second from twice the first gives
$$
 \sum_{i\ne j}\left|S_{ij}-\frac{d_i+d_j}{3}\right|
 \le\frac{2U+2(B_Y+B_Z+Q)}3\le \frac{10}3\xi a^2n.              \tag{5}
$$
Here the two $L$ terms have net coefficient minus one in $3S_{ij}$.

For any $I\subset X$, $h=|I|$, put
$$
 V(I)=\sum_{w\in Z}\big(|I\setminus S_w|-h/3\big)^2.
$$
We claim $V(I)\le10\xi a^2n$ uniformly. For $b_i=1_I(i)-h/a$ put $S_{ii}=d_i$. As $\sum b_i=0$, the quadratic form of $(d_i+d_j)/3$ vanishes. The remaining diagonal contributes at most $n\sum b_i^2/3\le an/12$, so
$$
 \sum_w\big(\sum_{i\in S_w}b_i\big)^2
 \le an/12+(10/3)\xi a^2n .
$$
The summand before squaring for $V$ is $-\sum_{i\in S_w} b_i+(h/a)(2a/3-d_w)$. Twice the last bound plus $2D$ proves the claim. Centering $1_I$ first avoids taking a square-root loss on individual row degrees.

## 2. A rectangle with biased outputs

Fix $z\in Z$, put $I=X\setminus S_z$, $h=|I|$ and let $Y_z$ be the $d_z$ columns meeting $z$. In the rectangle $I\times Y_z$ write $b_y=|I\cap C_y|$, $T_z=\sum_{y\in Y_z} b_y$ and $U_z=\sum_{y\in Y_z}(h-b_y)$, so $\sum_z U_z=U$. Let $\ell_{zw}$ be the number of cells in this rectangle with symbol $w$. Put $t_w=|I\setminus S_w|$ and consider
$$
           R_z=\sum_w\ell_{zw}(t_w-h/3).
$$

First, at a column $y\in Y_z$ an unordered pair of rows in $I\cap C_y$ gives at least one missing cross unless both crosses occur. Each missing cross is counted by $t_w$ on the corresponding edge of that column. Hence
$$
 \begin{split}
 R_z &\ge\sum_{y\in Y_z} b_y\left((b_y-1)/2-h/3\right)
                    -\frac12\sum_{y\in Y_z}Q_Y^\circ(y)\\
     &\ge d_z(h^2/6-h/2)-(2h/3)U_z
                    -\frac12\sum_{y\in Y_z}Q_Y^\circ(y).          \tag{6}
 \end{split}
$$
The second step expands at $b_y=h$. Each $y$ is in at most $a$ of these sets. For $x=d_z/a$ use
$$
 x(1-x)^2=2/27-(x-2/3)/3+(x-2/3)^3
         \ge 2/27-(x-2/3)/3-(2/3)(x-2/3)^2 .
$$
By (3), averaging (6) on $z$ yields
$$
             \mathbb E_z R_z \ge a^3(1/81-2\xi).                 \tag{7}
$$
Indeed the losses in units of $\xi a^3$ are at most $1/36+4/27$ in the cubic, $1/8$ from $d_z h/2$, $2/3$ from $U$ and $1/2$ from the positive pairs.

Second, an ordered pair contributing to $\ell_{zw}(\ell_{zw}-1)$ either has two occupied crosses, or charges a hole of this rectangle. At a given hole, specifying $w$ determines the two cells in one order by the matching property. There are at most $h$ possible $w$, using the occupied cells at the column of the hole. Allow both orders. Thus
$$
       \sum_w \ell_{zw}^2\le T_z+2hU_z+Q_Z^\circ[Y_z],
$$
where the last count restricts both columns to $Y_z$, without restricting the pivot $w$. Each pair of columns occurs for at most $a$ choices of $z$. Consequently
$$
             \mathbb E_z\sum_w\ell_{zw}^2
             \le a^2/4+2aU/n+aQ_Z^\circ/n\le3\xi a^3,            \tag{8}
$$
using $1/(4a)+Q_Z^\circ/(a^2n)\le\xi$. Cauchy with $V(I)$ on the very set $I=X\setminus S_z$ now gives
$$
       \mathbb E_z R_z\le\sqrt{30}\,\xi a^{5/2}\sqrt n .
$$
This proves (1).

## 3. Exact equality in the first residue

Let $a=3h+1$, $k=2h+1$, $d=k/a$ and $Q=0$. All large-part degrees are $k$, and $U=B_Y=B_Z=0$ by thin tables (3). Thus $S_{ij}=C_{ij}=(d_i+d_j)/3$ for distinct rows. Summing over $j\ne i$ gives
$$
                  3(k-1)d_i=(a-2)d_i+kn ,
$$
so all $d_i=kn/a$. These assertions for a single row are immediate. For $|I|=h$ the diagonal of the Gram matrix of $2/3-1_{i\in S_w}$ has entries $4n/9-d_i/3$ and the off-diagonal entries are $-2n/(9a)$. Hence
$$
                         V(I)=nh(4h+3)/(9a).
$$
The rectangle in §2 is completely occupied. Every symbol there occurs at most once in the entire rectangle since two would give both crosses. Therefore $\sum_w\ell_{zw}^2=kh$, whereas (6) gives $R_z\ge kh(h-3)/6$. Cauchy proves (2) for $h>3$ and the remaining cases are trivial.

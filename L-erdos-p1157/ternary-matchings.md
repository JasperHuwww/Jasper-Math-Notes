# Ternary transvections for the thin-table threshold

[PROOF, provisional hand proof] The exact finite values for large enough sides in [thin tables](thin-tables.md) required side length at most exponential in the row count. Here is a different construction with the same limiting density at substantially smaller lengths. It uses no completed Latin square or random design theorem.

## 1. The construction

Let $A$ be any $a\times a$ skew-symmetric matrix over $\mathbb F_3$ with all entries off the diagonal nonzero, $a\ge2$. Write $A_i$ for column $i$, and $r$ for the rank. Take $X=[a]$ and two separate copies $Y,Z$ of $V\setminus\{0\}$, where $V$ is the column space. Include
$$
                   (i,y,T_i y),\qquad
            T_i y=y+y_i A_i,\qquad y_i\ne0 .                      \tag{1}
$$
This has
$$
          |Y|=|Z|=3^r-1,\qquad |E|=2a\,3^{r-1},\qquad N=0.       \tag{2}
$$
Indeed $T_i^{-1}z=z-z_i A_i$, and the $i$-th coordinate does not change. The coordinate functional on $V$ is nonzero, giving the count. Two distinct columns $A_i,A_j$ are linearly independent by their entries at $i,j$, so the active images of a given $y$ are distinct. This proves linearity.

For distinct $i,j$ active at $y$, precisely one of $(T_i y)_j$ and $(T_j y)_i$ vanishes. Divide by $y_j$ and $y_i$, respectively. The corrections to one are opposite nonzero elements, since $(y_i/y_j)^{-1}=y_i/y_j$ in this field. This rules out a reciprocal crossing at $y$, with the same proof at $z$ using $-A$.

Suppose two cells of row $i$, on columns $y,u$, have entries $z,t$ and both $yt,uz$ are occupied. Write $t=T_j y$ and $z=T_l u$, so $j,l\ne i$. Since $t_i\ne0$ and $t_i=y_i+y_j A_{ij}$, it equals $-y_i$. Hence
$$
             u=t-t_i A_i=z+y_j A_j .
$$
But $z-u=u_l A_l$, forcing $l=j$ by column independence. This requires $z_j\ne0$, contrary to the preceding comparison at $y$ since $t_i\ne0$. All three box counts vanish. This proof excludes four cells on at most seven vertices. A general rectangle with four different row labels in the $YZ$ projection is not needed for this implication.

In fact the $YZ$ graph has no four-cycle. Otherwise, in the remaining case of four different labels, going around it yields a relation of their four columns with coefficients in $\{1,-1\}$. Restrict to those indices and multiply rows and columns by the respective coefficients. The resulting skew matrix has zero row sums over $\mathbb F_3$, so in each row all three nonzero entries must agree. On any three indices this is impossible by skew symmetry. Thus no extra lift is needed in (1).

## 2. A subexponential side length

Choose an odd $d\ge1$ and index rows and columns by the field of order $b=3^d$. Take
$$
               A_{ij}=(i-j)^{(b-1)/2}.
$$
The values are $0,\pm1$ by the multiplicative group order. Skew holds since $(b-1)/2$ is odd. Over the extension field
$$
 (i-j)^{(b-1)/2}=\prod_{l=0}^{d-1}(i^{3^l}-j^{3^l}).
$$
The expansion has $2^d$ separated terms. In fact the rank is $2^d$ since both monomial lists have distinct exponents below $b$, and each list is independent by the polynomial root bound. Rank is unchanged on extending the scalars, by minors. For any requested $a\ge2$ choose the smallest such $d$ with $b\ge a$ and restrict to a principal $a$-set. Then
$$
          r\le 2^d\le 4a^{\log_3 2}.
$$
Conversely $A\circ A=\mathbf 1\mathbf 1^\top-I$ (entrywise square) has rank at least $a-1$, so $r(r+1)/2\ge a-1$ by expanding a rank factorization and grouping unordered pairs. This obstruction is for this matrix ansatz.

Use disjoint copies on the two large parts and pad with isolated vertices to reach size $n$. As soon as $a\to\infty$ and
$$
                         a\le(\log_3 n/8)^{\log_2 3},              \tag{3}
$$
at most $\sqrt n$ columns are lost. By (1) of thin tables the maximum size of a configuration-free table is therefore
$$
               (2/3+o(1))an
$$
throughout (3), and the same asymptotic upper bound holds with $o(a^2 n)$ reciprocal crossings on just one large part. For arbitrary $n$ in this range the construction gives at least $2a(n-\sqrt n)/3$ cells and the upper bound is at most $(2a+1)n/3$. It does not generally attain the exact interpolated bound in small order.

## 3. What the example tests

The degree of a state is its number of nonzero coordinates. On including zero temporarily, any two coordinates are independent uniform ternary variables by skew symmetry and the off-diagonal condition, now applied to the two **rows** of $A$. The degree has mean $2a/3$ and variance $2a/9$. No edges are added by including zero. The two large-part counts have no losses to ordered both-absent pairs. Also $C_y\cup S_z=X$ at every edge of label $i$, since if $y_j=0$ for $j\ne i$ then $z_j=y_i A_{ji}\ne0$. Thus the remaining loss in [thin tables (3)](thin-tables.md) comes from the two degree variances. It is not a failure of cross complementarity.

The two incident shadows on the $a$ rows even approach $2/3$ in normalized cut distance. For a test with $|t_i|\le1$, the normalized mean square of $a^{-1}\sum_i t_i(1_{y_i\ne0}-2/3)$ including zero is at most $2/(9a)$, by the pair law. Deleting zero inflates this upper bound by at most $3^r/(3^r-1)$. Cauchy and padding give the assertion. This illustrates why small cut error on both incident shadows alone does not let the half cap work on arbitrary shrinking row sets. The density relative to the square of the largest part tends to zero.

# Two physical outputs exclude a shared pairing

[PROOF, provisional hand proof] This is the short argument for vanishing overlap in [quartet transport §2](quartet-transport.md). It uses the actual row-sum span from [matching quartets §3](matching-quartets.md), with no separate singular value or cycle hypothesis.

## 1. A finite list bound

Fix the original sign board $f=2F-1$ on $XY$ of a partial Latin table $T$. Take a partial Latin table of blocks, each block using a fixed set of $b$ physical letters on each part. Assume each occupied block has exactly two entries at every one of its columns, and **both entries are in $T$**. Assume distinct blocks use the respective specified classes of disjoint letters. A column in an occupied block gives a row sum $f_a+f_{a'}$ from these two entries, with $a\ne a'$.

Let $E$ count unordered pairs of distinct entries in different occupied blocks sharing a physical $Z$ letter for which the opposite cross signs in $f$ agree. Let $s$ be the number of $Z$ blocks of letters. For any subspace $W\subseteq\mathbb R^Y$,
$$
  \#\{\text{block columns with }f_a+f_{a'}\in W\}
       \le b\left(\binom b2\,s\dim W+ E\right).                   \tag{1}
$$
This bound counts a physical column again when it occurs in a different block.

In each occupied block witnessing membership choose one witnessing column. Group choices by the class $k$ of their two outputs and by the unordered pair of actual outputs $z_1,z_2$ in $k$. Within one such list any two different blocks have different row classes and different column classes by Latin uniqueness. For each block $i$ write the chosen entries as $(a_{i1},y_i,z_1),(a_{i2},y_i,z_2)$. Form the matrix
$$
                 C_{ij}= f(a_{i1},y_j)+f(a_{i2},y_j).
$$
It has rank at most $\dim W$ and diagonal two. For $i\ne j$, at each of the two outputs the cross signs are opposite unless an exception counted in $E$ occurs. Thus by deleting an endpoint of each exceptional comparison we get a principal matrix with symmetric part $2I$. This has full rank by the quadratic form. Over all the lists we charge any one physical comparison at most once, since we chose only one column per block. Summing and paying at most $b$ witnesses per chosen block proves (1).

The use of the **same pair** of physical outputs on two different block columns is essential here. This obtains a full-rank matrix even if the remaining, unqueried signs on the board are arbitrary.

## 2. Application at the rank threshold

Use [matching quartets (1)](matching-quartets.md) and its retained cells, so $b=4$, $s\le n/4$ and $E=o(n^2)$. The last bound has **quadratic** precision. True double hits cost $O(N)$. All but $o(n^2)$ of the two-hole comparisons are the selected partners of matching quartets (3), which on retained cells stay inside the same cell. Here every crossing is read **before** any deletions.

For a quartet $i$ in $X$ and any one row pair $D\subset i$, let $P_i(D)$ be the fraction of all physical columns $y$ with this active pair, and $Q_i(D)$ the corresponding fraction of outputs $z$. In these definitions count only retained cells above the respective pair of classes. All omitted incidences cost $o(n^2)$ when summed over $i$. Use a uniform random physical output $z_0$. Let $W$ be the span of sums of paired rows in its matching $P_{z_0}$ from matching quartets §3. Then $\mathbb E\dim W=o(n)$ by (3) there. For each active output pair of rows in a retained cell the two corresponding entries are selected partners, so
$$
 \Pr[f_a+f_{a'}\in W]\ \ge\ Q_i(D),\qquad D=\{a,a'\}.
$$
If the selected pairing was imposed only up to an exceptional set, remove the cells of all unselected comparisons first. This costs $o(n^2)$ by the same estimate, since each cell has eight entries. Taking expectations in (1) gives
$$
                    \sum_{i,D} P_i(D)Q_i(D)=o(n).                 \tag{2}
$$

For each partition $D,i\setminus D$ the two sides occur with asymptotically equal frequencies, in mean over the quartets, on either board. Indeed sum the sign columns on $i$ and take scalar product with the sign which is positive just on $D$. Every other balanced pattern is perpendicular to it, and every row has sign sum $o(n)$ in mean absolute value. The removed or unbalanced columns together have negligible incidence mass. This proves that (2) also holds when one of the pairs is replaced by its complement. Hence the mean overlap on unoriented partitions tends to zero. Rotate to the other two parts.

## 3. Dimension form without the global rank threshold

More generally write $W_z$ for the span of all row sums at the two-entry outputs of the selected cells through $z$, with the same two-entry condition for their columns. For the analogous frequencies, without assuming any degree balance, (1) gives
$$
     n\sum_{i,D}P_i(D)Q_i(D)
       \le b\left(\binom b2\,s\,\frac1n\sum_z\dim W_z+E\right).
$$
This version only uses the listed block properties. Actual agreement of the two signs is charged on the original board. For a conclusion about occupied crosses alone one still needs to control agreements at two holes.

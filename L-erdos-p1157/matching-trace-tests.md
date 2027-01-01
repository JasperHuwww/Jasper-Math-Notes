# Trace tests on the actual pivot lists

[PROOF, provisional hand proof] This uses only the crossing count on
one specified axis. There are two separate requirements on the test.
They concern its trace norm **on the matching** and the total load
**at the tested cross**. The second can be automatic in one direction
and fail in the other. We first prove the estimate for general tests,
then apply it to whole systems of lists.

## 1. The test

Use an order-$n$ partial Latin table $T$ of density $d>0$. Use $F$
on $XY$, $G$ on $XZ$, $f=2F-1$. At $z$ let $i=(x_i,y_i,z)$ range
over the actual arms. Set
$$
 D_z(i,j)=f(x_i,y_j),\qquad Q=\#\{(z,i,j):D_z(i,j)=D_z(j,i)=1\},
 \quad v=n^3/Q,\quad \delta=(1/2-d)_+ .
$$
Here $Q$ includes repeats. Given real test matrices $C_z$, suppose
$$
 \mathbb E_z\|C_z\|_*\le R,\qquad
 \max_{x,y}\sum_{z,i,j:x_i=x,\ y_j=y}|C_z(i,j)|\le 1,               \tag{1}
$$
where $R\ge1$ and the star is the sum of singular values in ordinary
counting measure. Put $h=(\log^*v-\log^*R)_+$ and
$\epsilon_h=C\exp(-c\sqrt h)$ for suitable absolute positive constants.
Then
$$
 \boxed{\quad\left|\frac1{n^2}\sum_{z,i,j} C_z(i,j)D_z(i,j)\right|
                           \le 2\delta+\epsilon_h.\quad}             \tag{2}
$$
For $C_z\ge0$ the **upper** bound is just $\epsilon_h$.
No complexity restriction on how the matrices are chosen is needed.
In particular one can take absolute values separately at each
pivot by changing the sign of the whole matrix for that pivot in (2).

To prove the assertion, the range of bounded $h$ being trivial, put
$u=\exp(-\sqrt h)$ and take a one-sided row refinement of $f$ with
cut residual $g=f-f_0$ of normalized rectangle norm at most
$\xi=(u/R)^4$. As in [pivot loads (5)](pivot-loads.md) this takes
at most $m=2^{1+1/\xi^2}$ classes, rounded up. Its iterated logarithm
is at most $\log^* R+O(1+\log^*(2+h))$, using that fixed powers cost
bounded height. Thus by (1) of that note
$$
             \mathbb E(f_0)_+\le C' e^{-c'\sqrt h},\qquad
             \mathbb E|f_0|\le 2\delta+2C' e^{-c'\sqrt h}.
$$
The second bound of (1) now pays for the whole model. For the residual,
$\|g/n\|_{\rm op}^4$ is at most the normalized four-cycle count of $g$,
which is at most $32\xi$. Freeze a row and a column at the opposite
corner, apply the cut bound with signed factors of size at most two,
then multiply by the remaining corner. Each matching submatrix uses
distinct rows and distinct columns, so its operator norm after
division by $n$ obeys the same bound. The trace pairing costs at
most $32^{1/4}R\xi^{1/4}$ after averaging. This proves (2).
Using two pivot counts instead, [dyadic angles (11)](dyadic-angles.md)
gives the alternative bound $O(\delta+e^{-c h})$ with $v$ computed
from the sum of the two incident counts.

## 2. A signed and an unsigned conclusion

Let $C_z\ge0$ satisfy (1) also with its transpose and have both sums
at most one. A matrix with these sum bounds has operator norm at most
one, by Cauchy. Thus $\sum_z\|C_z\|_F^2\le nR$ and the weight of the
$Q$ plus records in units $n^2$ is at most $\sqrt{R/v}$. The sign
half-sum of the two crosses is the plus indicator minus the minus
indicator. Consequently
$$
 \frac1{n^2}\sum_{z,i,j}C_z(i,j)1_{D_z(i,j)=D_z(j,i)}
        \le 2\delta+\epsilon_h+2\sqrt{R/v}.                          \tag{3}
$$
This bounds both the same-sign exceptions and repeats. For growing
$h$, $\sqrt{R/v}$ can be absorbed in $\epsilon_h$ by adjusting constants.
Indeed $v\ge R^2$ when the gap exceeds a fixed constant and
$\log^*v\ge h$.

In particular let $C_z(i,j)=P(x_i,x_j)$ where $P$ is nonnegative
substochastic in both directions. Use $R=\max(1,\|P\|_*)$ since
restriction to a submatrix does not increase trace norm. At fixed
$x,y$, the second row determines $z$ from $y$, and then $x,z$
determine the first arm. The second bound of (1) follows from the
row sum. Transposition is allowed as well. This works even for
nonsymmetric $P$. It also works for $P$ read on the two columns.

For $\operatorname{tr}P^2$ in place of $\operatorname{tr}P$ one must
specify which transition is being used. For symmetric positive
semidefinite $P$, the comparison at one step has trace cost
$\operatorname{tr}P$. At two steps taken **before** restriction the
cost is $\operatorname{tr}P^2$. For the product of two restricted
steps it is at most that number by the Frobenius inequality.

## 3. Lists seen from one side

The following local version has a bound on the average of the
**suprema**. For a finite family of nonnegative vectors $\lambda_a$
on $X$ and weights $w_a\ge0$ assume
$$
 \|\lambda_a\|_1\le1,\qquad
 \sum_a w_a\lambda_a(x)\le 1,\qquad
                   \sum_a w_a\|\lambda_a\|_2^2\le R .                \tag{4}
$$
On the actual matching at $z$ put $p_{az}(i)=\lambda_a(x_i)$.
Measure each list with $w_a/n^2$ for each $z$. Then
$$
 \begin{split}
 \frac1{n^2}\sum_{a,z}w_a
       \sup_{|b_i|,|c_j|\le1}
       \left|\sum_{i,j}p_{az}(i)p_{az}(j)b_i c_j D_z(i,j)\right|
     &\le 2\delta+\epsilon_h,\\
 \frac1{n^2}\sum_{a,z}w_a\sum_{i,j}
      p_{az}(i)p_{az}(j)1_{D_z(i,j)=D_z(j,i)}
     &\le 2\delta+\epsilon_h+2\sqrt{R/v}.                            \tag{5}
 \end{split}
$$
In the first line take the optimizing signs separately, absorbing
the global sign in one factor. The resulting sum of weighted outer
products has trace norm at most $\sum w_a\|p_{az}\|_2^2\le R$.
Its absolute values are bounded entrywise by the restriction of
$P=\sum_a w_a\lambda_a\lambda_a^\top$, which is substochastic.
The second line is (3) for that $P$. Both tests allow arbitrary
further deletions from each list, including tests against the anchor.

For example take $w_a=1$ for each row and $\lambda_a=P_0(a,\cdot)$
for any nonnegative doubly substochastic $P_0$. Here the required
$R$ is only $\max(1,\|P_0\|_F^2)$. One can demand that the anchor row
$a$ itself occurs on the matching and that all retained arms make
minus records with that particular anchor, by using individual
masks. No bound on the minus weight of the one-step $P_0$ is needed.

For $k\ge2$ prescribe one direction on each pair of $k$ labelled
positions. On a retained list of mass $t_{az}$ measure ordered
$k$-tuples by product of their retained weights. The mass of
injective tuples realizing exactly the indicated tournament differs
from $2^{-\binom{k}{2}}t_{az}^k$ by an error of mean absolute value
at most
$$
          \binom{k}{2}(3\delta+2\epsilon_h+2\sqrt{R/v}).              \tag{6}
$$
First discard same-sign pairs at cost the second test, including
coincidences. Then telescope the single prescribed occupied cross
on each pair against $1/2$. Fixing the other positions leaves
bounded single-arm factors and costs half the first test. Other
masses are at most one before summation. This proves (6) even when
the masks and the tournament are chosen separately on each list.
It gives no disjointness of the completing symbols of different
arrows.

## 4. Two different sides

With $P$ on rows and $B$ on columns, both nonnegative with both
sums at most one, take
$$
 C_z(i,j)=\sum_k P(x_i,x_k) B(y_k,y_j) b_{zki}c_{zkj},
 \qquad |b_{zki}|,|c_{zkj}|\le1.
$$
Now $R=\max(1,\|P\|_F\|B\|_F)$ suffices for (2).
Indeed sum the trace costs of the outer products over $k$ and use
Cauchy. For fixed $x_i,y_j$ the middle pair $x_k,y_k$ determines $z$
and all three arms, so the load is bounded by the product of the
appropriate sums. This gives the forward sign estimate with arbitrary
separate masks on the two ends given the actual middle arm.
The **reverse** projection does not have this proof. In particular
one cannot deduce (3) in this application from the two sums alone.
The next note treats a consequence and this distinction.

Here is a finite warning about the reverse. Use the full table
$x+y=z$ in $\mathbb Z/m$ with $m$ odd. In both tests take the
permutation $a\mapsto2a$ with source the middle arm, using the
transpose for $P$ in the displayed convention. At $z$ take middle
arm $(a,a,2a)$ with $a=z/2$. The first arm has row $2a$ and column
zero, the last has column $2a$ and row zero. Thus every $z$ charges
the reverse cross $(0,0)$ and the reverse load is $m$. Even requiring
symmetric positive semidefinite tests permits load at least $m/16$,
by replacing both permutations by $(2I+U+U^\top)/4$, $U$ doubling.
This example only concerns the load implication. It has many hits.

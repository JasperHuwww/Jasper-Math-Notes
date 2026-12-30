# Two-colour predictions and the distribution of near-extreme scores

[PROOF, provisional hand proof] This note concerns a full Latin table with a colouring of **all** its entries in two colours. Only two pivots are tested. The column predictions can be arbitrary, with errors measured on the entire row set. See [diffuse columns](diffuse-columns.md) for a single mark in a partial table.

## 1. Statement

Write $z=L(x,i)$ for the entry at row $x$ and column $i$, and $f_i(x)=h_i(z)\in\{-1,1\}$ for its colour in the two readings. For pivots $Z$ and $X$ let $Q_Z,Q_X$ be the numbers of ordered monochromatic matched squares including repetitions. The first uses common $z$ with row-column crosses and the second uses common $x$ with symbol-column crosses. Put
$$
          R=(Q_Z+Q_X)/n^2,\qquad v=n/R.
$$
Assume $v\to\infty$. Neither a separate balance assumption nor a test with column pivot is required.

Use column lists with laws $\pi_\omega$ satisfying [diffuse columns (2)](diffuse-columns.md) with this $R$. At each list put
$$
     p(x)=\sum_i\pi_i f_i(x),\qquad q(z)=\sum_i\pi_i h_i(z),
      \qquad C=\int p^2,\qquad D=\int q^2 .
$$
We prove, with mean positive errors tending to zero over the lists,
$$
  |C-D|=o(1),\qquad C\le1/3+o(1),\qquad
  \max\{\int |p|,\int |q|\}\le (\sqrt7-1)/3+o(1).                \tag{1}
$$
In particular predicting the signs in either reading incurs mean Hamming error at least $(4-\sqrt7)/6-o(1)>0.2257-o(1)$ and squared error at least $2/3-o(1)$. The list and information bounds of [diffuse columns §5](diffuse-columns.md) apply with these new constants and $v$. The single-mark bound there for squared loss is in $0,1$ units, so the comparable squared loss here is $1/6-o(1)$.

There is also a rigidity statement. If $C\to1/3$ in mean, then on a random list entry with uniform row, the joint law of $(p(x),q(z),f_i(x))$ tends to
$$
                   (U,V,\operatorname{sign}(U+V)),               \tag{2}
$$
with independent uniform $U,V$ on $[-1,1]$. The convergence holds in mean absolute error of the conditional expectations of each fixed continuous test, conditioning on the list. In particular at the extreme for squared loss the Hamming loss tends to $1/4$. We do not assert that this extreme is attainable.

## 2. Two readings of an adjacent pair

At a fixed list use independent $i,j$ from $\pi$, a uniform $x$ and $z=L(x,i)$. Write
$$
        a=f_i(x)=h_i(z),\qquad b=f_j(x),\qquad c=h_j(z).
$$
Thus $\mathbb E ab=C,\ \mathbb E ac=D$. Put $T=\mathbb E bc$. In the $Z$ test both matched entries have the same colour when $a=c$. One cross has colour $b$ and the other has colour $b'=f_i(L_j^{-1}z)$, with $L_j$ the map $x\mapsto L(x,j)$. Let $\eta_Z$ denote the probability $a=c,\ b=b'$, including repetitions, at the list. Use $\eta_X$ for the same event with the roles of the readings interchanged.

For independent uniform columns the counts of these events are bounded by $2Q_Z,2Q_X$ respectively, in counting units. Indeed in either full square chart the sum of $(a+c)(b+b')$ is nonnegative, since each adjacent product sums to a sum of row or column squares. A positive contribution is four on a monochromatic square and a negative one is minus four on a square with the two diagonals monochromatic in opposite colours. This includes all repetitions. Hence
$$
           \mathbb E_\omega(\eta_Z+\eta_X)\le 2C_0 R/l=o(1),
$$
where $C_0/n$ bounds a column marginal and $1/l$ a conditional atom. Here the joint probability of any ordered column pair is at most $C_0/(nl)$.

At the list, interchanging $i,j$ at fixed $z$ shows that the expectation of the same product is $2(C+T)$. The other chart gives $2(D+T)$, so
$$
    |C+T|\le 2\eta_Z,\qquad |D+T|\le 2\eta_X,\qquad
    \Pr\{b=c=-a\}=(1-C-D+T)/4.                                  \tag{3}
$$
This proves the first two bounds of (1). For zero errors the last probability is the unused slack $(1-3C)/4$. Absolute error bounds below also apply to deterministic lists with $\eta_Z+\eta_X$ tending to zero.

## 3. Replacing the list by scores

Fix $z$. For each $i$ let $x_i=L_i^{-1}z$ and $a_i=h_i(z)$. Inside each group $a_i=A$, form a tournament by using the bit
$$
             d_{ij}=1_{\{f_j(x_i)=-A\}}
$$
on distinct indices. When the two bits are complementary retain them. Otherwise choose complementary bits arbitrarily. Use $d_{ii}=1/2$. Write $r_A=(1+Aq(z))/2$ and
$$
     s_i=\sum_{j:a_j=a_i}\pi_j d_{ij},\qquad
     P_i=a_i(1-2s_i).
$$
In $P_i$ every $j$ of the other colour is assigned the response $a_i$. A difference there from its true response occurs precisely when $b=c=-a$. The correction in the equal group costs at most $2\eta_Z$ in overall mean. Consequently
$$
     \mathbb E_{z,i}|P_i-p(x_i)|
         \le 2\eta_Z+(1-C-D+T)/2.                                \tag{4}
$$

The weights of the scores in a group of mass $r$ satisfy
$$
        \sum_{i\text{ in group}}\pi_i u(s_i)
                                 \le \int_0^r u(t)\,dt           \tag{5}
$$
for every continuous convex $u$. In fact any subset of mass $m$ has weighted score sum at least $m^2/2$ by its internal contributions, including half the diagonal. The whole sum is $r^2/2$. Thus the left side for $(c-t)_+$ is at most $\max_{0\le m\le r}(cm-m^2/2)$, equal to the integral. Affine functions and piecewise linear interpolation finish the proof.

In particular for each $z$ the conditional distribution of $P_i$ is dominated in convex order by uniform measure on $[-1,1]$. The positive group contributes the half-density interval $[-q(z),1]$, and the negative group the remaining interval $[-1,-q(z)]$. For the absolute value test (4) now gives
$$
       \int |p|\le 1-3C/2+O(\eta_Z+\eta_X).
$$
Combine this with $(\int |p|)^2\le C$ and interchange the two charts to finish (1).

## 4. A quantitative coupling at the squared-loss endpoint

In each group order the indices by increasing score and partition $[0,r]$ consecutively into intervals of lengths $\pi_i$ in that order. Draw $t$ uniformly in the interval of the sampled $i$, ignoring zero weights. For this group the difference between $\int_0^r t^2\,dt$ and $\sum \pi_i s_i^2$ dominates the squared error $\sum_i\int_{\text{interval }i}(t-s_i)^2dt$. Indeed the integral of $s_i-t$ on every initial interval ending at a partition point is nonnegative, by the subset bound in §3, and vanishes on the whole group. Summation by parts against the increasing $s_i$ gives $\sum_i\int_{\text{interval }i}s_i(s_i-t)\,dt\le0$, as required.

Put $U=a_i(1-2t)$. Conditional on $z$, $U$ is uniform on $[-1,1]$ and $a_i=\operatorname{sign}(U+q(z))$ almost surely. By the preceding bound, summing both groups and cancelling the equal first moments,
$$
       \mathbb E_{z,i,t}|U-P_i|^2
             \le 1/3-\mathbb E_{z,i}P_i^2.                       \tag{6}
$$
At $C\to1/3$ in mean, (3) and (4) make $p(x_i)-P_i$ tend to zero in mean square by boundedness. The right side in (6) thus tends to zero as well. This couples $p(x_i)$ to a uniform variable independent of the actual $z$. Applying the other chart supplies the uniform limiting marginal for $q(z)$, since $D\to1/3$ too. In detail the conditional integral of any continuous test of $(U,q,\operatorname{sign}(U+q))$ over uniform $U$ is continuous in $q$, by boundedness and the null mass of $U=-q$. This gives (2) also for tests involving the sign. Both couplings have errors tending to zero on average over the lists, as claimed.

[DATA] [Local checker](code/check_codex_diffuse_columns.py) enumerated all 11,813 labelled partial Latin squares of orders one through three, testing 318,273 weighted laws and 94,352 transfers before the asymptotic replacements. It also checked the adjacent identities, score couplings and correction losses on 19,734 two-colour laws, including all full boards and colourings up to order three, and tested the scalar brackets by rational bounds. These are finite bookkeeping checks.

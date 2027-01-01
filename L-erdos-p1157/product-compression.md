# Products of arbitrary Latin bases and a bound uniform in the filling order

[PROOF, provisional hand proof] The following uses only one
randomized axis. The two actual matched arms are drawn from a
fixed partial Latin filling, possibly obtained by marking a
prescribed subset **before** the randomization. Both cross tests
may be chosen afterwards. This quantifier is different from the
all-mark profile results of [lift profiles](lift-profiles.md).

## 1. The coefficient multiplies

Use $\kappa=\kappa_\infty$ of [base compression (1)](base-compression.md).
For any two full Latin bases,
$$
            \kappa(P_1\otimes P_2)=\kappa(P_1)\kappa(P_2).         \tag{1}
$$
Indeed the step matrix of the direct product is the tensor
product, up to ordering of the boards. Tensor the two minimizers
for the upper bound. Tensor their two dual certificates from
base compression §1 for the reverse bound. Both the normalization
on the support and the Schatten norms multiply.

Every fixed nontrivial Latin base has $\kappa>1$. In fact $Z=P/m$
in the dual gives
$$
      \kappa(P)\ge
       \frac{m^4}{(1+(m-1)(m+1)^{1/3})^3}>1.                     \tag{2}
$$
There is a unit eigenvalue and the other $m^2-1$ singular values
have square sum $m-1$. Use concavity of $x^{2/3}$ on their
squares. The strict comparison with one also follows by strict
concavity on the full list, whose squares cannot all equal $1/m$.
Consequently any product with an unbounded number of factors
of orders in a fixed finite subset of $\{2,3,\ldots\}$ has
$\kappa\to\infty$, even with extra arbitrary factors. For example
the Latin table with rows $01234,10342,23401,34120,42013$
has four different values of $P^3$ on allowed positions and
is outside the group case. Its $j$-th power has coefficient
at least $(625/(1+4\sqrt[3]6)^3)^j$.

## 2. A deterministic removal of returns to the same board

Keep the centered operator $T=A-A_0$ of
[centered output words](centred-output-words.md). For a matrix
on physical positions write subscripts $a,b$ for whole boards.
Use the nonnegative statistic
$$
                  U=\sum_{a\ne b}\|(T^2)_{ab}\|_{\rm HS}^2 .
$$
For any two real tests $p,q$ bounded by one,
$$
 \boxed{\quad \frac1{n^2}|\langle p,Tq\rangle|
                      \le ((U+4)/\kappa(P))^{1/4}.\quad}           \tag{3}
$$
For a single test $p=q$, compress $T$ to the direction of $p$ on
each board by an isometry $J$ from the $m^2$-space into physical
positions, choosing arbitrary directions where zero. Write
$H=J^*TJ$. Then $H^2\preceq J^*T^2J$ and therefore
$\operatorname{tr}H^4\le\|J^*T^2J\|_{\rm HS}^2$ by eigenvalue
monotonicity. The off-diagonal part costs at most $U$. Each
diagonal entry is at most $1/m$ since the $m$ incident blocks
have operator norm at most $1/m$ by base compression §2. Thus
one may use $U+1$ in this case. Scale the chosen directions by
$\|p_a\|/h$ and apply (1) of base compression.

For different tests one may use the same $U+1$ by real
polarization with $(p+q)/2,(p-q)/2$ at the expense of a factor
two outside the fourth root. To obtain (3) directly, take
isometries $J_1,J_2$ for the two lists. On the span of both lists
at each board (dimension at most two) the compressed fourth
power costs at most $U+4$ by the preceding argument with
diagonal blocks of operator norm at most $1/m$. In fact $U+2$
suffices. The two-list matrix $J_1^* T J_2$ is a further
compression in the sense of multiplication by contractions, even
though it may be nonsymmetric. After scaling both lists, take
the symmetric part. This preserves the sum, keeps the support
and cannot increase the fourth Schatten norm. Use (1) of base
compression as before. No positivity of the individual four-step
summands after centering has been assumed.

## 3. Randomizing just the label axis

Prescribe any partial Latin fillings of order $h$ in the $m^2$
boxes. Independently of the original data relabel the outputs
within each box by a permutation. Require the permutations in any
list of up to **eight distinct boxes** to be independent, and
in each one require uniform images of two distinct letters.
There are no growth conditions on $h$.

Write $T_0$ for $T$ with its self-step blocks deleted and use
$U_0$ for the statistic in §2 on this operator. Then
$$
 \mathbb E U_0\le 96,\qquad
 \sup_{|p|,|q|\le1}\frac{|\langle p,Tq\rangle|}{n^2}
                \le m^{-1}+((U_0+4)/\kappa(P))^{1/4}.              \tag{4}
$$
In fact the deleted blocks have operator norm at most $1/m$
jointly, and (3) still applies to $T_0$. Consequently if
$\kappa(P)\to\infty$ the supremum is $o(1)$ in probability.
This applies to all products in §1. The proof uses a two-step
version of the path estimate of
[three centered steps](three-centred-steps.md) which also gives
a different bound for general partial bases.

Indeed expand $U_0$ in two ordered paths of length two with the
same distinct ends. Each individual path has four different
arm boxes. Its two pivot names are different since repeating
one returns along the same edge, and its two arms at each step
are different by the deleted self steps. Unless the two lists
of boxes are permutations of one another, a box occurs just
once and its centered matrix has conditional mean zero. The first
path has at most $m^4$ possibilities. Given its four boxes, there
are at most $4!$ possible second paths reusing them, since the
two ordered arms determine the two boards of a step. Before
normalization by $m^{-2}$ a path operator has mean squared
Hilbert-Schmidt norm at most $h^2/(h-1)^2\le4$ by (2) of
three centered steps. Cauchy between the two paths now proves
(4). The case $h=1$ has $T=0$.

For $F$ the union of the prescribed positions,
$Q_Z/n^3=q_0+o(1)$ in probability, with $q_0$ given by centered
output words (4). If the $XY$ boards have mean cut error $o(1)$
from any fixed $d>0$, then $q_0=d^4+o(1)$. No randomness of
the two input projections is needed. A positive base recurrence
bound also works under its own hypotheses. For any post hoc
restriction to rows and columns, apply (4) to the correspondingly
restricted $F$ on the two crosses. The product of its four
endpoint masks also restricts the two arms. This does not allow
an arbitrary post hoc restriction of the matched entries.

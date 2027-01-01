# A finite test on any Latin base and its largest possible coefficient

[PROOF, provisional hand proof] The statement separates a
base-dependent coefficient from the cost of the repeated positions.
Use the notation of [centered output words](centred-output-words.md).
In particular $T=A-A_0$ is an operator, and $V_{\rm tr}$ is the
transposed correlation of the fully centered output word.

## 1. Coefficient of the name table

For a full Latin base of order $m$ let $P$ denote the symmetric
transition of [polar scales §3](polar-scales.md). Define
$$
 \kappa_L(P)=\min_H\operatorname{tr}H^4,\qquad
 H=H^\top,\quad |H_{ab}|\le L P_{ab},\quad
                      \sum_{a,b} H_{ab}=m^2.                       \tag{1}
$$
Use $1\le L<\infty$ or $L=\infty$ with the support condition
retained. Negative values are allowed. The minimum exists by
coercivity in finite dimension. For $s_b=|\operatorname{supp}
(P^2)_{\cdot b}|$,
$$
 1\le\frac{m^4}{\sum_b s_b}\le\kappa_\infty\le\kappa_L
                    \le\operatorname{tr}P^4\le m.                 \tag{2}
$$
Indeed $H^2$ has the required support and its entry sum is
$\|H{\bf1}\|^2\ge m^2$. Apply Cauchy. On the other side $P$
is feasible, contracts and has $\operatorname{tr}P^2=m$.
At a group table $\kappa_L=k$ for every $L$, including infinity,
where $k$ counts the conjugacy classes. The lower bound follows
from $\langle H,P^3\rangle=k$ on this support and Schatten
Hölder, and $P$ attains it.

One can also take any symmetric matrix $Z$ agreeing with
$1/m^2$ on the support. Then $\kappa_\infty\ge
\|Z\|_{S_{4/3}}^{-4}$ by the same test. In fact equality holds
for a suitable choice. At a minimizer $H$ its cube is constant
on the support by differentiating along all symmetric zero-sum
perturbations there. Pair with $H$ to see that $Z=H^3/
\kappa_\infty$ works. Ordered off-diagonal entries enter the
normalization twice, exactly as they do in the trace derivative.

## 2. Finite comparison with the physical count

Use a lift with fibres of size $h$ and arbitrary partial fillings.
Put $q=Q_Z/n^3$ and let $q_0$ be the four-shadow average (4)
of centered output words. More generally, for a test function
$p$ on physical positions bounded by one put
$$
          \Delta_p=n^{-2}\langle p,Tp\rangle,\qquad
          c=(\alpha-2\alpha/h-2/h)_+ ,
$$
where $\alpha=\mathbb E_z d_z^2$ uses the whole mark as in
[polar pivots](polar-pivots.md). If $\Delta_p\ne0$, then
$$
 \boxed{\quad V_{\rm tr}\ge c^2+
                \kappa_{1/|\Delta_p|}(P)|\Delta_p|^4.\quad}        \tag{3}
$$
In particular at *any* density
$$
               q\ge q_0-\left(\frac{V_{\rm tr}-c^2}
                                      {\kappa_\infty(P)}\right)^{1/4}. \tag{4}
$$
Repeated physical arms cost $d/n$ in $q$. A fixed positive
lower bound in (4) along a sequence with $n\to\infty$ therefore
gives cubic actual counts at the specified pivot.

Here are the details. On a name step the block of $T$ equals
$L'_{ab}/m$ with $L'_{ab}g=\mathbb E_z D_z^e g^\top D_z^{e'}$,
using centered matchings at a common physical label. This block
before division is a Frobenius contraction. Indeed Cauchy pairs
$(D_z^e)^\top f$ with $g^\top D_z^{e'}$. Both matrices of second
moments $\mathbb E D_z^e(D_z^e)^\top$ and
$\mathbb E D_z^{e'}(D_z^{e'})^\top$ are bounded by the identity
since centering subtracts positive semidefinite terms.

Select the direction of $p$ on each board, using any unit vector
if zero, and let $\Pi$ project onto these $m^2$ directions.
Then $\|\Pi T\|_{\rm HS}^2\le m$ by summing $m^3$ blocks.
Also $\langle A,A_0\rangle_{\rm HS}\le m\alpha$ since $A$ has
entry sum $n^2\alpha$ and $A_0$ has entries at most $1/(mh^2)$
by name uniqueness. Thus
$$
 \|(I-\Pi)T(I-\Pi)\|_{\rm HS}^2
       \ge\operatorname{tr}T^2-2m\ge n c
$$
using also nonnegativity. Its fourth power trace is at least
$c^2$ by Cauchy in dimension at most $n^2$.
Pinching to the two subspaces cannot increase the fourth Schatten
norm, by averaging with conjugation by $2\Pi-I$.

On the first subspace compress $T$ further by using the vectors
$p_a/h$ of norm at most one instead of their unit directions.
This is multiplication on both sides by a diagonal contraction.
The resulting symmetric matrix has entries bounded by $P$ in
absolute value and sum $m^2\Delta_p$. Divide by $\Delta_p$ in
(1) to obtain (3). Taking $p=F$ gives (4), with the case of
zero difference included by the complementary trace estimate.

At half under the local cuts, $p=2F-1$ gives
$\Delta_p=4q-1/4+o(1)$ by (2) of polar pivots and the bound on
the mean operator acting on each sign in centered output words §4.
Thus at $q=o(1)$,
$$
             V_{\rm tr}\ge 1/16+(1-o(1))\kappa_5(P)/256.          \tag{5}
$$
Any fixed cap strictly above four works eventually. The baseline
$1/16$ is retained even when the name table has few returns.
At a group base the extra interval count in (5) of centered output
words can be stronger.

## 3. The near-maximum case on arbitrary Latin bases

For each fixed finite $L\ge1$, the following are equivalent
along sequences, including bounded orders.

1. $\kappa_L(P)=(1-o(1))m$.
2. $\operatorname{tr}P^4=(1-o(1))m$.
3. There is an abelian group of order $(1+o(1))m$ with injections
   from the three parts, each outside $o(m)$ exceptions, respecting
   all but $o(m^2)$ base cells.

The forward direction from 1 to 2 is (2). For 2 to 3, the ordinary
ordered rectangle count on the base is at least its transposed
count $m^4\operatorname{tr}P^4$. It is at most $m^5$ since
one starting row for the second rectangle suffices. Thus for
uniform independent first rectangle and second starting row,
the other three positions determined by matching three outputs
also give a matching fourth output with probability $1-o(1)$.

Write $R_i$ for the row permutations from columns to symbols.
For uniform independent $i,j,k,t,v$ choose $l$ by
$R_l t=R_i R_j^{-1} R_k t$. Use first rectangle with rows
$j,i$ and columns $R_j^{-1}R_k t,R_j^{-1}R_k v$. It is uniform
independently of $k$. The preceding test gives
$R_l v=R_i R_j^{-1}R_k v$ with probability $1-o(1)$. Averaging
over $v$ gives precisely the row-closure hypothesis (3) of
[rectangle completion §§2–4](rectangle-completion.md). Its
subsequent separated-permutation argument gives 3 with a finite
group, so far possibly nonabelian.

The transposed count survives passage to this group up to
$o(m^5)$. In detail, on either table a prescribed erroneous cell
in a specified slot of the rectangle pair loses at most $m^3$
choices, by choosing the other row and column of its rectangle
and one starting row of the other rectangle. Use the group order
in place of $m$ there. Transfer the common good subtable by
the injections. On the group the transposed trace divided by
the order is its commuting probability. It tends to one, forcing
abelianness, since a noncentral element has centralizer of index
at least two and a proper center has index at least two.

For 3 to 1 discard every directed name step where either board
has an undefined coordinate or either matched arm is not a good
cell. This costs $o(m^3)$ steps by uniform marginals. On the
remaining steps the two boards have the same group difference
$\alpha(i)-\beta(l)$. For any feasible $H$ the total signed
sum on all equal-difference pairs with defined coordinates is
$m^2+o(m^2)$ by the fixed cap. Group the boards by difference.
There are at most $(1+o(1))m$ classes of size at most $m$.
Their indicators divided by $\sqrt m$ are orthogonal with norms
at most one. The sum of the corresponding diagonal coefficients
of $H$ is $m+o(m)$. Jensen or Hölder gives
$\operatorname{tr}H^4\ge(1-o(1))m$. This direction uses the
bounded cap. We do not infer it for arbitrary unbounded weights.

In particular at fixed order the largest possible value $m$
is attained precisely by Latin tables isotopic to abelian groups.
The proof gives no structural conclusion at a coefficient bounded
away from the maximum.

# Centering each physical output of a rectangle separately

[PROOF, provisional hand proof] This refines the tests in
[scale returns](scale-returns.md). The statistic here sees only
one of the sixteen orthogonal pieces of the rectangle-word count.
At arbitrary density it compares actual opposite matches to a
specified independent model. No uniformity of a submark follows
from the same measurement on a larger table.

## 1. Exact centering on one axis

Let $M_z$ be the physical matching matrices of a partial Latin
table as in [polar pivots](polar-pivots.md). For now take any
partition of the label set. With $[z]$ the part at $z$ put
$$
 B_z=\mathbb E_{w\in[z]}M_w,\quad D_z=M_z-B_z,\quad
 A_0 b=\mathbb E_z B_z b^\top B_z,\quad
                  T b=\mathbb E_z D_z b^\top D_z .
$$
Here $T$ denotes an operator, not the table. Then $A=A_0+T$.
Let $N(a,b,c,d)=\operatorname{tr}M_a M_c^\top M_d M_b^\top$
be the physical word multiplicity in row-major order. Put
$$
 N_*=\prod_{\ell=1}^4(I-E_\ell) N,\qquad
 V_*=\frac{1}{n^4}\sum_w N_*(w)^2,\quad
 V_{\rm tr}=\frac{1}{n^4}\sum_w N_*(w)N_*(w^\top).
$$
Here $E_\ell$ averages the specified letter within its own part,
holding the other three fixed even at repetitions.
Multilinearity replaces all four matrices by $D$. Expanding as
in [intercalate trace (1)](intercalate-trace.md) gives
$$
     0\le \|T\|_{S_4}^4=\operatorname{tr} T^4=V_{\rm tr}
                    \le V_*\le K.                                 \tag{1}
$$
In the transposed sum one can discard all words for which either
array of names is impossible. The estimate by $V_*$ holds even
with the same restriction in its definition. The last inequality
follows by orthogonal projection. It also holds with the sum of
the other fifteen squared norms added on the left, giving equality
for the unrestricted $V_*$.

For real tests $p,q$ on physical positions bounded by one,
$$
 \frac1{n^2}|\langle p,(A-A_0)q\rangle|
                 \le \frac{\|p\|_F\|q\|_F}{n^2} V_{\rm tr}^{1/4}.   \tag{2}
$$
For $p=q=F$ the uncentered statistic is exactly $Q_Z/n^3$.
If there are $b$ label parts, the model value is at least $d^4/b$.
Indeed with $F_s$ the positions carrying a label of part $s$,
write $\lambda_s=|s|/n$, $d_s=|F_s|/n^2$. Both model crosses
can be restricted to $F_s$ at this part. By the rectangle bound
the resulting lower bound is
$\sum_s d_s^4/\lambda_s\ge d^4/(\sum_s\lambda_s^{1/3})^3$.
This also gives $d^4$ at one part. For bounded $b$, (2) at length
four may be expensive from repetitions. The operator norm in (2)
can always be bounded by $(\operatorname{tr}T^{2r})^{1/(2r)}$
for any integer $r\ge2$.

## 2. A relative test on a group of names

Now use the balanced group lift of scale returns with $m$ names,
$k$ conjugacy classes, and partition the outputs by their names.
Let $P$ denote the transition on the $m^2$ boards there, and
$\widehat P=P\otimes J_0$ with $J_0$ the averaging projection
on the $h^2$ positions inside a board. Then
$$
 \boxed{\quad \frac1{n^2}|\langle p,T q\rangle|
                    \le (V_{\rm tr}/k)^{1/4}.\quad}               \tag{3}
$$
Indeed $\widehat P^3$ has entries $k/n^2$ everywhere on the
support of $T$, and $\operatorname{tr}\widehat P^4=k$.
Pair $T$ with $\operatorname{diag}(p)\widehat P^3
\operatorname{diag}(q)$ by Schatten Hölder. This uses the test
of [crossed name mixing §1](ramsey/crossed-name-mixing.md)
on the centered operator itself, with no price for the means.

There is also a version at every even moment. Put
$k_r=\operatorname{tr}P^{2r}$. On allowed steps $P^{2r-1}$ has
constant entry $k_r/m^2$. Indeed an odd list of moves to the
neighbour indexed by $t$ has product $t$ in **both** orders.
Left multiply the odd positions by $t^{-1}$ and right multiply
the even positions by $t$. This bijects the lists with those
having product one in both orders. The value now follows by
taking the trace against $P$.
Thus the right side of (3) can be replaced by
$(\operatorname{tr}T^{2r}/k_r)^{1/(2r)}$.
In particular $k_r=m$ for all abelian bases.

## 3. What the model counts

For $p=q=F$, $A_0$ averages independently within the common
output fibre of the two arms. Its value in (3) before subtraction is
$$
 q_0=\mathbb E_{i,l,s}\mathbb E_{x,u,w,y}
           F_{ij}(x,u) F_{kl}(w,y) F_{il}(x,y) F_{kj}(w,u),
       \qquad B(i,j)=B(k,l)=s,                                    \tag{4}
$$
with independent physical variables in their own fibres. This is
valid for any full Latin base $B$. Coincident row or column names
still use independent samples. With a fixed representative in
each input fibre, let $L$ be the set of occupied pairs of
representatives on the base. If the representatives are sampled
independently and uniformly, the expected base pivot count of $L$
divided by $m^3$ differs from (4) by at most $1/m$, since only
the identity step changes the experiment. Also the mean density of
$L$ is $d$.

For example, assume $m\to\infty$ and a base bound $c(\delta)>0$
on the normalized pivot count of every base set of density at
least $\delta$. When $d\ge 2\delta$, the probability of such a set
$L$ is at least $\delta$ and $q_0\ge\delta c(\delta)-1/m$.
This uses only the explicit base input, as in
[bundled arms §1](ramsey/bundled-arms.md), but requires the
centered test on the **mark**. On a group base a fixed positive
gap of $q_0$ over the error in (3) gives $\Omega(n^3)$ physical
four-sets at the given pivot. At $d\ge1/2-o(1)$ and mean local
$XY$ cut error $o(1)$, (4) equals $1/16+o(1)$ by telescoping
the four positions. The next estimate is stronger there.

## 4. A lower bound on just the four-letter interaction

Under the assumptions of [scale returns §1](scale-returns.md),
with the same notation $D_\tau$,
$$
 \boxed{\qquad V_{\rm tr}\ge
             1/16+(D_\tau-o(1))k/256.\qquad}                       \tag{5}
$$
Since $N_*$ vanishes in mean on each word of names and the whole
support has size $n^4/m$, the remaining orthogonal pieces of $N$
already pay $m s_4^2$ in $K$. Thus (5) recovers (1) there even if
one only uses the compatible part of $V_*$. It additionally
separates all the other terms of the word count.

Replace each $L_{ab}$ by
$L'_{ab}g=L_{ab}g-\bar M^e g^\top\bar M^{e'}$ with
$\bar M^e=F_e/h$ and similarly for $e'$. The squared errors for
**all** the signed intervals together still have mean $o(1)$.
Indeed
$$
 \sum_j\|\bar M^e f_{b,j}^\top\bar M^{e'}\|_F^2
  \le \sum_j\|\bar M^e f_{b,j}^\top\|_F^2
  \le \|\bar M^e\|_F^2\|f_b\|_{\rm op}^2=o(1)
$$
in mean by the orthogonal singular decomposition. Drop the
constant test $J$ from that proof. The new block operator norms
are at most two. Apply the same two-step proof to $T^2$.

For the repeated positions, $\|A_0\|_{\rm HS}^2\le m$ by summing
the $m^3$ allowed blocks of norm at most $1/m$ in Hilbert-Schmidt
norm. Hence $\operatorname{tr}T^2=n\alpha+o(n)$ since $m=o(n)$.
The diagonal of $T^2$ is at most $4/n$ entrywise, by Jensen or
directly since both $A$ and $A_0$ have nonnegative rows of sum
at most one and entries at most $1/n$. Removing that diagonal
therefore costs at most $4/h$ in operator norm after the division
on returning blocks, while its squared mass is at least $1/16+o(1)$.
The other inputs are orthogonal with norms at most one, so no
frame correction is needed. This proves (5).

## 5. Arbitrary Latin base

Here the regularity of the **four-step returns** on names can
be dispensed with, at a possible loss. For a full Latin base
of order $m$ let $P$ be its step on boards from polar scales.
Put $s_b=|\{a:(P^2)_{ab}>0\}|$. With the same cut and low-count
assumptions of §4, for any fixed $L\ge1$ we have
$$
 V_{\rm tr}\ge \frac1{16}+\frac1{256}
   \mathbb E_{b,v}\left[\min\left(L,\frac{m^2}{s_b}\right)
                 \sum_j\min(1,p_j(b)/\tau)\right]-o_{L,\tau}(1).    \tag{6}
$$
In particular this gives the price $1/16+D_\tau/256-o(1)$ on
every Latin base. The following proof also gives the factor
$m^2/s_b$ up to a **relative** $o(1)$ on any collection where
these factors are comparable and the collection has positive
density.

Take the two-step law with initial board $b$ uniform and
conditional endpoint $a$ of probability $r_{ab}=(P^2)_{ab}$.
Both steps have the stationary law without conditioning on a
return. Write $D'_{ab}$ for the blocks of $T^2$ with the diagonal
removed and divided by $r_{ab}$ on its support. The same proof as
§4 gives
$$
  \mathbb E_{b,a,v}\sum_j\|D'_{ab} f_{b,j}-\beta^2 f_{a,j}\|_F^2
      =o(1),\qquad \mathbb E_{b,a,v}\sum_j|p_j(b)-p_j(a)|=o(1).
$$
Use (2) of polar scales along the two steps for the last assertion.
For each fixed $b,v$ define
$z_{ab}^2=\sum_j\|D'_{ab}f_{b,j}\|_F^2/\max(\tau,p_j(b))$.
In mean absolute error this differs from
$\beta^4 d_b(v)$ by $o(1)$ where
$d_b(v)=\sum_j\min(1,p_j(b)/\tau)$.
Here $1\le d_b(v)\le1/\tau$ and $z_{ab}$ is bounded at fixed
$\tau$. Thus $(\sum_a r_{ab} z_{ab})^2$ differs from
$\beta^4 d_b(v)$ by $o(1)$ also in mean over $b,v$.
By orthogonality the contribution to the squared norm off the
physical diagonal from this starting board is at least
$$
       \sum_a r_{ab}^2 z_{ab}^2
           \ge s_b^{-1}\left(\sum_a r_{ab} z_{ab}\right)^2 .
$$
Truncate the coefficient **before** charging the mean error and
restore the diagonal. This proves (6). For a collection as stated,
one may instead divide by the largest coefficient on it and use
zero off the collection.

This estimate uses actual two-step paths and survives highly
nonuniform fourth-return probabilities. It leaves open whether
the required concentration or its failure is forced in general.

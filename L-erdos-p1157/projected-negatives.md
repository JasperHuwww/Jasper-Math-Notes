# An ordered response test for the image of a page pair

[PROOF, provisional hand proof] The query on the column side may be an
arbitrary substochastic matrix. Only the row side uses an iid mixture.
The key trick is to use the **same matching** for the two successive
row comparisons, while estimating the resulting failure by the
unrestricted square of the row transition. The column query of most
interest is the matching image of the row transition itself.

## 1. Finite statement

Use a partial Latin table $T$ on three $n$-sets, shadows $F,G,H$ on
$XY,XZ,YZ$, and the conventions of [negative capacity §1](negative-capacity.md).
For the moment allow any random subprobability $\lambda$ on $X$ with
$\mathbb E\lambda(x)\le 1/n$. Put
$$
 A=n\mathbb E\lambda\lambda^\top,\qquad
 a_x=n\mathbb E\lambda(x),\qquad r=\operatorname{tr}A^2,\qquad
 w_X=\mathbb E_x|d_x-1/2|.
$$
Thus the row sums of $A$ are at most $a_x\le1$. Use the actual costs
$$
 S=n^{-1}\sum_{x,s}A(x,s)T_0(x,s),\qquad
 e=n^{-1}\sum_{x,s}(A^2)(x,s)T_0(x,s),\qquad
 T_0(x,s)=n^{-1}\sum_{y,z}T(x,y,z)F(s,y)G(s,z).
$$
Here $A^2$ is ordinary matrix multiplication, with no common pivot
condition. Its two-step comparison stays on $X$.

For ordered records $i=(x,y,z),j=(r',t,z)$ on the same matching, let
$Q(y,t)\ge0$ have row and column sums at most $h$ and total sum $qn$.
Allow any weights
$$
       0\le \theta_{ij}\le\min(A(x,r'),Q(y,t)).
$$
No symmetry is necessary. We have
$$
 \boxed{\quad
   \frac1{n^2}\sum_{z,i,j} a_{x_i}\theta_{ij}(1-F(x_i,y_j))
      \le\sqrt{q(e+S+w_X)}+2h\sqrt{S+w_X} .\quad}                \tag{1}
$$
In particular this does not charge a four-corner error or assume a
small actual count. The other part of the overlap, with $F(x_i,y_j)=1$,
has mass at most $S$ in the same units even without $a_{x_i}$:
use the actual second arm and the symmetry of $A$.

## 2. Why the order of the two bits matters

For fixed $y,t$ write $10,01$ for the sets of rows giving these
ordered answers to $F(\cdot,y),F(\cdot,t)$. On $10$ let $u(x)$ be
$\theta_{ij}/Q(y,t)$, zero when no such record exists or the denominator
vanishes, and set it to zero elsewhere. The arm at $x,y$ determines
$z$, and then $t,z$ determine the second arm. Define
$$
 L(x;y,t)=\sum_s A(x,s)(1-F(s,y))F(s,t).
$$
Then
$$
 \mathbb E_x a_x u(x)=\mathbb E\lambda(u),\qquad
 \mathbb E_x u(x)L(x;y,t)=\mathbb E\lambda(u)\lambda(01).
$$
Let $l^2=\mathbb E\lambda(u)^2$ and
$b_{yt}^2=\mathbb E(\lambda(10)-\lambda(01))^2$.
Since $\lambda(10)\ge\lambda(u)$, Cauchy gives
$\mathbb E\lambda(u)\lambda(01)\ge l(l-b_{yt})$. Therefore
$$
         \mathbb E_x a_x u(x)
                   \le b_{yt}+\sqrt{\mathbb E_x u(x)L(x;y,t)}.    \tag{2}
$$
The difference in $b_{yt}$ is the difference of the two page
degrees, in which the common $11$ cancels. By
[transported degree (2)](transported-degree.md) applied to $\lambda$
and averaged,
$$
 \mathbb E_y\mathbb E
  \left(\sum_s\lambda(s)(F(s,y)-1/2)\right)^2\le S+w_X.
$$
Hence $n^{-1}\sum Q(y,t)b_{yt}\le2h\sqrt{S+w_X}$.

It remains to pay for $L$. In $n^{-2}\sum\theta_{ij} L(x_i;y_i,y_j)$
one may bound $1-F(s,y)$ by $G(s,z)$ plus the indicator of two zeros.
The latter costs at most $S+w_X$ by the row sum of $A$ and the signed
identity just used. Explicitly the difference of the double-one and
double-zero costs is the mean squared signed degree norm plus
$\mathbb E[(\sum\lambda)\sum_s\lambda(s)(d_s-1/2)]\ge-w_X$.
The rest is bounded by
$$
 \frac1{n^2}\sum_{x,r',s,t,z} A(x,r') A(x,s)
                      T(r',t,z) F(s,t)G(s,z)=e .
$$
Here the first arm at $x,z$ has at most one possible $y$ and has
been dropped. The comparison $A(x,s)$ still refers to the same $x$
as $A(x,r')$. Multiply (2) by $Q(y,t)/n$, sum and apply Cauchy.
This proves (1).

## 3. Comparing with the average over the physical pivot

Transport the row law by the actual matching at an independent
uniform $z$. Its unnormalized conditional vector is
$\mu_{D,z}(y)=\sum_x T(x,y,z)\lambda_D(x)$ where $D$ indexes
the original law. Write
$$
 B(y,t)=n\mathbb E_{D,z}\mu_{D,z}(y)\mu_{D,z}(t)
       =\frac1n\sum_{z,i,j:\,y_i=y,\,y_j=t} A(x_i,x_j).
$$
It is symmetric substochastic and $\mathbb E_{D,z}\mu_{D,z}(y)\le1/n$.
Cut $A$ entrywise at $c>0$ by retaining only entries at most $c$ with
$a_x,a_{r'}\ge b>0$ at their ends. Let $B_0$ be their matching
image, further retaining only minus records. This mask need not give
a positive semidefinite matrix. We have
$$
 \boxed{\quad
  \|B_0\|_F^2\le\frac{cn}{b}
           \left(\sqrt{e+S+w_X}+2\sqrt{S+w_X}\right).\quad}       \tag{3}
$$
Take $Q=B_0$, $q,h\le1$, and $\theta_{ij}$ on retained records
equal to $A(x_i,x_j) B_0(y_i,y_j)/c$. Both factors are at most $c$
since at most $n$ records are averaged at a pair. This is admissible
in (1). Its mass before multiplying by $a_x$ is
$\|B_0\|_F^2/(nc)$ by the defining average. The use of the same
weights in both readings is essential.

The mass of $B$ in units of $n$ equals the mean $G$-codegree in
the original pair law $A/n$ (not divided by its mass). In passing
to $B_0$ the loss is at most
$$
                2S+2b+\frac{r}{nc}.                              \tag{4}
$$
Each positive cross costs $S$, the two low-marginal ends cost at most
$2b$, and high entries are charged to their squared sum. This estimate
allows one to choose a fixed $b$ and $c=C r/n$ to retain nearly
all mass at a fixed positive initial density. In particular with
$e+S+w_X=o(1)$ one can retain all but $o(1)$ mass with
$\|B_0\|_F^2=o(r)$ by a diagonal choice of the cutoffs. The statement
is about a retained submeasure. It gives no general bound of that
order for the untrimmed squared sum.

## 4. A quantitative budget using the transported shift

Suppose now that $A$ comes from the raw $X$ pages, $d\to1/2$,
$S+w_X+w_Y=o(1)$ and the one transported shift
$$
     S'=\frac1n\sum_{y,t} B(y,t)T_{0,Y}(y,t)
$$
tends to zero. This uses the order $X$ to $Y$ through $Z$, then
a fresh test on $Y$. No assumption on $e$ or any other orientation
is made. There is an absolute implicit constant such that eventually
$$
             \boxed{\quad 1\ll \nu_Z r
                   \left(e+\sqrt{S+w_X}\right).\quad}             \tag{5}
$$
In particular $\nu_Z r\to\infty$ when $e=o(1)$. The number of
actual double negatives is then $\omega(n^3/r)$ on this pivot, even
if it is subcubic. The same proof works with any initial mixture of
mass bounded below, with the constant allowed to depend on that bound.

To prove this choose small fixed $b$ and large fixed $C$ in (4).
The initial pair mass is $M\ge d^8$, and the transported mass is
at least $M(1/4-o(1))$ by the first Jensen step of
[negative capacity §2](negative-capacity.md). Thus $B_0/n$
retains a fixed positive mass. Under $B/n$ all but $o(1)$ mass is
on ordered column pairs with at least $n/8$ minus records at $Z$.
Indeed apply the signed restriction and codegree proof of negative
capacity §3 directly to $\mu_{D,z}$ with $S',w_Y$ and uniform upper
marginal. It needs no concentration of the total mass of a key:
the two linear terms are bounded by $O(w_Y)$ before normalization,
the centered inner product by $4\sqrt{S'+w_Y}$, and the two
$T_0$ terms by $2S'$. This also applies to the retained submeasure
by domination.

The symmetric set of such column pairs has size at most $8\nu_Z n^2$.
Delete from it all pairs meeting a vertex of degree above $D\nu_Z n$
for large fixed $D$. There are at most $8n/D$ such vertices, and
$B_0$ is substochastic, so fixed positive mass remains. Call the
remaining set $\mathcal E$. Take
$$
             Q(y,t)= (C r/n)1_{\mathcal E}(y,t).
$$
Here $q,h\le CD r\nu_Z$. In (1) use the weights $A(x_i,x_j)$ on
the minus records retained in $B_0$ above $\mathcal E$, zero elsewhere.
The left side is bounded below by a positive constant. Therefore
$$
   1\ll \sqrt{r\nu_Z(e+S+w_X)}+r\nu_Z\sqrt{S+w_X},
$$
which gives (5) by considering the two terms separately.

One can exchange the roles of the last two parts. With both
one-transport costs small, the same source $A$ and the same $e$
work for both budgets. The transport in this argument is a fresh
matching, while $e$ uses an intermediate row and two independent
page keys.

## 5. Consequences for real tables

First, if $S+w_X=o(1)$ and $S'+w_Y=o(1)$, a bounded value of
$\nu_Z r$ forces $e$ bounded below. For $r=o(n)$ the same-axis
two-step comparison gives
$$
       U_{17}\gg n^3/\operatorname{tr}A^4 ,                       \tag{6}
$$
where $U_{17}$ counts originally missing triples having all pair
owners and word cost at most seventeen. The terminal weight of a
fixed target $(s,y,z)$ is at most $(A^2)_{xs}/n^2$, with $x$
determined by $y,z$. The diagonal costs $r/n$ and the squared sum
is at most $\operatorname{tr}A^4/n^3$. This proves (6).
The argument of [negative returns §8](negative-returns.md) in
the original weights gives injective supply and exact costs after
one small deletion here as well. In fact $K/n\le\sqrt{r/n}$, and
bounded row sums alone suffice for the collision estimates.
The constants can depend on the bound for $\nu_Z r$.

For a second formulation, assume $\Delta=o(1)$, $K=o(n)$,
and $U_{17}=o(n^3/r)$ on one prescribed source axis.
Then $S,S',e=o(1)$ in both orders from that source. For $S$ the
comparison costs eight and the base costs one. For $S'$ add two
matching entries before the base. Both transition matrices have
squared Frobenius norm at most $r$ by averaging partial injections
and diagonal sum at most $K$. For $e$ use $\operatorname{tr}A^4\le r$
since $A$ is a symmetric substochastic Gram. In each case pay the
diagonal separately and apply the target Cauchy bound above.
If also $N=o(n^3)$, then $d\to1/2$ and $w=o(1)$ by
[half cap](half-cap.md). Thus
$$
                  r\min(\nu_Y,\nu_Z)\longrightarrow\infty.       \tag{7}
$$
The line conclusion can instead be supplied by the all-axis
one-shift assumptions of [letter pages](letter-pages.md).

No four-corner comparison, joint saturation, or equivalence of the
two projected pair laws enters (5)–(7). These are necessary tests.
They do not rule out a large enough supply of minus records.

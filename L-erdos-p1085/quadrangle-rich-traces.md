# A global upper bound for rich rows and columns on two cyclic lists

Local manuscript for [the ordered sum](quadrangle-orders.md). This
uses the original upper and lower bounds on gap multiplicities and
the residual distance-support bound in [the quadrangle note](rank-four-quadrangles.md).
The point-circle and lens estimates used below are literature inputs.

## Result [LIT + PROOF]

Put $\ell=\log(2n)$, $w=I/n$ and keep the original quadrangle
weights. For a point $x$ let $B_x$ denote the punctured two-step
ball in the original retained multigraph, before the deletions in
this note. For a circle $F$ let $P_F$ be its original marked set.

After deleting $o(I)$ gap copies the following quadrangles have
total surviving weight $o(n^2)$. They have a side with endpoints
$x,y$ for which the other side at $y$ is on a circle $F$ satisfying
$|B_x\cap P_F|\ge n^{3/20}$.

The test applies to all eight oriented sides. In particular with
opposite lists on $C,C'$ a large row or column of the connector
support matrix is negligible **when the row or column is used**.
The statement counts even those additional members of the trace
joined by two steps. The test does not discard an entire circle
pair just because its matrix has one rich row somewhere.

One can replace $(B_x)$ by any prescribed family of subsets of the
point set with $\sum_x |B_x|\ll n^2/w^2$. The deleted gaps may
depend on this family. The constant $3/20$ can be replaced by any
fixed exponent greater than $4/27$.

## 1. Deletions

The only incidence input beyond the original construction is the
usual planar estimate, here with $\ell$ in the logarithmic factor.
For $m$ points and $c$ circles, both at most $n$, we use

$$
 I(m,c)\ll m^{2/3}c^{2/3}+m^{6/11}c^{9/11}\ell^{2/11}+m+c.
 \tag{1}
$$

This follows from [Ezra, Raz, Sharir and Zahl, Theorem 1 and §5.1](https://arxiv.org/pdf/2012.04204).
It bounds all incidences and therefore arbitrary selected ones.
It gives $w\ll n^{4/11}\ell^{2/11}$.

Set $M_*=n^{7/18}\ell$ and delete the gaps incident to any $x$
with $|B_x|>M_*$. There are at most
$O(n^2/(w^2 M_*))=O(n^{17/18}/\ell)$ such points.
By (1) their marked incidences cost at most

$$
 O(n^{35/27}+n^{4/3}\ell^{-4/11}+n)=o(I).
$$

Each lost incidence costs at most two gaps. Next put

$$
 R_0=\left\lceil(n^{1/2}\ell^2/w)^{2/3}\right\rceil .
$$

Discard every pair with multiplicity greater than $R_0$, costing
$O(n^{3/2}\ell/R_0^{3/2}+n)=O(I/\ell+n)=o(I)$ by the degree
sum for nonoverlapping lenses in the same paper. The gaps used in
this test are all shorter than a semicircle. The cap $R_0$ is applied
to gap copies, without altering $W_{ab},D_x,\gamma_x,U$.

## 2. A trace incidence calculation

For each remaining $x$ write $m_x=|B_x|$ and
$h_{xF}=|B_x\cap P_F|$. By (1), the number of $F$ with
$h_{xF}\ge r$ for $r$ larger than an absolute constant is

$$
 O(m_x/r+m_x^2/r^3+m_x^3\ell/r^{11/2}).
$$

Indeed apply (1) only to those circles and to $B_x$, absorb the
linear circle term, and solve separately for the number of circles
in the three other terms. Sum dyadically from $r=t$ up to $n$.
Since $\sum_x m_x\ll n^2/w^2$ and $m_x\le M_*$, this gives

$$
 \sum_x\sum_{F:h_{xF}\ge t} h_{xF}
 \ll \frac{n^2}{w^2}
 \left(\ell+\frac{M_*}{t^2}+\frac{M_*^2\ell}{t^{9/2}}\right).
 \tag{2}
$$

For the original choice of $B_x$ every gap endpoint $y$ joined
to $x$ belongs to $B_x$. For the generalization to arbitrary sets,
one may first adjoin the one-step neighbors to every $B_x$.
Their total cardinality is $O(n^2/w^2)$ by the residual support
bound. This only enlarges the exceptional family.

## 3. Returning to the original weights

Fix an oriented side $x,y$ and the support $F$ of the next side at
$y$, in a prescribed position of the quadrangle. There are at most
$R_0$ possible copies of the first side and two choices on $F$.
For a fixed choice of both edges the remaining weight is at most
$U$ if $y=p$ or $q$, by summing the other path with denominator
$W_{ab}$. When $y=a$ or $b$ the bound is $wR_0$. For example at
$a$ the sum over $b$ is at most

$$
 \gamma_p\gamma_q\sum_b\bar\mu_{pb}\bar\mu_{qb}
 \le R_0\gamma_p D_p\le R_0w ,
$$

where $\bar\mu$ counts the surviving copies and we used $U/W_{ab}\le1$.
Also $U\ll wR_0$ since
$w^3/(nR_0)\ll w^{11/3}/(n^{4/3}\ell^{4/3})\ll1$.
So the weight per triple $(x,y,F)$ is $O(wR_0^2)$.

By (2) and $w\ge n^{1/3}$, the weight of the tested subfamily is

$$
 \ll \frac{n^2 R_0^2}{w}
 \left(\ell+\frac{M_*}{t^2}+\frac{M_*^2\ell}{t^{9/2}}\right)
 \ll n^{17/9}\ell^{8/3}
 \left(\ell+\frac{M_*}{t^2}+\frac{M_*^2\ell}{t^{9/2}}\right).
$$

For $t=n^{3/20}$ the three powers of $n$ are respectively
$17/9$, $89/45$ and $239/120$, all strictly below two. The last
term requires the exponent of $t$ to exceed $4/27$, and the middle
term requires only $5/36$. Summing over the eight positions preserves
the bound. The gap load estimate in the lower-bound note shows the
initial deletions still leave $\Omega(w^6)$ total weight.

## 4. Opposite pairs with large total weight [PROOF using (1)]

There is a further global consequence. Write $X_1(C,C')$ for the
weight on an ordered pair after the deletions and after *excluding
the quadrangles counted by §3*. One more deletion of $o(I)$ gaps
is used below. Then

$$
 \sum_{(C,C'):X_1(C,C')\ge n^{13/25}} X_1(C,C')=o(n^2). \tag{3}
$$

This tests the total contribution of a fixed pair, including
contributions from many cells with no common row or column.

First delete gaps on circles with more than
$H=n^{10/27}\ell$ original marks. By (1) with $m=n$, summing the
circle tail from $H$ up costs
$O(n\ell+n^2/H^2+n^3\ell/H^{9/2})=o(I)$ marked incidences.
For undeleted $C$ put $h_C=|P_C|\le H$. Fix $t=n^{3/20}$.
For a point $b$ with $|P_C\cap B_b|<t$ let

$$
 Z_C(b)=\sum_{p\in P_C}\gamma_p\bar\mu_{pb},
$$

and put $Z_C(b)=0$ otherwise. Here $\bar\mu$ counts the surviving
gap copies. All one-step neighbors belong to $B_b$. Thus

$$
 Z_C(b)\le T=R_0 t,\quad
 S_C=\sum_b Z_C(b)\le w h_C,\quad
 X_1(C,C')\le 4R_0\sum_{b\in P_{C'}} Z_C(b). \tag{4}
$$

For the last inequality, once $p,b$ are fixed, $a$ and $q$ have
at most two choices each in the respective cyclic lists. There are
at most $R_0$ choices for the connector through $q,a$.
Drop $U/W_{ab}$ and $\gamma_q$, which are at most one. Every
contributing $b$ satisfies the trace test because the side $b,p$
is followed at $p$ by the side on $C$.

For any $j$ opposite circles sample each point independently with
probability $Z_C(b)/T$. By (1) and concavity the sum of their
weighted incidences is

$$
 O\left(T^{1/3} S_C^{2/3} j^{2/3}
 + T^{5/11} S_C^{6/11} j^{9/11}\ell^{2/11}
 +S_C+Tj\right).
$$

For fixed $C$ take the $j$ circles with $X_1(C,C')\ge\Lambda$ and
let $F_C$ be their total weight. Since $j\le F_C/\Lambda$, multiply
the last display by $4R_0$ and use (4). When
$\Lambda=n^{13/25}$ we have $R_0T=o(\Lambda)$.
Absorb the linear $j$ term and solve each power inequality for $F_C$,
obtaining

$$
 F_C\ll R_0 S_C+
 \frac{R_0^3 T S_C^2}{\Lambda^2}
 +\frac{R_0^{11/2} T^{5/2}\ell S_C^3}{\Lambda^{9/2}}.
$$

Since $\sum_C S_C^r\le w^r H^{r-1}I$ for $r=1,2,3$, we get

$$
 \sum_C F_C\ll
 R_0nw^2+
 \frac{R_0^4 t\,nHw^3}{\Lambda^2}
 +\frac{R_0^8 t^{5/2}\ell\,nH^2w^4}{\Lambda^{9/2}}.
$$

Up to fixed powers of $\ell$ the exponents are at most

$$
 \frac{20}{11},\qquad \frac{17671}{5940}-\frac{26}{25},\qquad
 \frac{937}{216}-\frac{117}{50}=\frac{10789}{5400}<2 .
$$

The last term decreases in $w$ after substitution of $R_0$ and uses
$w\ge n^{1/3}$. The first two increase and use the upper bound on
$w$. This proves (3). In particular, in any excess sequence at least
$\Omega(w^6/n^{13/25})$ distinct ordered opposite pairs must still
contribute after these tests. The same proof works with $D,E$ fixed,
by reversing the order of the two intermediate vertices and dropping
eligibility for the upper bound. The density cutoff is applied to
the weight left after the specified exclusions, not to the original
mass of an untouched pair.

## 5. Long routes with interior switches [PROOF]

There is a stronger choice of the sets $B_x$. Starting with the
already certified retained multigraph, delete $o(I)$ more gaps.
Permit a route to run along a gap or part of it and change to a
different gap at a shared endpoint or at an interior intersection
of their circles. Charge one step for each gap used, even partially.
For distinct marked endpoints use routes with no repeated gap copy.
Put

$$
 r=\left\lfloor\min\{\ell,L\sqrt{\tau}\}\right\rfloor,\qquad
 k'=\left\lceil\frac{w^3}{n\ell^5}\right\rceil,\qquad
 \tau=w/(n^{1/3}L).
$$

The sets $B_x$ can contain **all** other vertices reachable from
$x$ by a route of at most $r$ steps after this extra deletion.
One can also keep the original two-step sets in their union.

Indeed greedily pack routes between distinct marked vertices with
pair multiplicity at most $k'$, consuming whole gap copies. Require
each route to start and end at endpoints of its first and last
copies. If a pair is still reachable at termination then it is
saturated. The local drawing argument of
[the switching lemma](rank-four-switching.md) remains valid. At
each intersection disk there are at most two geometric ports per
circle, even if a used segment ends there and turns along another
circle. Disjoint gap usage prevents duplication of a port. Unused
parts are erased, and a route can be shortened across any zero-length
step at a multiple contact. Thus the drawn routes have $O(n^2)$
crossings. For $F$ packed routes,

$$
 F\ll k'n+(k')^{1/3}n^{4/3},\qquad
 \frac{rF}{I}\ll r/w+rw^2/(n\ell^5)+
 \frac{r}{\tau L}+\frac{r}{\ell^{5/3}}=o(1).
$$

Here $r/(\tau L)\le1/\sqrt{\tau}$ and $r\le\ell$.
The ordered reachable support is at most

$$
 2 F/k'\ll n+\frac{n^{4/3}}{(k')^{2/3}}
 \ll \ell^{10/3}n^2/w^2 .
$$

Use $M_*=n^{7/18}\ell^5$ in §1. The exceptional set then has
$O(n^{17/18}/\ell^{5/3})$ vertices. The extra fixed logarithmic
factors in (2) do not change any strict power comparison in §3,
and §4 uses only the threshold $t$ after the trace exclusion.
The order of operations is important. Freeze $W,\gamma$ and all
eligibility tests at their original values, pack these new routes,
record their residual reachable sets, then apply §§1–4. Later
deletions can only reduce reachability.

## 6. Interpretation

For the actual balls every two-step neighbor list is short in total,
yet locally may be very large. The proof uses the global incidence
estimate to control large balls before bounding high traces. The
[fixed-pair construction](quadrangle-fixed-pair.md) in the dense
matrix case has trace size at least $s=N^{3/11}$, much larger than
$N^{3/20}$. It illustrates the type of obstruction removed by this
estimate when the true global hypotheses are in force.

There remains no bound here on diagonal products in matrices whose
participating rows and columns have few hits. In particular separated
two-cell patterns can pass all these tests.

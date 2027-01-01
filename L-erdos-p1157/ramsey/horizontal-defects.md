# Missing conic points along an entire isotropic line

[PROOF mod LIT and finite computation, provisional. Independent challenge requested.] The geometric inputs are the [matched pencils](horizontal-ovoids.md) from the [global gap source](https://itsdavis.com/solved-conjectures/results/tallini-partial-ovoids/global-gap/), [ordinary joins](horizontal-pencils.md), the planar Kakeya bound and the finite arc tables specified below. The spectral application uses [horizontal residual §§1–5](horizontal-residual.md) and its earlier joint inputs. No priority claim.

For the limiting maximum independent fraction of the free horizontal graph we obtain
$$
   \lambda_p^\infty <\frac1{2p}-\frac{c_p}{p^3},\qquad
   c_{17}=\frac1{128},\quad c_{19}=\frac1{12},\quad c_{23}=\frac15 .
   \tag{1}
$$
In particular [horizontal pencils (8)](horizontal-pencils.md) now holds at every prime $p\ge19$, and the strict reciprocal comparison holds at every prime $p\ge17$. The regularity or inverse theorem for the transfer to actual marks is separate.

## 1. Two weighted counts

Work in $W(3,p)$ with an admissible set $O$ of $n=p^2+1-b$ projective points, meaning no two different points in $O$ are perpendicular. For each of the following rows we exclude this exact $n$, hence all larger sizes by taking a subset. The second row at 23 gives the stronger bound.

| $p$ | $b$ | $t$ | $A$ | lower bound $a$ on the joint cost | upper bound $R$ per occupied isotropic line |
|---:|---:|---:|---:|---:|---:|
|17|38|4|5/4|3|9|
|19|46|4|3/2|4|6|
|23|56|3|7/3|6|3|
|23|61|4|7/4|6|4|

For outside poles $z$ let $m_z=|O\cap z^\perp|$, $D_z=p+1-m_z$ and $h_z=\sum_{L\subset z^\perp}w(k_L)$ for $k_L=|O\cap L|$, $w(0)=0$ and $w(k)=\binom{k-1}2$ for $k\ge1$. There are $N=p^3+p+b$ outside poles. Each isotropic line has at most one chosen point, so $D_z\ge0$. There are exactly $K=n(p+1)$ occupied isotropic lines. The moments from [horizontal ovoids §2](horizontal-ovoids.md) are
$$
       S_1=\sum_zD_z=(p+1)^2b,\qquad
       S_2=\sum_z D_z^2=(p+1)b(2p+b).
$$

In the [polar support count](horizontal-polar-pairs.md) retain the exact number $K$ on the fixed lines. Nonisotropic lines occur in $p^2(p^2+1)/2$ polar pairs. At most one member of each pair is occupied. There are $p^2+p+1$ lines on a point. Thus
$$
 \sum_L w(k_L)\le K+\frac{p^2(p^2+1)}2-n(p^2+p+1)+\binom n2
           =\binom b2,\qquad
 H=\sum_z h_z\le H_*=(p+1)\binom b2.                               \tag{2}
$$
The equality of the two ways of counting weights up to the factor $p+1$ holds because every line of positive weight has its polar disjoint from $O$.

For each line $L$ with $k=k_L\ge 3$,
$$
            \sum_{z\in L^\perp}D_z=b-(k-2)p.                       \tag{3}
$$
Indeed the $k$ points on $L$ each count $p+1$ times in the sum of $m_z$ and each other chosen point counts once. Since $2p\le b<3p$, only $k=3,4$ occur. Write $H_4$ for the part of $H$ contributed by $4$-secants and $H_0'=\sum_{D_z=0}h_z$. At least $3p+1-b$ points on the polar of a $4$-secant have $D_z=0$ by integrality. Hence
$$
 \sum_z m_z h_z=\left(p+1-\frac{b-p}{p+1}\right)H
                      +\frac p{p+1} H_4,\qquad
 H_0'\ge\frac{3p+1-b}{p+1}H_4.                                   \tag{4}
$$
These are weighted by $w(k)$ throughout.

## 2. A lower bound for incidences with arc sections

A pole is good if $D_z\le t$ and $h_z=0$. Adjoin $z$ to its section. The enlarged set has $p+2-D_z$ points and the same weight $h_z$, since lines through $z$ in $z^\perp$ are isotropic. For a nonarc, [horizontal pencils (1)](horizontal-pencils.md) gives $h_z\ge\lceil p/3\rceil-D_z$.

At $D_z=0$ use the sharper $h_z\ge h_0=(p-1)/2$. In the dual plane take the line corresponding to $z$ as the line at infinity. The other $p+1$ dual lines have distinct directions since no join through $z$ contains two other points. Their union in the affine plane has size $p(p+1)/2+h_z$ by counting lines, pairs and the excess $w(k)$. Apply [Blokhuis–Mazzocca, Proposition 7](https://arxiv.org/pdf/0911.4370#page=4). In particular $D_z\ge1$ at every good pole.

Write $u=t+1$ and $\epsilon=1-Au/h_0$. The rows satisfy $A=(\lceil p/3\rceil-1)/t\ge1$, $\epsilon\ge0$ and
$$
                 \epsilon(3p+1-b)\ge p/(p+1).
$$
For $1\le D_z\le t$ at a nongood pole, $h_z\ge A(u-D_z)$. For $D_z=0$ we have $(1-\epsilon)h_z\ge Au$. For $D_z>t$ the right side is nonpositive. Multiplying by $m_z$ and using (4) gives
$$
 \begin{split}
 \sum_{z\ {\rm good}}m_z(u-D_z)
  &\ge\sum_z m_z(u-D_z)-
         \frac{\sum_z m_z h_z-(p+1)\epsilon H_0'}{A}\\
  &\ge (p+1)uN-(p+1+u)S_1+S_2-
        \left(p+1-\frac{b-p}{p+1}\right)\frac{H_*}{A}.
                                                        \tag{5}
 \end{split}
$$
In particular the extra charge for $4$-secants in (4) is covered even if their polar lines intersect. For the four rows the last expression minus $RK$ is respectively $9804/5,14390,17028,1440/7$, all strictly positive.

## 3. Conic input and the cost of a pair

At every good pole the enlarged section is an arc on a nonsingular conic over the field. For $p=17,19,23$ the required sizes are at least $15,17,21$ respectively. [Sticker, Classification of Arcs in Small Desarguesian Projective Planes, §5.3, printed pp. 120–121](https://backoffice.biblio.ugent.be/download/4337100/8642807#page=130) and [the continuation for 19 and 23](https://backoffice.biblio.ugent.be/download/4337100/8642807#page=131) give exactly one class of arcs of each of these sizes and larger through $p+1$. Conic subsets exist at each size. This uses the reported finite classification as a literature input, without a replay of the classifications. For the first row at 23 one can instead invoke [Ball–Lavrauw, Theorem 1](https://arxiv.org/pdf/1705.10940#page=2) with $1\le D_z\le3$, as in [horizontal pencils §6](horizontal-pencils.md). The degree increment is one, $D_z+2\le(D_z+2)(D_z+1)/2$, and the nonconic case would give at most $16$ points by Bézout. A singular conic cannot contain so many points of an arc.

Fix an occupied isotropic line $\ell$ and its unique chosen point $v$. Every good pole $z\in\ell$ has $z,v$ on its conic $C_z$ and misses exactly $D_z-1$ of its points from the enlarged section, all off $\ell$. Another good pole $y\in\ell$ is off $C_z$. In the two polar planes the finite lines of the pencils at $y$ and $z$ respectively are paired by orthogonality, with $\ell$ at infinity. This is the projectivity of [horizontal ovoids §4](horizontal-ovoids.md).

In common affine coordinates the numbers of conic points on the finite lines have the form
$$
          1+\chi((X-c)^2-d),\qquad c\in\mathbb F_p,\quad d\ne0,
$$
where $\chi(0)=0$. This includes tangents. Indeed the discriminant of the equation along each line has nonzero square leading coefficient since $\ell$ is a secant, and is squarefree by nonsingularity of the conic. For two such lists $f,g$, the minimum of $\sum_X\min(f(X),g(X))$ is $3,4,6$ at $17,19,23$ respectively. In all three cases there is at least one $X$ with $f(X)=g(X)=2$. These assertions are finite exhaustive tests in [the checker](check_horizontal_defects.py).

At each common positive parameter at least one side must lose every point of that conic on the corresponding line. Otherwise there are two perpendicular chosen points. Finite lines avoid both $v$ and the pole on their own conic, and distinct lines of the pencil use disjoint conic points. Thus at least $a$ missing points in total are needed and at least one full secant has to be lost.

## 4. One budget for all partners

For a fixed $z$ on $\ell$, each missing point can account for a missing tangent for at most one partner $y$, where its tangent meets $\ell$. Each pair of missing points can account for a lost secant for at most one partner, where their join meets $\ell$. Neither line can equal $\ell$. Consequently, if $d_1,\ldots,d_k$ are the deficits of any subset of the good poles on the line, then
$$
 \begin{aligned}
   d_i+d_j&\ge a+2 &&(i\ne j),\\
   \sum_i (d_i-1)^2 &\ge a\binom k2,\qquad
   \sum_i \binom{d_i-1}2 \ge\binom k2 .
 \end{aligned}                                                    \tag{6}
$$
The first sum counts at most $d_i-1$ tangent losses and $2\binom{d_i-1}2$ missing points on fully lost secants at pole $i$. Charge just one side if both are lost. There is no independence assumption on the partners.

With $1\le d_i\le t$, the last bound implies $k\le1+2\binom{t-1}2$ for $k>0$. Enumerate nondecreasing lists and apply (6) to every prefix. At $t=4$ the maxima of $\sum_i(5-d_i)$ by positive length, up to the last feasible length, are
$$
  (4,5,6,7,8,9,7),\qquad (4,4,6,6,6),\qquad (4,2,3,4)
$$
at $17,19,23$ respectively. At $23,t=3$ there is at most one good pole. These maxima are upper bounds for actual lines. The sum over all occupied isotropic lines is at most $RK$. Each good pole occurs $m_z$ times, contradicting (5). This proves the claimed finite spatial exclusions.


## 5. Two improvements to the horizontal trial

Let $r=1/p$ and use the notation of [horizontal residual §§1–2 and 5](horizontal-residual.md) for the limiting maximum independent density $x$, the maximum indicators $f$ in increasing dimension and their walk $A$. Here $A$ denotes an operator, and $b$ below in $I$ is still the **spatial** deficit. In each horizontal two-space at any base point use its left-translated coordinates. Keep only the marks in the region $u\ne0,\ z\ne0$ of the chart. These are all nonadjacent to the origin by the equation $z=\det(0,u)$ for its neighbors. So add the origin, whether originally marked or not. Add also the projective point at infinity as in [horizontal ovoids §5](horizontal-ovoids.md). The resulting partial ovoid has at most $n-1$ points. Hence there are at most
$$
                     I=n-3=p^2-b-2
$$
marks in the indicated region. No extra point is claimed for a chart retaining its one-step neighbors.

Conditional on two independent step vectors being linearly independent, the endpoint is uniform in this region of their uniform two-space. The conditioning probability tends to one uniformly in the base as dimension increases at fixed prime. The region has $(p^2-1)(p-1)$ points, so with $T=-pA$, $D=T(f-x)$ and trial $x\ge x_0$,
$$
                TD\le I r/((1-r)(1-r^2))-p^2x_0+o(1).
$$
This is the coefficient passed to the scalar test, where the $o(1)$ disappears before varying primes.

Secondly set $C=1/(1-r)$. The actual range $px-C\le D\le px$ has midpoint $px-C/2$. For the fields $P,J$ of horizontal residual, $[PJ]=[(TJ)P]=0$ and $\|TJ\|_*\le r\sqrt{n_J}$, where $n_J=[J^2]\le N_*=r^2(1-x_0-L_0)$. By [horizontal match (24)](horizontal-match.md), $px\le C/2$. Subtract the midpoint before Cauchy. The last absolute cost in horizontal residual (12) can be bounded by
$$
    |[(TJ)D(P+J)]|
       \le \frac C2\frac{r^2(1-x_0+N_*)}2
                   +(C/2-px_0)rN_*.                               \tag{7}
$$
Indeed use $|[(TJ)J]|\le r n_J$ for the midpoint and
$r\sqrt{n_J}\sqrt{U+V+n_J}\le r^2(1-x_0+N_*)/2$ for the centered term. This uses the residual spectrum outside both rank-two projections. It makes no sign assumption on the remaining eigenvalues.

The changes amount to using $I$ as the cap and reducing the constant term of the affine test by
$$
           (C/2-px_0)\big(r^2(1-x_0+N_*)/2-rN_*\big)
$$
since the previous $M$ equals $C-px_0$ in these trials. Both loss coefficients in that test are unchanged by centering. The [exact rational checks](check_horizontal_defects.py) at $x_0=1/(2p)-c/p^3$ have the following strict upper bounds on the **scaled** final excess after completing the two squares.

| $p$ | $b$ | $I$ | $c$ | excess times $p^2$ below |
|---:|---:|---:|---:|---:|
|17|38|249|1/128|$-.00047$|
|19|46|313|1/12|$-.0201$|
|23|56|471|1/12|$-.0264$|
|23|61|466|1/5|$-.0209$|

This is a contradiction at each trial, giving (1).

## 6. Conditional Ramsey application

Assume [horizontal product §1](../horizontal-product.md) with its stated inputs for actual marks. In finite groups of nilpotency class at most two with derived exponent dividing the fixed prime $p$, colour the cells of the table $ABC=1$. At $j$ specified pivots and $q$ colours the condition
$$
                 \text{marked fraction}\ \ge q\,x_0^j
$$
suffices for $\Omega_{p,q}(|G|^3)$ distinct monochromatic four-edge sets on at most seven vertices at some tested pivot. Indeed the largest colour has density at least $x_0^j>(\lambda_p^\infty)^j$. For full tables, taking $\lfloor x_0^{-j}\rfloor$ yields

| $p$ | one | either of two | any of three |
|---:|---:|---:|---:|
|17|34|1,156|39,310|
|19|38|1,445|54,948|
|23|46|2,119|97,557|

At $(2p)^j$ colours this allows any blank fraction up to $1-(1-2c/p^2)^j$. No assertion for growing prime with the group order, other groups or arbitrary Steiner systems follows here. The finite incidence argument, spectral comparison in the dimension limit and conditional application are separate dependencies.


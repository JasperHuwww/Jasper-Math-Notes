# Counting contacts on one numerator component

[PROOF mod LIT and prior local lemmas, provisional hand proof. Independent challenge requested.] The change to [horizontal percent](horizontal-percent.md) is a local intersection bound on each odd numerator component. We keep the original mask interpolation and the Frobenius determinant estimate. The denominator-only case still uses [horizontal parity §§3–5](horizontal-parity.md). The last two sections use [polar pairs](horizontal-polar-pairs.md) and [the finite spectral comparison](horizontal-finite.md). There is no priority claim.

For primes $p\ge10^7$ we obtain the following statements.

* In $\mathrm{PG}(2,p)$ a set $S$ satisfying $0\le p+2-|S|\le .02099p$ and $h=\sum_{L:|L\cap S|\ge3}\binom{|L\cap S|-1}2\le .00024p^2$ has all but at most $2.1h/p$ of its points on one nonsingular rational conic.
* In $\mathrm{PG}(3,p)$ with a nondegenerate alternating pairing, every set of size at least $.98p^2$ has more than $10^{-5}p^3$ unordered distinct perpendicular pairs.
* For the limiting independent fraction of the free horizontal graphs,
$$
          \lambda_p^\infty < \frac1{2p}-\frac{.009998}{p^2},
     \qquad
          \liminf_{p\to\infty}p^2\left(\frac1{2p}-\lambda_p^\infty\right)
                    \ge .01 .                                     \tag{1}
$$
The limit inferior is taken over primes. See §5 for the conditional actual-table consequence.

## 1. Local intersection cost

Work over the algebraic closure. At a common zero of two coprime plane curves $C,Q$ let $a,b\ge1$ be their multiplicities, $I$ their local intersection number. Suppose $k\le b+1$ distinct lines through the point are given, none a component of either curve. Let $c_i$ be the common restriction order on the $i$th line, meaning the minimum of the two orders. Then
$$
                          \sum_i c_i\le 2I.                         \tag{2}
$$
Order the lines with those having $C$-order above $a$ first. There are at most $a$ such directions by the nonzero initial form of $C$. As in [horizontal envelope §3](horizontal-envelope.md), one has
$$
                       I\ge\sum_{i=1}^k(c_i-i+1)_+ .
$$
Indeed the local quotient by $(C,Q)$ maps to the direct sum of the line rings truncated at $c_i$. For line $i$ multiply the equations of the previous $i-1$ lines by successive powers of a linear parameter on line $i$. The images have zero earlier coordinates and orders $i-1,\ldots,c_i-1$ in coordinate $i$ when that list is nonempty. They are linearly independent. The loss is at most
$$
              \sum_{i=1}^k\min(c_i,i-1)
           \le\sum_{i=1}^k\min(a,i-1)\le a(k-1)\le ab\le I
$$
for $k\ge1$. The first inequality uses the ordering for $i>a$. The last is the multiplicity bound on local intersection. This proves (2), also trivial at $k=0$.

## 2. Interpolation after sequential pruning

Write $t_0=p+2-|S|$, $h_0=h$ initially. For the current point set of size $s$ write $t=p+2-s$, $k_L$ for a line size, and $e_x=\sum_{L\ni x}(k_L-2)_+$. Delete **one** point at a time with current $e_x>.197p$ as long as possible. Each deletion reduces $h$ by exactly the current $e_x$, since the line weight drops by $(k_L-2)_+$. Thus with $\rho=h/p^2$ for the final weight,
$$
    \frac{t}{p}\le .02099+\frac{.00024-\rho}{.197}<.02221,\qquad
    s\ge .97779p,\qquad \max e_x\le.197p .                          \tag{3}
$$
The trade against the remaining $\rho$ will be used before taking worst cases.

Use [horizontal parity §2](horizontal-parity.md) on this retained set. On the dual pencil $x^*$ the reduced rational form $H_x=N_x/M_x$ has degree $t$, simple rational zeros exactly at tangents, and pole order $k_L-2$ at each rich join through $x$. Interpolate its square after multiplication by a mask of degree $l=\lceil .070p\rceil$ vanishing at each rich dual point to order $3k_L-5$. There are at most $10h$ conditions and $\binom{l+2}2>10h$. Moreover
$$
                  2l+3t+4\max e_x<p+1.
$$
This is exactly $s-1-l-2e_x>l+2t+2e_x$ at the worst pencil, including those dividing the mask. We get coprime nonzero forms $P,Q$ of degrees $D=r+2t,r$, with $r\le l$, neither containing a selected pencil, and on every such pencil
$$
                    P|_{x^*} M_x^2=Q|_{x^*} N_x^2.                \tag{4}
$$
At a common point of $k\ge3$ pencils, each restriction of $Q$ has order at least $2(k-2)\ge k-1$. Its multiplicity is at least $k-1$, since an initial form of lower degree would vanish in all $k$ directions. At a zero of $Q$ with $k\le2$ this multiplicity condition holds automatically. Thus (2) applies with $C=P$ at all common zeros. On each pencil the total common order is $r-2e_x$ by (4). Bézout and $\sum e_x\le 3h$ give
$$
                  sr\le 6h+2rD .
$$
The case $r=0$ needs no division. Starting from $D\le l+2t$ we get successively $r/p<.00193$, $r/p<.00164$, and then
$$
           r/p\le 6.8\rho\le .001632,\qquad
           D/p<.04606,\qquad (D+r)/p<.0477.                       \tag{5}
$$
In particular
$$
  (9t+6r)/p\le 9\cdot .02099+9(.00024-\rho)/.197+40.8\rho <.2 .   \tag{6}
$$
Here $40.8<9/.197$. Using the worst $t$ and $r$ separately in (6) would lose this inequality.

Let $F$ be the squarefree product of the odd-multiplicity irreducible factors of $PQ$, of degree $f$. Then $f\le D+r$, all its orders on selected pencils are even, and $f>0$. Indeed if $P/Q$ is a square, the sign argument of horizontal parity §2 requires opposite signs on at least $\binom s2-3h-Dr>s^2/4$ pairs, which is impossible. The numerical inequality follows from (3),(5).

## 3. Contacts and the conic

Assume first that some irreducible component $C$ of $P$ has odd multiplicity. Put $d=\deg C$. On each selected pencil the restriction order of $C$ is at most that of $Q$, except at a simple zero of $H_x$ where it may exceed it by at most two. This follows by bounding by the order of $P$ in (4). Every exception is a rational dual point on $C$ incident with **exactly one** selected pencil, since it is a tangent of the retained set. Count these distinct exceptions by $N_C$. Apply (2) to $C,Q$ separately and sum by Bézout. We get
$$
                   (s-2r)d\le 2N_C .                               \tag{7}
$$
Indeed the sum of all the restriction orders is $sd$ and the common orders cost at most $2rd$. For constant $Q$ the same conclusion follows with zero common cost.

If $d\ge3$, (5) gives $2d<p$. Use the Frobenius determinant of [horizontal parity §5](horizontal-parity.md) including the singular-point check of [horizontal percent §2](horizontal-percent.md). Its nonvanishing uses independence of the six quadratic functions as germs, with distinct orders at most $2d<p$ after elimination. It vanishes to order at least five on each smooth rational affine branch. At an affine singular point the four differentiated rows vanish, so the determinant has multiplicity at least four and its local intersection with $C$ is at least eight. The bound including at most $d$ points at infinity gives
$$
        2N_C \le 2d(2p+10d-10)/5+2d
                          \le (.8p+4d)d.
$$
But $s-2r>.8p+4D$ by (6), contradicting (7).

For $d=1,2$ discard all intersections with other components of $F$, at most $d(f-d)$. At every remaining exception the selected pencil has even intersection order with $C$ by parity. A line cannot do this, since it does not coincide with any selected pencil and $s-2r>2f$. For $d=2$ these are tangencies, at least
$$
                      s-2r-2(f-2)>.87p .
$$
The conic is rational since otherwise its Frobenius conjugate has more than four common points with it. Its dual is nonsingular and contains the corresponding distinct retained points.

Suppose instead all numerator multiplicities are even. Then $0<f\le r$. For distinct smooth rational contacts on $F$, [horizontal parity (6)](horizontal-parity.md) gives
$$
                  2N\ge (s-7f-3\sqrt{2h}-2D)f
                            >(.8p+4f)f.
$$
The inequality uses $\sqrt{2h}<.022p$ and $.97779-11(.001632)-3(.022)-2(.04606)>.8$. The determinant bound just used covers all components of degree at least three. A linear component has no smooth contact by parity. By summing the component bounds a conic component has more than $.8p$ smooth rational contacts, again giving a rational conic with that many retained points on its dual. This treats the possibility of odd factors only in $Q$.

In either case any retained point off the resulting conic is on more than $.8p-(p+3)/2>.197p$ secants between retained conic points. In fact an off-conic point lies on at most two tangents and therefore on at most $(p+3)/2$ lines meeting a nonsingular rational conic. Each such secant with two retained points contributes to $e_x$ at the outside point, contradicting (3). Thus **every retained point** is on the conic. Each original point outside it lies on at least $.97779p-(p+3)/2$ secants between retained points. The weight $\binom{k_L-1}2$ pays for all $k_L-2$ off-conic incidences on such a line. As $2.1(.97779p-(p+3)/2)>p$, at most $2.1h_0/p$ original points are off the conic.

## 4. Spatial supersaturation

Use [horizontal polar pairs §§2–4](horizontal-polar-pairs.md) with $n=\lceil .98 p^2\rceil$ after taking a subset. Suppose the perpendicular pair count is $B\le10^{-5}p^3$. For $R=1/p$ the total spatial line weight divided by $p^4$ is at most
$$
 (1+R^2)(1+R+R^2)/2+R(1+R)(1+R^2)/2
             +(1+R)10^{-5}-.98+(.98+R^2)^2/2<.000211.
$$
This is (3) there, counting at most one occupied member per nonfixed polar pair and charging double occupations to perpendicular pairs. Thus $\mathbb E h_z<.000211p^2$ in a uniform polar plane $z^\perp$. The number of section points has mean between $.98p$ and $.98p+1$ and variance at most $p$. For the lower bound on the mean, the rounding increment in $n$ is at least $.02$ since $p$ is coprime to ten, exceeding $n/((p+1)(p^2+1))$.

The probabilities that the size differs from its mean by more than $.000989p$, or that $h_z>.00024p^2$, are respectively less than $.103$ and $.88$. The first cutoff ensures the size is at most $p+2$ with deficit at most $.02099p$. As in polar pairs §3, the proportion of poles lying in the set or having more than $.1p$ perpendicular pairs joined through them is at most $.000001+.0001$. Thus more than $.016p^3$ outside poles give planes where the preceding proof retains at least $.97779p$ points on a conic. The pole lies on that conic or there would be more than $.97779p-(p+3)/2>.1p$ such pairs.

Record the pole, a retained chosen point, and their joining line. There are more than $.015p^4$ records with at most $n(p+1)$ keys of chosen point and line. As in polar pairs §4 there are more than $.00022p^5$ ordered pairs of distinct poles with a common key, each counted once. The matched pencils of [horizontal ovoids §4](horizontal-ovoids.md) give more than
$$
                   p/4-5\sqrt p/4-4-2(.02221p+1)>.20p
$$
common occupied secant parameters for each pole pair, using the bound there before rounding. Each directed occupied polar line pair occurs at most $(p+1)^2$ times. Thus
$$
        .00022p^5\cdot .20p < 2B(p+1)^3
                               \le .00002p^3(p+1)^3 ,
$$
a contradiction. This proves the claimed spatial estimate.

In the free horizontal graph of dimension $m\ge2$ the same plane averaging as in polar pairs §5 gives for any binary mark of density $x$ and nonloop induced edge fraction $\nu$,
$$
                   \nu\ge\frac{.00098}{p^2-1}(px-.98)_+.           \tag{8}
$$
For $s$ marked points in dimension two, the edge lower bound $.00049p(s-.98p^2)_+$ follows up to $s\le(1+10^{-5})p^2$ by the spatial estimate, and thereafter from $(p+1)(s-p^2)$ by the line partitions. Average this over the two-space cosets. This is a direct finite count at the plane scale.

## 5. Spectral transfer and the conditional palette

Return to $r=1/p$ as in [horizontal finite](horizontal-finite.md). Put
$$
          c=.009998,\qquad b_*=r/2-cr^2,\qquad
          b_0=r/2-.004998r^2 .
$$
We claim the finite alternative of that note holds with $b_*$ in place of its original threshold. In its §3 the cap on marked size in a two-dimensional coset becomes $.98p^2+e$ by §4 above, removing one endpoint per conflict. Hence the geometric coefficients $.49p+1.01$ in (4),(7) become $.48p+1.01$, since
$$
     .98(1+r-r^2)/((1-r)(1-r^2))+c<1.01.
$$
This has no effect on the centering coefficient in §5 of that note. Its (5),(8) remain valid since
$$
       .5+c(1+r^2)/(1-r)+2r^{44}<.51,\qquad .51+c+2r<.52.
$$
In particular the absorbing slack $.99r^2$ in its §4 is unchanged. For the coefficient of $[fJ']$ use the same sharpening as [horizontal row weights §5](horizontal-row-weights.md),
$$
     .49<C(U+aV)\le (.5+cr+2r^2+.52r)/(1-r)<.500001 .
$$
This leaves the negative term $-.49\Delta$ unchanged and replaces $1.02c$ by $1.000002c$. The $[J^2 TD]$ bound becomes $.24r+.50r\Delta+r^2$ by the new (7). Thus under the two smallness assumptions and density at least $b_*$ the final contradiction reads
$$
    0\le(1.000002c-.01)r+9r^2-.48\Delta+2r\sqrt{\Delta}
                          \le(1.000002c-.01+12r)r<0 .              \tag{9}
$$
This proves the finite alternative in dimension at least 48. The finite recursion of horizontal row weights §5 with $b_*$ in place of $b$ gives a fixed $M$ with $\alpha(H_M)/|H_M|< b_*$. Restriction to this graph gives the first inequality in (1). For the limit inferior one may take any fixed $0<c<.01$ and let $p$ grow. In (9) replace $1.000002$ by $1+O(r)$ using the displayed upper bound on $C(U+aV)$ and leave all other errors unchanged. Equivalently use [horizontal parity §8](horizontal-parity.md) with $\gamma=.02$.

For $1\le j\le3$ take $\theta=r^{48}/4$ and $K=B(M,\theta)$ with the flat bound of horizontal row weights §4. In dimensions $m\ge K$, the nonloop common-row walk with $j$ centres, mark density $x$ and edge product mean $\nu_j$, satisfies
$$
     \nu_j \ge
        \frac{2 b_*^{j-1}}{j^3(p^K-1)}
                    (x-b_0^j+.0012r^4)_+ .                         \tag{10}
$$
Indeed $b_0^j-b_*^j\ge.005r^2(.49r)^2$ exceeds $\theta+.0012r^4$. This is an auxiliary graph estimate, separate from the following consequence.

Assuming [horizontal product §1](../horizontal-product.md) with its analytic inputs, on the full tripartite table $ABC=1$ of a finite group of class at most two with derived exponent dividing the fixed prime $p$, for $j=1,2,3$ specified pivots we get $\Omega_p(|G|^3)$ distinct monochromatic four-sets on at most seven points at some specified pivot with
$$
     \left\lfloor(2p)^j(1+.019996j/p)\right\rfloor
      \quad\text{colours}.
$$
These are respectively $2p$, $4p^2+\lfloor .159968p\rfloor$ and $8p^3+\lfloor .479904p^2\rfloor$. Indeed $(1+.019996j/p)(1-.019996/p)^j<1$. At $(2p)^j$ colours one can instead allow a blank fraction up to $1-(1-.019996/p)^j$ by the strict inequality in (1). This uses only the single-centre threshold and the separate product transfer. No absolute count constant uniform in growing $p$, quantitative four-position restriction ratio, or improvement for arbitrary Steiner systems follows.

## 6. Check scope

[Exact tests](check_horizontal_components.py) cover 34,400 multiplicity triples and 14,202 lists of common orders for the loss budget in (2), and the pruning, cancellation, conic, spatial, spectral and palette inequalities at their adverse endpoints. The slack in (6) divided by $p$ in unscaled variables is greater than $.000125$. The negative of the last coefficient in (9) is at least $.000000780004$. These tests do not certify interpolation, geometric or spectral inputs. The local quotient and component arguments above are hand proofs pending independent review.

# Even pencil contacts and a positive proportional deficiency

[PROOF mod LIT, provisional hand proof. Independent challenge requested.] The only part needed from [horizontal envelope](horizontal-envelope.md) is the simultaneous rational interpolation in §2, here at a larger scale. The residue result, direction sets and the Voloch arc bound from that note are unnecessary. The spatial application uses the projection identity and the matched conics of [horizontal ovoids §§2–4](horizontal-ovoids.md), based on the [global gap source](https://itsdavis.com/solved-conjectures/results/tallini-partial-ovoids/global-gap/). No novelty claim. The rational point argument below is the classical Frobenius determinant method with conics, compare [Stöhr and Voloch](https://doi.org/10.1112/plms/s3-52.1.1). We give the argument in the small-degree range used here.

## 1. Statements

Put $\sigma=10^{-3}$. For a prime $p\ge10^7$ and $S\subset {\rm PG}(2,p)$ assume
$$
     |S|=p+2-t,\quad 0\le t\le\sigma p,\qquad
     h=\sum_{L:\,k_L\ge3}\binom{k_L-1}2\le\sigma^2 p^2,
                    \quad k_L=|S\cap L|.
$$
Then a nonsingular conic over $\mathbb F_p$ contains all but at most $2.01 h/p$ points of $S$. The same proof gives $p-o(p)$ points when $t=o(p)$ and $h=o(p^2)$. In particular this is a stability statement for nearly full sets with few collinearities. It does not cover arcs of arbitrary fixed positive relative size.

For the largest partial ovoid size $\mu(p)$ in $W(3,p)$ we obtain
$$
                   \mu(p)<p^2+1-.0009p^2 \qquad(p\ge10^7).          \tag{1}
$$
This is restricted to primes. Over prime powers our small-degree arguments would require control relative to the characteristic.

## 2. Passing to the parity of the factor multiplicities

For $a\in S$ put $e_a=\sum_{L\ni a}(k_L-2)_+$. Delete points with $e_a>p/20$. Since $\sum e_a\le3h$ this deletes at most $60\sigma^2p$ points. Reset $S,s=|S|,t,h$ to the retained set and its parameters. Then
$$
      s\ge .99894p,\qquad t\le .00106p,\quad
      h\le 10^{-6}p^2,\quad e_a\le p/20 .
$$
We review the passage to the rational envelope so its numerical range is explicit. With vector representatives fixed, the rational form on the dual line $a^*$ is
$$
 H_a(a\times X)=
 \frac{\det(a,X,X^{[p]})}{\prod_{u\in S\setminus\{a\}}\det(a,X,u)}
                   =N_a/M_a.
$$
Here $X^{[p]}$ denotes polynomial coordinate powers. The reduced forms have degrees $t+e_a,e_a$, and all their roots are rational. Indeed the original numerator on the pencil is a scalar times $YZ^p-ZY^p$. It has a simple zero at each rational direction. Each rich join contributes a pole of order $k_L-2$ and each tangent a simple zero. At an ordinary join $ab$ the form is finite and nonzero. Expanding at $X=b+\epsilon c$ gives
$$
 H_a(a\times b)=1/\!\!\prod_{u\notin\{a,b\}}\det(a,b,u),
 \qquad H_b(a\times b)=-H_a(a\times b).
$$
For the sign one must use a common vector representative. The exponent in the sign is $s-2+t=p$.

Take a homogeneous mask of degree $l=\lceil 5\sigma p\rceil$ vanishing at every rich dual point to order $3k_L-5$. There are at most $10h$ conditions, fewer than $\binom{l+2}2$. Multiply the $H_a^2$ by the mask and interpolate as in [horizontal envelope §2](horizontal-envelope.md). The prescriptions agree at ordinary intersections. At a $k$-fold intersection the cleared forms vanish to order at least $k-1$, so adding lines one at a time works with the full intersection multiplicity. Indeed a polynomial already correct on $j$ lines there has no nonzero Taylor term of degree below $j$ since that term would vanish in $j$ distinct directions. Thus the difference on a new line is divisible by the restrictions of the product of all previous line equations, and one can extend the binary quotient and correct by the product.

Reduce the interpolant divided by the mask to coprime forms $P/Q$ over the algebraic closure, of degrees $D=r+2t,r$, with $r\le l$. The interpolant is nonzero since at most $l$ lines divide the mask. On every pencil we have
$$
                         P M_a^2=Q N_a^2.                           \tag{2}
$$
For lines dividing the mask use the $s-1-l-2e_a$ or more ordinary intersections with other lines not dividing the mask. This lower bound exceeds $D+2e_a$, so the binary identity holds there as well. In particular no pencil divides $P$ or $Q$.

Take $F$ to be the product of the irreducible factors of $PQ$ with odd multiplicity, once each, and put $f=\deg F$. We have
$$
                D\le .007121p,\qquad f\le .012121p .
$$
On every pencil **all orders of the restriction of $F$ are even**, by (2). Moreover $f>0$. Otherwise $P/Q$ is the square of a homogeneous rational form $J$ of degree $t$. On each line $H_a=\epsilon_a J|_{a^*}$ with a single sign $\epsilon_a$. All ordinary joins outside the common zeros of $P,Q$ require opposite signs. At most $3h$ pairs are on rich lines, and at most $Dr$ ordinary pairs are common zeros by Bézout. Hence more than $s^2/4$ pairs require opposite signs, impossible.

## 3. Bounding multiple and singular contacts

Work throughout over the algebraic closure. At a point $v$ of $F$ put $m_v=\operatorname{mult}_v F$ and let $k_v$ count selected pencils through it. For singular points
$$
        \sum m_v(m_v-1)\le f(f-1)
$$
by intersecting with a generic first polar. This polar can be chosen coprime to $F$ since the form is squarefree and $f<p$. Hence $\sum m_v\le f^2$, $\sum m_v^2\le2 f^2$ on the singular locus. With $k_v\ge3$ each such $v$ corresponds to a rich line, so $\sum_{k_v\ge3}k_v^2\le9h$. The ordinary multiplicities at singular points, counted once for each incident pencil, therefore satisfy
$$
             \sum_{v\ {\rm singular}} k_v m_v
                          \le 2f^2+3\sqrt{2h}\,f .                  \tag{3}
$$

We also need a bound on excess orders along exceptional directions. For any nonlinear irreducible component $C$ of degree $d$, consider the intersection orders $w_{v,a}$ of $C$ with pencils through its points. We charge only orders above the multiplicity $m_v(C)$ at the point, namely
$$
           \sum_{v,a:\ w_{v,a}>m_v(C)}(w_{v,a}-2)_+\le 4d^2.        \tag{4}
$$
Choose an affine chart over the algebraic closure including all the finitely many intersections of $C$ with the selected lines. Write $G$ for its affine equation. Use
$$
      T=G_{xx}G_y^2-2G_{xy}G_xG_y+G_{yy}G_x^2,\qquad
                          \deg T\le3d-4.
$$
Under invertible affine changes this expression changes by a nonzero constant and substitution, by the chain rule. It does not vanish identically on $C$. At a smooth point write the curve as a formal graph $y=u(x)$ with horizontal tangent and origin there. Then $T|_C=-G_y^3 u''(x)$, and the order of $u$ lies between two and $d<p$ by the intersection with its tangent. Thus the leading term of $u''$ is nonzero. On any line with restriction order $w$ for $G$, the restriction of $T$ has order at least $w-2$ when $w\ge2$, by taking this line as the $x$-axis and differentiating the restriction of $G$.

At a fixed point of multiplicity $m$ on $C$, at most $m$ directions have order greater than $m$. For the $j\le m$ such directions the sum at this point is at most the local intersection number of $G,T$ plus $\binom j2$. To see this, on line $i$ truncate at order $(w_{v,i}-2)_+$. Both $G,T$ vanish in the truncated ring. The image of the local quotient by $(G,T)$ in their direct sum has dimension at least $\sum_i(w_{v,i}-2-(i-1))_+$. Multiply by the previous $i-1$ line equations and use successive powers of a linear parameter on line $i$, as in [horizontal envelope §3](horizontal-envelope.md). Sum by Bézout and use $\sum m(m-1)\le d(d-1)$ for $C$. This proves (4). For linear components there is no exceptional direction among the selected lines, since none is a component.

Consequently the sum over singular points of the total intersection orders of $F$, together with the excess over two at smooth contacts, is at most
$$
                          7f^2+3\sqrt{2h}\,f.                        \tag{5}
$$
Start with (3), then at singular points add at most one per exceptional direction of each component plus the costs in (4), since $w-m\le1+(w-2)_+$ for $m\ge1$. There are at most $\sum m_v\le f^2$ such directions with component multiplicity counted. At smooth contacts the excess is included in (4). Finally $\sum 4d^2\le4f^2$.

## 4. A lower bound on rational contacts

Each smooth intersection of $F$ with a selected pencil has even order, hence is a tangency. There is only one possible pencil at that point. Each nonrational smooth intersection lies on both $P,Q$, since (2) holds there with $N_a,M_a$ nonvanishing. On an irreducible component of $F$ of degree $d$ there are at most $dD$ such points by intersecting with whichever of $P,Q$ does not contain this component. Summing and using (5), the number $N$ of distinct smooth rational contacts satisfies
$$
     2N\ge sf-7 f^2-3\sqrt{2h}\,f-2fD > .89\,p f.                   \tag{6}
$$
Indeed $.99894-7\cdot .012121-3\sqrt2\cdot .001-2\cdot .007121>.89$. We subtracted only the baseline two for each nonrational contact after charging all excess in (5).

## 5. Upper bound on components of degree at least three

Let $C$ be an arbitrary geometric irreducible component of degree $d\ge3$. Then $2d<p$. Work in the original rational affine chart with equation $G(x,y)=0$. Let
$$
  V=(1,x,y,x^2,xy,y^2),\qquad \partial=G_y\partial_x-G_x\partial_y .
$$
The determinant $J$ with rows $V^{[p]},V,\partial V,\ldots,\partial^4 V$ is nonzero on the curve as a rational function. To check this, first the rows $\partial^i V$, $0\le i\le5$, are independent over its function field. At any smooth affine point, the six quadratics in $V$ are linearly independent as formal germs over the constant field, since no nonzero polynomial of degree at most two contains $C$. Every nonzero linear combination has order at most $2d$ by Bézout. Choose a constant basis with distinct leading orders by elimination. In a local parameter $\partial$ is a unit times ordinary differentiation. The ordinary Wronskian has leading coefficient equal up to nonzero factors to the Vandermonde of the six orders, nonzero since they are distinct in $[0,p-1]$. Passing to $\partial$ is triangular with unit diagonal factors. This proves independence. If $J$ vanished on $C$, express $V^{[p]}$ in the first five rows of this independent system. Differentiating kills $V^{[p]}$ and forces the top coefficient to vanish by independence. Repeating forces all coefficients to vanish, impossible.

At each smooth rational affine point with parameter $u$, the first row is constant modulo $u^p$ and agrees to that precision with $V(0)$. Taylor expansion about $u$ expresses $V(0)$ modulo $u^5$ in the ordinary derivative rows of orders zero to four, hence in the $\partial$ rows. Explicitly apply $\sum_{i=0}^4 (-u)^i(d/du)^i/i!$ to each entry of $V$ modulo $u^5$. Thus $J$ vanishes there to order at least five. Its degree is at most $2p+10+10(d-2)$ since $\partial$ increases total degree by at most $d-2$. Bézout and at most $d$ points at infinity give an upper bound on the number of smooth rational points of $C$ of
$$
           \frac{d(2p+10d-10)}5+d < .425\, p d .                  \tag{7}
$$
This argument does not require the individual component to be defined over the ground field. The first row uses the original rational coordinates, independently of the chart used for (4).

## 6. Extracting a conic

A linear component cannot carry a smooth contact, since it is not itself a selected pencil and its intersections are transverse at smooth points. By (6), (7) and summing degrees, some irreducible component of degree two carries at least $.89p$ distinct smooth rational contacts. It is a nonsingular conic defined over $\mathbb F_p$, since otherwise the Frobenius conjugate is different and intersects it in at most four points. Its contact pencils are distinct because a line tangent at a point of a nonsingular conic meets it nowhere else. The dual conic therefore contains at least $.89p$ retained points of $S$. An off-conic point is on at least $.89p-(p+3)/2$ secants between these points, since at most $(p+3)/2$ lines from it meet the whole conic. Each such line contributes at least one to its $e_a$. This rules out every off-conic point of the retained set by $e_a\le p/20$. Thus at least $.99894p$ original points are on the conic. Each original point outside it is on at least $.99894p-(p+3)/2$ joins of retained conic points. On any such line with $k$ original points the weight is $\binom{k-1}2\ge k-2$, covering all off-conic incidences there. The number of original points off the conic is therefore at most $h/(.99894p-(p+3)/2)\le 2.01 h/p$. This proves the claimed finite planar bound in the original notation. If $t=o(p),h=o(p^2)$ start instead with any $\sigma=o(1)$ dominating $1/p,t/p,\sqrt h/p$. The losses in (6) are then $o(pf)$, giving $p-o(p)$ points on one conic.

In particular a point of $S$ that was on no rich line lies on the resulting conic. Otherwise the lines from it to the retained conic points would all be distinct. From an off-conic point there are at most two tangents (use the dual conic), so at most $(p+3)/2$ lines to the whole conic. This is too few.

## 7. From sections to (1)

Suppose a partial ovoid $O$ has $n=p^2+1-b$ points and $b\le.0009p^2$. For outside poles use the notation and identities of [horizontal pencils §2](horizontal-pencils.md). Thus $D_z=p+1-m_z$ with $m_z=|O\cap z^\perp|$. The first two sums of $D_z$ are $S_1=(p+1)^2b$ and $S_2=(p+1)b(2p+b)$. Put $B=b/p^2$. With $p^3+p+b$ outside poles,
$$
  S_2\le .811\cdot10^{-6}p^5,\qquad
  \sum_z (D_z-Bp)^2\le .00181p^4.
$$
For the second inequality the expansion is $2Bp^4+2Bp^3-3B^2p^4-B^2p^3+B^3p^4$. Thus at most $.0181p^3$ poles have $D_z>.001p$. As in [horizontal ovoids §3](horizontal-ovoids.md),
$$
      (1-16B)H\le55S_2,\qquad H=\sum_z h_z\le56S_2.
$$
The proof of that inequality up to $H\le56S_2$ only needs the displayed smallness of $B$ and the ordinary-secant inequality. In particular at most $.00455p^3$ poles have $h_z>.01p^2$.

For $D_z\le.001p,\ h_z\le.01p^2$, the ordinary secants in the polar plane alone number at least $\binom{m_z}2-3h_z>.469p^2$. By [horizontal pencils (2)](horizontal-pencils.md) the number of such poles with $h_z>10^{-6}p^2$ is at most
$$
        \frac{p^2 S_2}{2\cdot .469 p^2\cdot 10^{-6}p^2}
                      <.865p^3 .
$$
Therefore at least $.1p^3$ outside poles have both $D_z\le\sigma p$ and $h_z\le\sigma^2 p^2$. Each augmented section $S_z=\{z\}\cup (O\cap z^\perp)$ has exactly these $t,h$, respectively, since the pole is on no rich line. By §6 there is a conic containing $z$ and at least $.89p-1$ chosen points. Counting the joins to them yields more than $n(p+1)$ incidences of poles with isotropic lines meeting $O$, so two poles use the same line. By the matched-pencil argument of [horizontal ovoids §4](horizontal-ovoids.md), at least $p/4-5\sqrt p/4-4$ finite parameters give simultaneous secants. This exceeds $2(.11p+1)$, the total possible missing points of the two conics. The surviving pair yields distinct perpendicular chosen points, a contradiction. This proves (1).

## 8. Transfer with a constant plane loss

For the free horizontal graph of [horizontal product §1](../horizontal-product.md), write $x=\lambda_p^\infty$. This is the limiting maximum independent fraction, with dimension tending to infinity first at each fixed prime. We get
$$
 \boxed{\quad \liminf_{p\to\infty}p^2\big(1/(2p)-x\big)\ge .00045,
 \qquad x<\frac1{2p}-\frac{.00044}{p^2}\quad(p\ge10^7).\quad}       \tag{8}
$$

To see the asymptotic transfer in general, suppose the two-dimensional chart has at most $(1-\gamma)p^2$ independent points, with $0<\gamma<1/2$ fixed. For (1) use $\gamma=.0009$ after adjoining the point at infinity. Set $r=1/p$ and use the notation of [horizontal ovoids §§5–6](horizontal-ovoids.md) and [horizontal residual §§1–3](horizontal-residual.md). The uniform shell estimate in the dimension limit is
$$
     (1-r^2)((1-r)A^2 f+r Af)\le (1-\gamma)r .
$$
Here $f$ again denotes the mark. On sequences with $y=px-1/2\ge-r$, we have $y=O(r)$, $\delta=B-U=O(r)$ and $V+\mathcal S=O(\delta)$ as before by horizontal match and joint. Hence
$$
    TD=p^2(A^2 f-x)\le(1/2-\gamma)/r+O(1),\quad
    [J^2 TD]\le (1/4-\gamma/2)r+O(r^2).
$$
Indeed $n_J\le r^2(1-x-U-V)\le r^2/2+O(r^3)$. In horizontal residual (3) the left side is at least $r/4-O(r^2)$, the last cost is $O(r^2)$, and (4) there costs at most $-y-\delta/2+O(r^2+r\sqrt\delta)$ using $V\ge0$. This gives $y+\delta/2\le-\gamma r/2+O(r^{3/2})$. Sequences below the cutoff already have a larger gap.

For the explicit version set $r\le10^{-7}$, $c=.00044$ and $x_0=r/2-c r^2$. Assume $x\ge x_0$. Here are details of the comparison using the notation of [horizontal residual §5](horizontal-residual.md). We have
$$
    L_0=.5-.5r-c(1+r^2)Cr,\qquad
    .5\le B\le .5+c r+1.01r^2.
$$
The numerator of $B$ less half the denominator is $c r(1-r^2)+r^2(C/2+1/2)-e/2$ with $0\le e=x_0Cr^2/(1-px_0)\le1.03r^3$. Thus $L_0\ge.494$, $x_0\le x_1\le.506r$, $E\le.511,\eta>0$, $m\le.511r$, $t_*\le1.2r^2$, $N\le.506r^2$, and $M\le.511$.

Use the actual product in horizontal residual (4). Since its coefficient lies in $[.494,.51]$ and $j\le 2cr+1.01r^2-\Delta-.99V$, this term is at most
$$
             1.02c r+.516r^2-.494\Delta-.489V .
$$
By [horizontal ovoids (8)](horizontal-ovoids.md) the penultimate coefficient of (12) in horizontal residual may be replaced by
$$
        \frac{1-\gamma}{r(1-r)(1-r^2)}-\frac1{2r}+c
                \le\frac{.5-\gamma}r+1.01 .
$$
It is positive. Multiply by $r^2(1-x_0-U-V)\le r^2(.5+\Delta)$ to get at most $(.25-\gamma/2)r+.505r^2+.001\Delta$. As in [horizontal pencils §5](horizontal-pencils.md), the last cost is at most $.256r^2$ and the remaining costs at most $.001r^2+.003V+.72r\sqrt{\mathcal S}+.19r\sqrt V$. The lower bound is $\mathcal L\ge r/4-.013r^2-.011\Delta-.011V$, and $.9\mathcal S\le.46\Delta$. Thus necessarily
$$
       0\le (1.02c-\gamma/2)r+
       (.516+.505+.256+.001+.013+.72^2/3.6+.19^2/1.8)r^2
       <-.0000012r+1.46r^2<0 .
$$
This proves (8). No inverse theorem is used in this graph comparison.

## 9. Conditional group-table consequence

Assume separately the actual-mark transfer of [horizontal product §1](../horizontal-product.md), including the [three-direction inverse theorem input](https://arxiv.org/pdf/2612.23315v2#page=2). For $j=1,2,3$ specified pivots and any fixed prime $p\ge10^7$ the full-table palette can be
$$
               \left\lfloor (2p)^j (1+.00088 j/p)\right\rfloor .
$$
For instance **$8p^3+\lfloor.02112p^2\rfloor$ colours** suffice with three available pivots. Alternatively keep $(2p)^j$ colours and allow arbitrary deletion of up to a fraction $1-(1-.00088/p)^j$ of all cells. At sufficiently large fixed primes $.00088$ may be replaced by any positive constant below $.0009$. Indeed the allowed full palette is strictly below $x^{-j}$ for positive $x$, and the retained density in the alternative is strictly greater than $(2p)^j x^j$. The zero case is immediate.

These guarantees concern finite groups of nilpotency class at most two with derived subgroup of exponent dividing $p$, in the table $ABC=1$. They give $\Omega_p(|G|^3)$ distinct monochromatic four-sets of triples on at most seven points at some tested pivot for sufficiently large tables. The stronger explicit estimate does not change [horizontal pencils (8)](horizontal-pencils.md) below $10^7$. It does not settle the horizontal limit at any one fixed prime or extend the class of hosts.

## 10. Verification scope

The [parity checker](check_horizontal_parity.py) verifies the stated rational margins, six instances of the scalar trial with the original residual program, 238 monomial curve examples with 5,716 nonzero smooth rational parameters for the determinant, and 35,358 affine-normalized root sets for the separate simple-residue obstruction in horizontal envelope §4. The [mask checker](check_envelope_masks.py) tests coefficient-level interpolation across multiple intersections on 36 small systems, with 3,846 binary coefficient constraints and 32 identically zero restrictions. It includes both triple and fivefold concurrence. These comparisons do not verify a general algebraic geometry statement or the spectral inputs.

The [stronger final estimates](horizontal-percent.md) use a second counting inequality and a bound on the reduced denominator degree. The [polar pairs proof](horizontal-polar-pairs.md) then deals with sets containing perpendicular pairs. Neither strengthening requires the higher residue analysis of horizontal envelope §§4–9.

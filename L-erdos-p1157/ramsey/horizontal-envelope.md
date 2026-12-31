# Rational envelopes for nearly full sections over prime fields

[PROOF mod LIT, provisional hand proof. Priority independent challenge.] This continues [horizontal pencils §§1–4](horizontal-pencils.md). It uses the two lists of ordinary secants and the matched conic argument from [horizontal ovoids §§2–4](horizontal-ovoids.md), based on the [global gap source](https://itsdavis.com/solved-conjectures/results/tallini-partial-ovoids/global-gap/). The [history](https://itsdavis.com/solved-conjectures/history/) also mentions a $2q^{3/2}/9$ result. We do not use that assertion. The present step concerns **prime** orders. There is no priority claim.

## 1. Statement

For a set $S$ of $p+2-t$ points of the projective plane over $\mathbb F_p$, $p$ an odd prime, put $k_L=|S\cap L|$ and
$$
      h=\sum_{L:k_L\ge3}\binom{k_L-1}2,\qquad
      e_a=\sum_{L\ni a}(k_L-2)_+\quad(a\in S).
$$
Call lines with $k_L\ge3$ rich. In particular $\sum e_a\le3h$. We prove the following dichotomy as $p\to\infty$ through primes. Assume
$$
              0\le t=O(p^{2/3}),\qquad h=O(p^{4/3}).
$$
Delete the points with $e_a>p/20$, at most $60h/p$ of them. Either the remainder is an arc, or
$$
                       2ht\ \ge\ (1-o(1))p^2.                       \tag{1}
$$
In the second case the remaining rich lines, viewed in the dual plane, lie on a curve of bounded positive degree $d$ with $dp^2\le 2ht+o(p^2)$. In particular if $2ht/p^2$ stays below two by a fixed amount, the nonarc alternative requires concurrent rich lines.

This gives, for any partial ovoid $O$ in $W(3,p)$, and for the limiting independent fraction of the free horizontal graph respectively,
$$
 \liminf_{p\to\infty}\frac{p^2+1-|O|}{p^{5/3}}\ge 1,
 \qquad
 \liminf_{p\to\infty}p^{7/3}\left(\frac1{2p}-\lambda_p^\infty\right)
                    \ge 1/2 .                                      \tag{2}
$$
The second assertion takes dimension to infinity at each fixed prime first. It uses no box norm theorem.

## 2. Interpolation after clearing the local poles

For §§2–5 reset notation to the remaining set, writing $s=p+2-t$. Its $h$ cannot increase, its $t$ increases by $O(p^{1/3})$, and all $e_a\le p/20$. We work over the algebraic closure, using the original rational point representatives. Use $a^*$ for the dual line parametrizing joins through $a$. On the quotient by $a$ the form
$$
        H_a(a\times X)=
        \frac{\det(a,X,X^{[p]})}{\prod_{u\in S\setminus\{a\}}\det(a,X,u)}
           =N_a/M_a
$$
has reduced numerator and denominator of degrees $t+e_a,e_a$. The notation $X^{[p]}$ means the polynomial coordinate powers. The numerator before reduction vanishes once in every rational direction. The reduced poles at rich joins have orders $k_L-2$. At ordinary joins the squares of the two forms agree in a common vector representative. See [horizontal pencils §1](horizontal-pencils.md) for all these elementary facts.

Choose a nonzero homogeneous mask $R$ in the dual plane of degree $l=O(1+\sqrt h)$, vanishing to order at least $3k-5$ at every rich dual point of multiplicity $k=k_L$. Indeed the number of linear conditions at such a point is at most $\binom{3k-4}2\le10\binom{k-1}2$. Take $\binom{l+2}2>10h$. On each $a^*$ prescribe the binary polynomial
$$
                           R|_{a^*} H_a^2
$$
of degree $l+2t$, including the zero polynomial when the line divides $R$. At a rich point this vanishes to order at least $3k-5-2(k-2)=k-1$.

These prescriptions interpolate to a single homogeneous polynomial $F$ of degree $l+2t$. Add the lines successively. On the new line the difference from the current polynomial vanishes at each ordinary intersection with an earlier line. At a rich point with $j$ earlier lines through it, $j\le k-1$, the current polynomial vanishes to order at least $j$ there. Indeed any Taylor term of lowest degree below $j$ would vanish on $j$ distinct directions and hence be zero. Thus the difference on the new line is divisible by the product of all previous line equations restricted to it, including multiplicities. If there are more factors than the degree the difference is zero. Otherwise lift the binary quotient to the plane and correct by the product of the earlier equations times this lift. This proves interpolation even at multiple intersections.

Since $l=o(p)$, some restriction of $R$ is nonzero and so is $F$. Reduce $F/R=P/Q$ to coprime forms, writing
$$
          \deg Q=r\le l,\qquad \deg P=D=r+2t.
$$
We have on **every** $a^*$
$$
                       P M_a^2=Q N_a^2.                             \tag{3}
$$
This follows immediately if $a^*$ does not divide the mask. For any other $a^*$ there are at least $s-1-l-2e_a$ ordinary joins to such lines, all distinct. Indeed a rich line through $a$ removes $k-1\le 2(k-2)$ partners. At those joins (3) follows by agreement of the squares and the nonvanishing of the reduced denominators. Their number exceeds $D+2e_a$ for large $p$, proving the binary identity. In particular neither $P$ nor $Q$ contains a pencil $a^*$ as a component, as otherwise both would.

## 3. Cancellation bound

Write $P_a,Q_a$ for the restrictions. By (3) these are $N_a^2,M_a^2$ respectively times a common form of degree $r-2e_a$. If $r=0$ the set is an arc. Assume $r>0$. We claim
$$
                     sr=2\sum_a e_a+O(rD).                          \tag{4}
$$
Here and below we use the elementary plane Bézout theorem over the algebraic closure, with local intersection number at least the product of multiplicities.

For detail, fix a common zero $v$ of $P,Q$, of multiplicities $\alpha,\beta$, with $k$ of our lines $a^*$ passing through it. If $k\ge3$, (3) gives $\operatorname{ord}_v Q_a\ge 2(k-2)$ on all $k$ lines. Thus $\beta\ge k-1$ by the same lowest-term argument, since $2(k-2)\ge k-1$. In all cases $k\le2\beta$ when $k>0$. On all but at most $\alpha$ lines the order of $P_a$ is $\alpha$. Thus the total common order on these ordinary directions is at most $2\alpha\beta$.

On the remaining $j\le\min(k,\alpha)$ exceptional directions let $c_i$ denote the common order, the minimum of the two restriction orders. The local intersection number $I_v(P,Q)$ is at least $\sum_i c_i-\binom j2$. Indeed the local quotient by $(P,Q)$ maps to the direct sum of the truncated line rings modulo the parameters to orders $c_i$. Its image has dimension at least $\sum_i(c_i-i+1)_+$, numbering from one. To obtain these independent vectors on line $i$, multiply by the equations of the previous $i-1$ lines and take successive powers starting at zero of a local linear parameter nonconstant on this line. Their first nonzero coordinate is $i$ and the orders there range from $i-1$ to $c_i-1$. Since $\binom j2\le\alpha\beta$, the full contribution at $v$ is at most $4I_v(P,Q)$. Sum by Bézout. This proves (4), in particular
$$
                 r=O(h/p)=O(p^{1/3}),\qquad D=O(p^{2/3}).          \tag{5}
$$
Here we used $D=o(p)$ first from the mask, so $sr\le6h+4rD$ can be absorbed.

## 4. A residue obstruction on a smooth branch

Let $U$ be the squarefree part of $Q$ over the algebraic closure, of degree $d>0$. At an intersection $v$ of $U$ with one or more of the $s$ lines let $k$ count the lines through $v$. Then $k\le r/2+2$, since for $k\ge3$ each restriction of $Q$ has order at least $2(k-2)$. We claim that if $U$ is smooth at $v$ then
$$
      P(v)=0,\qquad
      \operatorname{mult}_v(P)\ge2\quad\text{if }k\ge4 .            \tag{6}
$$
For $k\le2$ the form $H_a$ has no pole there, so (3) gives the first assertion. For $k\ge3$ the point $v$ is a rational join containing the $k$ distinct original points. Suppose $\alpha=\operatorname{mult}_v(P)$ is zero or one, where zero means $P(v)\ne0$. Let $\beta$ be the multiplicity in $Q$ of the unique component of $U$ through $v$. Its tangent is given by evaluation at a point $y$ on the primal join. It is defined over $\mathbb F_p$ since the reduced support is Frobenius invariant and smooth there. At most one of the $k$ lines is tangent to $U$, and at most one is a zero direction of the leading term of $P$. On a line avoiding both exceptions (3) gives
$$
                          \beta-\alpha=2(k-2).
$$
Hence on all nontangent lines the restriction order of $P$ is exactly $\alpha$. If $\alpha=0$ no selected line can be tangent, again by (3).

Choose vectors $a,y$ spanning the primal join, so its common covector representative is $v=a\times y$. Write its selected points other than $y$ as $a_i=a+u_i y$. There are $m=k$ of them, or $m=k-1$ when $y$ is selected. We may choose these representatives anew. Indeed rescale the vectors representing points $u$ by $c_u\in\mathbb F_p^*$. Replacing $a$ by $c_a a$ and $X$ by $X/c_a$ keeps the cross product fixed. The Frobenius determinant scales by $c_a^{-1}$ and the denominator by $\prod_{u\ne a} c_u$. Thus $H_a$ scales by the common factor $(\prod_u c_u)^{-1}$ and (3) is preserved up to one overall rescaling of $P$.

Take $w$ off the join. On $a_i^*$ use the path $v+\epsilon(a_i\times w)$ and write $\ell$ for evaluation at $y$. Then
$$
   \left.(\ell^{k-2} H_{a_i})\right|_v
                =\frac{\gamma}{f'(u_i)},\qquad
      f(T)=\prod_{j=1}^m(T-u_j),\qquad \gamma\ne0                  \tag{7}
$$
with the same scalar at all finite selected points. Indeed set $X=y+\epsilon w$. The numerator of $H_{a_i}$ has first term $\epsilon\det(a_i,w,y)=\ell$. Each other finite factor on the join is $(u_j-u_i)\ell$, and a selected $y$ contributes $\ell$. All off-join factors have constant terms $v(u)$, independent of $i$. This proves (7).

The initial term of $Q$ is a nonzero constant times $\ell^\beta$. On these paths $\ell/\epsilon$ is independent of $i$ and nonzero. The initial term of $P$ evaluated on the path direction is constant for $\alpha=0$ and affine in $u_i$ for $\alpha=1$. It follows from (3) and (7) that
$$
                     1/f'(u_i)^2=A+B u_i                          \tag{8}
$$
for fixed scalars $A,B$, with $B=0$ if $\alpha=0$.

For $3\le m<p$ this is impossible. Put $v_i=1/f'(u_i)$. Lagrange interpolation gives $\sum_i v_i u_i^j=0$ for $0\le j\le m-2$. If $B=0$, the $v_i$ are two opposite nonzero values with equal counts by the zeroth equation and $m<p$. Their two index classes have equal power sums in $u_i$ through order $m/2\le m-2$. Newton identities force identical multisets, impossible. If $B\ne0$, all odd power sums of the $v_i$ through order $2m-3$ vanish. By Newton identities the odd elementary symmetric functions vanish, using only orders through $m<p$. Thus $\prod_i(T-v_i)$ has the parity of $m$, impossible for odd $m$ with nonzero $v_i$, and for even $m$ since the $v_i^2$ are distinct. Here $k<p$ by (5). For $\alpha=0$ we have $m=k\ge3$, and for $\alpha=1,k\ge4$ we have $m\ge3$. This proves (6).

## 5. Counting the intersections

Sum over the distinct points $v$ where $U$ meets the pencils. Set $m_v=\operatorname{mult}_v U$ and write $k_v$ for the number of pencils through $v$. By (6), the smooth points are on $P$. The singular points satisfy
$$
     \sum_{m_v\ge2}m_v(m_v-1)\le d(d-1)
$$
by intersecting $U$ with a generic first polar. Indeed $d<p$, so every irreducible factor has a nonzero first derivative, and squarefreeness lets us choose a directional derivative coprime to $U$ over the infinite algebraic closure. Consequently
$$
 \sum_v m_v^2\le dD+2d^2,\qquad
 \sum_v k_v^2\le 4(dD+2d^2)+9h.                                   \tag{9}
$$
For the second inequality use $k^2\le9\binom{k-1}2$ for $k\ge3$. All rich dual points are among the intersections by (3).

At $v$, at most $m_v$ of our lines are tangent directions of $U$. Each other line contributes exactly $m_v$ to the intersection count. On each exceptional line the order of $U$ is at most that of $Q$, which by (3) is at most the common order of $P,Q$ on the line plus $2(k_v-2)_+$. Thus (4) and Cauchy give
$$
  s d\le 3\sum_v k_v m_v+4rD=O(p\sqrt d+p).
$$
Here $d\le r=O(p^{1/3})$ and $D=O(p^{2/3})$ were used in (9). Hence $d=O(1)$.

We may now ignore all tangent contributions with an error at most $d\sum_v m_v=O(p^{2/3})$, by the degree on any one line. The singular points contribute at most $O((r+1)d^2)=O(p^{1/3})$ to $\sum k_v m_v$, and the smooth points with $k_v\le3$ contribute $O(dD)=O(p^{2/3})$. At the remaining smooth points, (6) and Bézout give a count of at most $dD/2$. Also
$$
  \sum_{k_v\ge3} k_v^2
       \le 2h+3\sum_{k_v\ge3}k_v=2h+O(p).
$$
Indeed the number of points is $O(p^{2/3})$ and (9) applies. Using Cauchy again,
$$
  (sd-o(p))^2 \le (2h+O(p))\,dD/2,\qquad
             d p^2\le 2ht+o(p^2)
$$
since $D=2t+O(p^{1/3})$. This conclusion also holds with the original $h,t$ since the change of $t$ costs only $O(p^{5/3})$ in the product and $h$ can only have decreased on pruning. This proves §1's planar assertion.

## 6. Partial ovoid deficiency

Return to the spatial notation of [horizontal pencils §§2–3](horizontal-pencils.md), taking $q=p$. Suppose $b=p^2+1-|O|$ satisfies $b/p^{5/3}\to c<1$ on a prime sequence. The exact first two sums now give $D_z/p^{2/3}\to c$ in mean square over outside poles. As before $H=O(S_2)=O(p^{13/3})$ by the large-$h_z$ estimate there, since $b=o(p^2)$. The two lists have $W_z=(1-o(1))p^2$ uniformly off $o(p^3)$ poles, using $h_z+g_z=o(p^2)$ and $D_z=(c+o(1))p^{2/3}$. Thus the sum of $h_z$ on typical poles is at most $(c^2/2+o(1))p^{13/3}$.

Choose $K>c^2/2$ with $2Kc<1$. A positive proportion of the poles are typical with $h_z\le Kp^{4/3}$. In each plane the section augmented by its pole has $t=D_z$, $h=h_z$. By (1) deleting points with large $e_a$ leaves an arc of size $p-o(p)$ containing the pole, since the pole is clean. Uniformity here also follows by taking a contradicting sequence of single sections.

We use only the asymptotic part of Voloch's prime planar arc bound, recorded in [Ball and Lavrauw, p. 4](https://arxiv.org/pdf/1705.10940#page=4). A complete nonconic arc has size at most $44p/45+O(1)$. Thus each arc obtained here lies on a nonsingular conic, missing $o(p)$ points. Counting the joins from these poles to retained chosen points gives $\Omega(p^4)$ incidences on $O(p^3)$ isotropic lines. Two poles use the same line. By [horizontal ovoids §4](horizontal-ovoids.md) the two matched pencils have at least $p/4-5\sqrt p/4-4$ common finite secant parameters. This exceeds the total number of missing conic points, so the two sections contain perpendicular chosen points, a contradiction. This proves the first part of (2).

## 7. Horizontal and conditional Ramsey consequences

Apply [horizontal ovoids §6](horizontal-ovoids.md) with $\alpha=2/3$ and any fixed coefficient below one. This proves the second part of (2). The explicit bound for primes at least 29 in [horizontal pencils (8)](horizontal-pencils.md) remains separate.

Under the actual-mark transfer of [horizontal product §1](../horizontal-product.md), fix $j\in\{1,2,3\}$ tested pivots and $0\le a<j$. For all sufficiently large fixed primes take
$$
                   \left\lfloor(2p)^j(1+a p^{-4/3})\right\rfloor
$$
colours on the full table. Alternatively take $(2p)^j$ colours and an arbitrary blank set of at most $a p^{-4/3}$ of all cells. Both give $\Omega_{p,a}(|G|^3)$ distinct monochromatic four-sets on at most seven points at some tested pivot for class-at-most-two finite groups with derived exponent dividing $p$. Indeed $((2p)\lambda_p^\infty)^j\le1-(j-o(1))p^{-4/3}$. The actual-mark result includes a preprint inverse theorem input. Neither that theorem nor extension to general Steiner systems is established by this note.

## 8. Long secants in almost every section

We strengthen (2) to
$$
     \boxed{\quad \liminf b/p^{5/3}\ge C_*=(3/2)^{1/3},\qquad
       \liminf p^{7/3}\left(1/(2p)-\lambda_p^\infty\right)\ge C_*/2 .
                                                                  \quad} \tag{10}
$$
This uses a further prime-order input in §9.

Work with $b/p^{5/3}\to c$ finite. Thus $c\ge1$ by §6. Use the same typical poles as in §6, including the requirement $D_z=(c+o(1))p^{2/3}$, and write $\mathcal T$ for their planes. Each is the polar plane of just one pole. We have
$$
          \sum_{\pi\in\mathcal T} h_\pi\le(c^2/2+o(1))p^{13/3}.      \tag{11}
$$
Here $h_\pi$ is the **original** weight, before pruning. Fix $0<\epsilon<1$ and call a spatial line long if it carries at least
$$
                       K=(1-\epsilon)p^{1/3}/c
$$
chosen points. In all but $o(p^4)$ flags $(x,\pi)$ of a chosen point in a plane, at least one long line of the plane passes through $x$.

To prove this fix first a constant $M>0$ and use typical planes with $h_\pi\le M p^{4/3}$. Those for which pruning gives an arc contribute $o(p^4)$ flags, by the pair of conics argument in §6. In each remaining plane the conclusions of §§2–5 hold with constants allowed to depend on $M,c$. We have
$$
       r=O(p^{1/3}),\quad D=(2c+o(1))p^{2/3},\quad 1\le d=O(1).
$$
Take any irreducible component $V$ of $U$, of degree $a$, with multiplicity $\beta$ in $Q$. It meets the $s$ pencils with total multiplicity $sa$. The contributions at singular points of $U$, at points with $k_v\le3$ and in tangent directions are together $O(p^{2/3})$ by §5. At any remaining smooth point on $V$ a nontangent restriction has order $\beta$ for $Q$, so $k_v\le\beta/2+2$. These points are double or higher on $P$ by (6). By Bézout with $V$ there are at most $aD/2$ of them. Therefore
$$
            sa\le(\beta/2+2)aD/2+O(p^{2/3}),
            \qquad \beta\ge (2/c-o(1))p^{1/3}.
$$
If such an incidence has $k_v<K$, the common order of $P,Q$ on the pencil is $\beta-2(k_v-2)\ge(\epsilon/c)p^{1/3}$ for large $p$. Their total common order is at most $4rD=O(p)$ by §3. Hence these small incidences also contribute $O_{\epsilon,M,c}(p^{2/3})$. Every retained pencil meets $U$ since $d\ge1$. Thus all but $o(p)$ retained points lie on long lines. A rich line measured after pruning avoids the clean pole and contains at least as many original chosen points. The $O_M(p^{1/3})$ removed points do not affect the conclusion.

All bounds on these planes are uniform for fixed $M$, by subsequence selection. Every plane contains at most $p+1$ chosen points, including a plane with a chosen pole, which contains just that pole. The discarded typical planes above the weight cutoff contribute $O_c(p^4/M)$ flags by (11). Taking the limit at fixed $M$ and then sending $M$ to infinity proves the flag claim.

## 9. Direction sets at the chosen points

At $x\in O$ let $B_x$ be the set of directions of long lines through $x$, viewed as points of the quotient projective plane at $x$. A line of that plane is a spatial plane $\pi$ through $x$. Its number $Z_{x,\pi}$ of hits in $B_x$ is bounded above by $p/(K-1)=o(p)$, since the long lines use disjoint sets of other chosen points of $\pi$.

There are $P_0=p^2+p+1$ planes at each $x$. By §8 and averaging, for all but $o(p^2)$ chosen points, just $o(p^2)$ lines in the quotient miss $B_x$, and just $o(p^2)$ of the planes at $x$ are outside $\mathcal T$. Use uniform little-oh bounds on this set of points by a slow cutoff. Apply [Szőnyi and Weiner, Theorem 2.4](https://real.mtak.hu/13831/1/stabprimfinal.pdf#page=4). If $|B_x|\le(3/2-\eta)p$ at fixed $\eta>0$, set $\beta=3(p+1)/2-|B_x|$. The number $\delta$ of misses is below $2(\beta+1)^2/9$, so some line has at least $p-2\delta/(p+1)$ hits, contrary to the above maximum. Thus $|B_x|\ge(3/2-o(1))p$ at the retained points.

It is important that (11) applies only on $\mathcal T$. At each such retained $x$, a uniform incident plane has
$$
   \mu=\mathbb E Z_{x,\pi}=(p+1)|B_x|/P_0,\qquad
   \mathbb E Z_{x,\pi}^2=\mu+|B_x|(|B_x|-1)/P_0\le \mu+\mu^2 .
$$
This counts each distinct pair on exactly one line. Since $\mu$ is bounded below, Cauchy gives $\mathbb E[Z_{x,\pi}1_{\pi\in\mathcal T}]\ge(1-o(1))\mu$ even if $\mu$ is unbounded. Summing yields
$$
   (3/2-o(1))p^4\le\sum_{\pi\in\mathcal T}\sum_{x\in O\cap\pi} Z_{x,\pi}
        \le \frac{2+o(1)}{K}\sum_{\pi\in\mathcal T}h_\pi
        \le (c^3/(1-\epsilon)+o(1))p^4 .
$$
For the middle inequality each long line with $k$ points contributes $k$, against weight $(k-1)(k-2)/2$. Letting $\epsilon$ decrease to zero proves the first inequality of (10). The same horizontal argument as in §7 gives its second inequality. Under the separate transfer in §7, the parameter range there can consequently be increased to $0\le a<j C_*$.

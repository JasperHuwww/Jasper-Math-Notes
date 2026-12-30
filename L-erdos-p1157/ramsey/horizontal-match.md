# Cancellation between the two rank-two projections

[Joint local deduction, provisional. The two-factor multiplication input is from the BES session's [horizontal grading](../horizontal-grading.md). Sections 2–3 rederive the special case used here. The other main input is the pointwise line bound from [horizontal cube](horizontal-cube.md). The graph proof is independent of the analytic transfer in [horizontal squares](../horizontal-squares.md).]

## 1. Statement

Fix an odd prime $p$. On $V=\mathbb F_p^m$ and $Z=\bigwedge^2 V$, consider the graph with adjacency
$$
     (r,z)\sim(s,w)\quad\Longleftrightarrow\quad
                    r\ne s,\qquad w=z+r\wedge s .
$$
Let $x=\lambda_p^\infty$ be the limiting maximum independent fraction, in increasing dimension with $p$ fixed. The limit exists since restriction to uniform left translates of any smaller coordinate group gives monotonicity. Write
$$
 C=\frac p{p-1},\quad b=C-px,\quad
 L(x)=\frac{(p^2+1)x-1}{p-1}.
$$
Our main conclusion (24) is
$$
          \boxed{\quad \lambda_p^\infty<1/(2p-1)
                     \qquad(p\text{ an odd prime}).\quad}
$$
In fact $\lambda_3^\infty<.19818$ and $\lambda_5^\infty<.11101$. We first prove that if $x\ge1/(2p-1)$ then
$$
       \boxed{\quad L(x)\left(C+1/p+\frac{x(C-1)^2}{b}\right)
                                      \le b+x/p .\quad}              \tag{1}
$$
In particular
$$
 \lambda_3^\infty<.2018,\qquad \lambda_5^\infty<.11301,\qquad
 \lambda_p^\infty<\frac1{2p-2},\qquad
                \limsup_{p\to\infty}p\lambda_p^\infty\le1/2 .         \tag{2}
$$
These preliminary bounds are superseded in §§8–12. Neither the finite upper bounds nor the leading constant are asserted sharp. The proof uses no interchange of limits and no assumption of moment determinacy.

## 2. Operators and diffuse mass

Use uniform measure. Let $f$ indicate a maximum independent set at dimension $m$ and $x_m=\mathbb E f$. Write
$$
 A h(r,z)=\mathbb E_s h(s,z+r\wedge s),\qquad
          g=f-x_m,\qquad D=-pAg .
$$
We include the zero step. With $N=p^m$, on $f=1$ we have $Af=1/N$. Everywhere $Af\le1/(p-1)$ because each affine horizontal line through the vertex is a clique. Thus
$$
       W=C-pAf=D+C-px_m\ \in[0,C],\qquad
       W=C-p/N\text{ on the set}.                                  \tag{3}
$$

Take the Fourier expansion on $Z$. A central frequency $\xi$ is an alternating form on $V$. Let $L_\xi$ be its image in $V^*$ and $k=\dim L_\xi$. The walk on this coefficient has kernel $e_p(\xi(r\wedge s))$ with uniform averaging. Its square is $p^{-k}$ times averaging on radical cosets. Therefore its nonzero eigenvalues are among $\pm p^{-k/2}$ and those eigenfunctions depend on $r$ only through $L_\xi$. Write $P_k^\pm$ for the projections on these two spaces at rank $k$. The rank-zero nonzero eigenvalue is one on constants. In this note
$$
          F=P_2^- f,\qquad G=P_2^+ f,\qquad u_m=\mathbb E F^2,\quad v_m=\mathbb E G^2.
$$
All fields are real. In particular $D$ has projections $F,-G$ at rank two. On the other mean-zero components $-pA$ has norm at most $1/p$, giving
$$
  px_m^2-px_m/N=\mathbb E Dg
    \le u_m-v_m+\frac{x_m(1-x_m)-u_m-v_m}{p}.                        \tag{4}
$$
The weaker bound with the entire norm on the right gives $x\le1/(p+1)$, so $b>0$.

For $J=F,G$ the maximum over one-dimensional $\ell\le V^*$ of the mass $\sum_{L_\xi\supset\ell}\|J_\xi\|_2^2$ tends to zero. Here is a proof of the required portion of [horizontal grading §2](../horizontal-grading.md). In dimension $h\to\infty$ the positive part of the excess of row density over $x$ for *any* independent set tends to zero in mean, uniformly. If a positive fraction exceeded $x+\delta$, take $j$ fixed with $\lambda_j<x+\delta$, where $\lambda_j$ is the maximum independent fraction in dimension $j$. These high rows contain an affine $j$-space by [density Hales–Jewett, Theorem 1.4](https://arxiv.org/pdf/0910.3926#page=2). Indeed freeze any leftover coordinates on a high-density slice and take the alphabet $\mathbb F_p^j$ on the blocks of $j$ coordinates. A combinatorial line is such an affine space. Above it the full central fibres partition into left translates of the horizontal group on its direction space. The density there is at most $\lambda_j$, a contradiction.

Now take $H=\ker l$ with $l$ spanning $\ell$. Partition the large group into left cosets of the horizontal group on $H$. Apply the preceding uniform assertion to their rows. A row inside one coset is specified by $r$ and $z\bmod\bigwedge^2 H$. Thus the conditional expectation of $f$ given these data has vanishing mean positive excess above $x$. Its mean is $x_m\to x$, so it converges to $x$ in mean square by boundedness. Every rank-two frequency whose plane contains $\ell$ vanishes on $\bigwedge^2 H$. Parseval proves the claim uniformly in $\ell$. Only this last use of maximality enters the argument.

## 3. Checking the two-factor product rule

For $J,K$ chosen from $F,G$ write their respective signs as $\epsilon,\epsilon'$ (negative for $F$, positive for $G$). Then, up to $o(1)$ in $L^2$, $JK$ is a sum of a constant and parts in $P_2^{\epsilon\epsilon'}$ and $P_4^{\epsilon\epsilon'}$. Its norm stays bounded at fixed $p$. For unequal signs the constant is zero. We supply the details since sign or projection errors would affect (1).

At a pair of nonzero central frequencies $\xi,\eta$ we multiply their coefficient functions and output frequency $\xi+\eta$. Use $\|J_\xi\|_\infty\le p\|J_\xi\|_2$, since it reads only the two coordinates on its plane.

* **Disjoint planes.** The output has rank four on their direct sum. The normalized symplectic transform $p^2 A$ there is the tensor product of the two rank-two transforms $p A$, so the sign is the product. For fixed output there are $O_p(1)$ decompositions since both planes lie inside its four-dimensional support. This gives bounded total squared norm by Cauchy and Parseval.
* **Same plane.** For nonzero output its plane is the input plane. Each plane has only $p-1$ frequencies. Hence the squared error from all these terms is bounded by $O_p(1)$ times the sum over planes of the products of their two masses. This is $o(1)$ by diffuseness. For zero output subtract the mean. Different planes give functions of $r$ whose nonconstant horizontal frequencies are in those planes. At each nonzero horizontal frequency $\theta$, the contributing $\xi$ must have support containing $\langle\theta\rangle$. By Cauchy the squared coefficient is at most the maximum line mass of $J$ times the sum of $\|K_{-\xi}\|_2^2$ over these $\xi$. Each $\xi$ is counted for at most $p^2-1$ nonzero $\theta$. Thus the residual vanishes in $L^2$.
* **Planes meeting in one line.** Their sum frequency has rank two and its plane contains this line. For each fixed line $\ell=\langle l\rangle$, restrict both inputs to the frequencies whose planes contain $\ell$. Write $r=ae+X,z=e\wedge Y+z_0$ with $l(e)=1$ and $X,Y\in H=\ker l$. These parts have expressions
$$
        J_\ell=\sum_b j_{ab}(Y-bX),\qquad K_\ell=\sum_b k_{ab}(Y-bX).
$$
Here each array entry has mean zero and $j_{ba}=\epsilon j_{ab}$, $k_{ba}=\epsilon'k_{ab}$. In fact at row $a$, nonconstant frequencies on $Y$ describe exactly this pencil in the central variables. At the next row $b$ the argument in position $c$ is $Y-bX+(a-c)X'$. Averaging over $X'$ kills it unless $c=a$. Hence on the displayed orthogonal summands $p A$ transposes the indices, and its image on the pencil is in these summands by the same averaging. The entries are the sign symmetrizations of the conditional means of $f$ given $a,Y-bX$ less the mean given $a$, so they are bounded by one in absolute value.

Project $J_\ell K_\ell$ onto the nonconstant $Y$ frequencies. The equal-index terms give the array $j_{ab}k_{ab}$ after centering each entry. They have the desired product sign. The nonconstant-$Y$ projection keeps precisely the rank-two outputs containing this line. The unequal-index terms have norm squared at most $O_p(1)\|J_\ell\|_2^2\|K_\ell\|_2^2$ since $Y-bX,Y-cX$ are independent at fixed $a$ for $b\ne c$. Summing these errors costs a bounded multiplicity $p+1$ at each output. The norm squared of the sum is $o(1)$ by diffuseness and $\sum_\ell\|K_\ell\|_2^2=(p+1)\|K\|_2^2$. The equal-index sum is bounded by the same multiplicity and the entrywise bound. The line sum overcounts same-plane terms with nonzero output by the constant factor $p+1$. The preceding same-plane estimate absorbs this correction.

This proves the rule. In particular $\mathbb E F^3$ and $\mathbb E FG^2$ tend to zero. We need the signs of the rank-four terms as well.

## 4. A mixed identity without a cubic error

Let $q=\mathbb E F^2G$. On rank four the operator $-pA$ is $-1/p$ for the positive sign and $1/p$ for the negative sign. At rank two its magnitudes are one. Projecting each product of §3 against $D$ now gives
$$
 \begin{aligned}
   \mathbb E DF^2&=-(1-1/p)q-\tfrac1p\mathbb E gF^2+o(1),\\
   \mathbb E DFG&= (1-1/p)q+\tfrac1p\mathbb E gFG+o(1).
 \end{aligned}
$$
In the second line the rank-two projection against $g$ uses $F$, and in the first it uses $G$. Both use the same $q$. Adding yields
$$
       \boxed{\quad\mathbb E D F(F+G)+p^{-1}\mathbb E g F(F-G)=o(1).\quad} \tag{5}
$$
Here the bounded tests $D$ and $g$ have not been replaced by spectral approximations. The product rule is needed only for two factors.

## 5. Using the mark and the remaining weight

Pass to a subsequence on which $u_m,v_m$ converge to $u,v$. Assume $x>0$ and put $U=u/x,V=v/x$. In (5) use $W$ from (3) and $g=f-x_m$, completing both squares. The result is
$$
 (b+x/p)u=
 \mathbb E W(F+G/2)^2+p^{-1}\mathbb E f(F-G/2)^2
                  -\tfrac14\mathbb E(W+f/p)G^2+o(1).
$$
On $f=1$ the first two weights are constant. The means of $fF$ and $fG$ are $u_m$ and $v_m$ by projection. On $f=0$ the remaining $W$ has mass tending to $b-Cx$ and its integral against $F+G/2$ tends to
$$
             u-v/2-C(u+v/2)=-(C-1)u-(C+1)v/2.
$$
Using Cauchy with denominator at most $b$ here, and bounding $W+f/p$ by $C+1/p$, gives
$$
\begin{aligned}
 (b+x/p)U\ \ge\ &
 C(U+V/2)^2+\tfrac1p(U-V/2)^2-\tfrac14(C+1/p)V\\
   &+\tfrac{x}{b}\left((C-1)U+(C+1)V/2\right)^2 .                     \tag{6}
\end{aligned}
$$
By (4),
$$
                 U\ge L(x)+\frac{p+1}{p-1}V.                        \tag{7}
$$
For $x\ge1/(2p-1)$ one has $L(x)\ge(p-2)/(2p-1)>0$. Discard the positive cross terms and the positive $V^2$ terms in (6) and divide by $U$. The term $-(C+1/p)V/(4U)$ is absorbed by the increase from $L(x)$ to $U$ in the first squared term because $(p+1)L(x)/(p-1)\ge1/4$. This proves (1).

## 6. Consequences

The left side of (1) increases and the right side decreases on the indicated interval. One can use the stronger denominator $b-Cx$ in (6) whenever positive. In particular $b-Cx=p(1-px)/(p-1)$ is strictly positive by the initial bound $x\le1/(p+1)$. Performing the same absorption yields the stronger test
$$
        \boxed{\quad L(x)\left(C+1/p+
                     \frac{x}{p(p-1)(1-px)}\right)\le b+x/p.\quad} \tag{8}
$$


At $x=1/(2p-2)$ one has $L=1/2+1/(p-1)^2$, whereas $b=C/2$ and $x/p<1/(2p)$. This contradicts even (1). At $p=3,5$ testing respectively $.200653,.112916$ fails (8), as checked below. This proves (2). In the next sections we obtain an additional colour for a range of primes, including three.

## 7. A second use of the two product identities

Write $T=-pA$, as in [horizontal cube](horizontal-cube.md), and define
$$
     Y=\frac{pD-g}{p-1},\qquad Z_*=F-Y,\qquad d=U-L(x).
$$
Here $Z_*$ is a real field, distinct from the central space $Z$. If $s$ is a mean-zero eigenvalue of $T$, put $l_s=(1-ps)/(p-1)$. Off the eigenspace $s=1$, the residual $Z_*$ has multiplier $l_s$ on $g$. If $w_s$ is the squared projection norm of $g$ at $s$, we have
$$
 \sum_{s\ne 1}l_s w_s=xd+o(1),\qquad
 \begin{aligned}
 \|Z_*\|_2^2&\le \frac{p+1}{p-1}xd+o(1),\\
 \|Z_*-G\|_2^2&\le\frac{2}{p-1}xd+o(1).
 \end{aligned}                                                       \tag{9}
$$
The sum identity follows by using $\mathbb E gD=px_m^2-px_m/N$, including the missing term $l_1u_m=-u_m$ first. For the bounds use $l_{-1}=(p+1)/(p-1)$, $0\le l_s\le2/(p-1)$ when $|s|\le1/p$, and $G$ is exactly the component at $-1$.

The two identities before (5) now give
$$
     \mathbb E YF^2=-q-\frac2{p-1}\mathbb E gF^2+o(1),\qquad
                      \mathbb E YFG=q+o(1).
$$
Since $\mathbb E F^3=o(1)$, substitute $F=Y+Z_*$ in one factor of $\mathbb E Z_*F^2$, then another factor in $\mathbb E Z_*^2 F$. This gives
$$
 \frac2{p-1}\mathbb E gF^2=
        \mathbb E (Z_*-G)YF+\mathbb E YZ_*^2+\mathbb E Z_*^3+o(1).   \tag{10}
$$
Its left side is at least $2xU(U-x)/(p-1)+o(1)$ by Cauchy on $f=1$. The spectral component at $s=1/p$ costs nothing in (9). This is important near the apparent obstruction in (8).

For a bound $\|Y\|_\infty\le M+o(1)$ we claim
$$
     \mathbb E Z_*^3\le M K_p\, xd+o(1),\qquad
 K_p=\max\left\{\frac{(p+3)(p+1)}{2(p-1)},
                      \frac{7(p+3)+p(p+1)}{4(p-1)}\right\}.          \tag{11}
$$
Use linear interpolation of upper envelopes as in [horizontal cube (4)](horizontal-cube.md). At the initial knot zero approximate $Z_*$ by zero. At each subsequent knot $B_k=M(1+(1+p)p^k/2)$ use the approximation
$$
                      T^k(I+T)Y/2-Y,\qquad k\ge0 .
$$
These are pointwise bounded above by the envelopes since $A$ is stochastic. Use the actual upper bound $M+o(1)$ throughout at finite $m$. The errors have multipliers $l_s$ at the initial knot and $l_s s^k(1+s)/2$ thereafter on the residual spectrum. All errors at $s=1$ are zero. At $s=-1$ only the initial error contributes, with cost per unit $l_s w_s$ equal to $M(p+3)(p+1)/(2(p-1))$.

For $|s|\le1/p$, put $a=(1+s)/2$. The integrated cost per unit $M l_s w_s$ is
$$
     l_s\left[\frac{p+3}{2}(1+a+a^2)
           +a^2(1+s+s^2)\frac{p^2-1}{2(1-ps^2)}\right].
$$
This follows by summing $3\int_0^\infty \mathbb E(Z_*-t)_+^2\,dt$ with the interpolated squared errors. The last fraction is at most $p(p+1)/2$. For $s\le0$, use $a\le1/2,\ 1+s+s^2\le1$ and $l_s\le2/(p-1)$ to get the second term defining $K_p$. For $s\ge0$, use $a\le2/3,\ 1+s+s^2\le13/9,\ l_s\le1/(p-1)$. The resulting bound is at most the first term, since $(p+3)(19/9)+52p(p+1)/81\le(p+3)(p+1)$ for $p\ge3$. This proves (11).

Combining (9)–(11) gives the second necessary condition
$$
       \boxed{\quad\frac{2U(U-x)}{p-1}
            \le M\left[\sqrt{\frac{2dU}{p-1}}
                 +\left(\frac{p+1}{p-1}+K_p\right)d\right].\quad}     \tag{12}
$$

## 8. Crossing the next reciprocal

We prove
$$
        \boxed{\ \lambda_p^\infty<\frac1{2p-1}
                         \quad(p=3\text{ or }p\ge19).\ }            \tag{13}
$$
For the argument assume $x_0=1/(2p-1)\le x\le x_1=1/(2p-2)$. In the proof of (8) one can retain $U$ up to a penalty for $V$. In particular the elementary estimate $U\le B$ below requires care since a negative linear $V$ term was previously absorbed by $U-L$. To justify it retain the positive $UV$ term in (6) and use the stronger denominator of (8). Its coefficient is
$$
           C-1/p+\frac{x(C^2-1)}{b-Cx}.
$$
Even without the last summand, its product with $U$ is at least $(C+1/p)/4$. Indeed $U\ge L(x_0)=(p^2-2p+2)/((p-1)(2p-1))$, and it suffices to compare $L(x_0)\ge 9/20$ and $(C+1/p)/(4(C-1/p))\le11/28$. Thus the remaining linear term in $V$ is nonnegative. It follows that
$$
  L_0:=L(x_0)\le U\le
 B:=\frac{(p-1)(p^3+p-1)}{(2p-1)(p^3-2p+2)},\qquad
     d\le B-L_0=:d_0 .                                               \tag{14}
$$
Here $B$ is the right side of (8) divided by the bracket at $x=x_0$. By (3), $Y=((p^2+1)x_m-f-p^2Af)/(p-1)$. Inside the set $Y=L(x)+o(1)$, and outside we can use both endpoints of the allowed $Af$ interval. Consequently
$$
 M=\max\left\{\frac{p^2+1}{2(p-1)^2},
                \frac{p^2/(p-1)-(p^2+1)/(2p-1)}{p-1}\right\}         \tag{15}
$$
suffices. Therefore a contradiction follows whenever
$$
  \frac{2L_0(L_0-x_1)}{p-1}>
     M\left[\sqrt{\frac{2d_0 B}{p-1}}
              +\left(\frac{p+1}{p-1}+K_p\right)d_0\right].            \tag{16}
$$
At $p=3$ we have $L_0=1/2,\ B=58/115,\ d_0=1/230,\ M=5/4,\ K_p=27/4$. The left side is $1/8$, and the right side is below $.11$. For $19\le p<101$, (16) passes by rational comparison for every integer in this interval. At $p\ge101$ one can use
$$
 L_0\ge.49,\quad B\le.51,\quad d_0\le p^{-2},\quad M\le.52,\quad
      \frac{p+1}{p-1}+K_p\le .55p .
$$
These follow directly by clearing the positive denominators, with
$$
 d_0=\frac{2p^3-9p^2+11p-5}{(p-1)(2p-1)(p^3-2p+2)} .
$$
Multiplying (16) by $p$ gives left side $>.47$ and right side less than $.52(.102+.55)<.34$. This proves (13). A failure of (16) at smaller primes would only record a limitation of this sufficient numerical test.

## 9. Conditional density and Ramsey consequence

Assume the transfer in [horizontal squares §§1–7](../horizontal-squares.md) including its external inputs. For a fixed odd prime $p$, in every group table of exponent $p$ and nilpotency class at most two, a colouring with at most $2p-2$ colours forces a cubic number of monochromatic squares at any one specified pivot. For $p=3$ or $p\ge19$ one can take $2p-1$ colours by (13). Indeed a largest colour has density at least the relevant reciprocal. A sequence of growing tables failing a uniform positive cubic lower bound would give a single-colour subcubic mark violating the strict limiting bound. The identity step costs only quadratically and a four-cell set has bounded multiplicity. These are tripartite four-triple configurations on exactly seven vertices for nonidentity steps, since $g^2=1$ implies $g=1$ here. The substantive input is a threshold for **any single marked set**, including a subset of a partially coloured board. For complete colourings the [nilpotent palette argument](nilpotent-palettes.md) already allows every fixed finite palette. The same-step law at $(x,y),(xg,y),(x,yg),(xg,yg)$ becomes the inverse-step law of [product steps](product-steps.md) on replacing the column start by $yg$, interchanging the columns. Inverting the symbol turns $xy^{-1}$ into $yx^{-1}$. There is no conclusion here for an arbitrary Steiner triple system, nor a uniform estimate as the prime grows with the order.

## 10. Recovering the unused weighted variance

We strengthen (13) to **all odd primes**. Here are details of a sharper test for the five remaining primes. Use $h=1/(p-1)$, $k=1+2h$ and initially $x_0=1/(2p-1)$. One can also use smaller positive trial values of $x_0$ when the checks below hold. Assume $x\ge x_0$. Use
$$
 \begin{aligned}
 b_0&=C-px_0,\qquad L_0=L(x_0),\qquad E=b_0+x_0/p,\\
 J&=C+1/p+x_0 h^2/(b_0-Cx_0),\qquad B=E/J,\qquad d_0=B-L_0,\\
 x_1&=\min\{h/2,(1+(p-1)B)/(p^2+1)\},\\
 \eta&=\left(C-1/p+\frac{x_0(C^2-1)}{b_0-Cx_0}\right)L_0-(C+1/p)/4.
 \end{aligned}
$$
Require $L_0>9/20$, $\eta>0$. Recall $U=u/x,V=v/x,d=U-L(x)$, and $d\ge kV$. Put $P=F+G/2$ and let $-t$ denote the limiting $W$-weighted mean of $P$ off the set. Equations (3) and (5) give
$$
             t=\frac{x[hU+(C+1)V/2]}{b-Cx}.
$$
Retain the variance from the Cauchy step off the set in §5. With
$\mathcal E=\lim \mathbb E[(1-f)W(P+t)^2]/x$ along a further subsequence, this gives
$$
       \mathcal E\le E U-JU^2-\eta V .
$$
Indeed use $b-Cx$ for the remaining mass as in (8), retain the $UV$ coefficient from §8 at $x_0$ times the lower bound $L_0$ for $U$, and discard the nonnegative quadratic terms in $V$. Thus $U\le B$, $x\le x_1$. If $B<L_0$ we already have a contradiction. Otherwise $JU\le E$ and $B-U\le d_0-d$, so
$$
 \mathcal E\le E(d_0-d)-\eta V=:\sigma,\qquad
       0\le t\le t_*:=\frac{x_1[hB+(C+1)d_0/(2k)]}{C(1-px_1)}.       \tag{17}
$$

Write $H=Z_*-G$. Using the exact mass $xV$ at $s=-1$ in (9) gives
$$
  \frac{\mathbb E Z_*^2}{x}\le r+o(1),\qquad
  \frac{\mathbb E H^2}{x}\le j+o(1),\qquad
  r=2hd+kV,\quad j=2h(d-V).                                         \tag{18}
$$
At $s=-1$ the squared multipliers are $k^2$ and $4h^2$. The remaining mass in the first equation of (9) is $x(d-kV)$ and its squared cost is at most $2h$ times that mass. Also
$$
          \mathbb E WH/x=\mathbb E DH/x\ge -(d+V)/p+o(1),            \tag{19}
$$
by $-2hV-(d-kV)/p=-(d+V)/p$. In particular the $V$ in the numerator on the right of (19) has a plus sign.

Since $Y=CW-hf-C^2+(p^2+1)x_m h$ and $\mathbb E HF=0$, the first expectation in (10), divided by $x$, is
$$
   (C^2-h)\mathbb E fHF/x + C\mathbb E(1-f)WHF/x+o(1).
$$
On the set, $\mathbb E fH/x=d-V+o(1)$ and $F=L(x)+Z_*+o(1)$, so the first term is at most $(C^2-h)[B(d-V)+\sqrt{jr}]+o(1)$. Off the set substitute $F=(P+t)-G/2-t$. The centered term uses (17), and the $G$ term uses $W\le C$. For the constant term subtract the contribution on the set from (19). We obtain
$$
 \begin{aligned}
 \limsup\mathbb E HYF/x\ \le\ 
  &(C^2-h)\,[B(d-V)+\sqrt{jr}]\\
  &+Ct_*\,[C(d-V)+(d+V)/p]+\tfrac12 C^2\sqrt{jV}
                                     +C\sqrt{Cj\sigma}.              \tag{20}
 \end{aligned}
$$
The second expectation in (10) is bounded above by $x(B+h)r+o(1)$ since $Y\le L(x)+h+o(1)$, including off the set.

## 11. The sharper first envelope

Take $M=\max\{B+h,C^2-(p^2+1)x_0h\}$ so $|Y|\le M+o(1)$. The first approximation to $Z_*$ after zero in §7 is $-(Y+pAY)/2$. The pointwise bound on $Af$ strengthens after one more step to
$$
                A^2 f\le h(1-Af)+(Af)/N .
$$
Indeed apply $A$ to $Af\le h(1-f)+f/N$. Therefore
$$
\begin{aligned}
 -(Y+pAY)/2&=\tfrac h2[f+(p^2+p)Af+p^3 A^2f-(p+1)(p^2+1)x_m]\\
            &\le B_0'+o(1),\qquad
 B_0'=\tfrac h2[1+p^3 h-(p+1)(p^2+1)x_0] .                          \tag{21}
\end{aligned}
$$
The coefficient $p^2+p-p^3h=-p/(p-1)$ of $Af$ after substitution is negative. Use $B_1'=M[1+p(p+1)/2]$ and the original later envelopes, checking $0<B_0'<B_1'$.

For a residual eigenvalue $s$ other than $-1$, put $a_t=(1+t)/2$ and
$$
 \mathcal C(s,t)=h(1-ps)\left[
    B_0'(1+a_t+a_t^2)+a_t^2(1+t+t^2)
      \left(B_1'-B_0'+\frac{M(p^2-1)p t^2}{2(1-pt^2)}\right)\right].
$$
The cost per unit $l_s w_s$ is $\mathcal C(s,s)$ by the interpolation calculation of §7, now separating the interval $[B_0',B_1']$. The eigenvalue $1/p$ costs nothing. Besides $-1,-1/p,1/p$, all remaining eigenvalues have magnitude at most $p^{-2}$ by their ranks. Thus with
$$
      K_*=\max\{\mathcal C(-1/p,-1/p),\ \mathcal C(-1/p^2,1/p^2)\}
$$
we have
$$
          \limsup\mathbb E Z_*^3/x\le K_*(d-kV)+k^2 B_0' V.          \tag{22}
$$
The last contribution is from the eigenvalue $-1$ only. The estimates involve the same $V$ and $d$ as (17)–(20).

## 12. A rational certificate in two variables

For each of the three occurrences of $\sqrt{jy}$ in (20), replace it by $(a j+y/a)/2$, using $a=7/4,1,3/20$ respectively for $y=r,V,C\sigma$. Denote the resulting affine right side by $R(d,V)$. Combining (10), (18), (20) and (22), it is necessary that
$$
  2h L_0(L_0-x_1)
      \le R(d,V)+(B+h)r+K_*(d-kV)+k^2B_0' V .                       \tag{23}
$$
Here $L_0>x_1$. The domain $d\ge kV,\ V\ge0,\ \sigma\ge0$ is a triangle. Test the right side at
$$
        (0,0),\qquad(d_0,0),\qquad
        \left(\frac{kEd_0}{kE+\eta},\frac{Ed_0}{kE+\eta}\right).
$$
[The exact rational checker](check_horizontal_match.py) gives the following strict upper bounds on the maximum ratio of right to left in (23), rounded **up**.

| $p$ | 5 | 7 | 11 | 13 | 17 |
|---|---:|---:|---:|---:|---:|
| Upper bound | .941 | .792 | .614 | .566 | .506 |

Each is below one. This proves the remaining cases. Together with §8 we conclude
$$
              \boxed{\quad\lambda_p^\infty<1/(2p-1)
                                 \quad\text{for every odd prime }p.\quad} \tag{24}
$$
Consequently the **$2p-1$ colour** assertion of §9 holds at every fixed odd prime subject to the same transfer. The checker also supports using $x_0=.19818$ at three and $.11101$ at five. The proof of (24) does not require these optional refinements. The comparisons are exact arithmetic, not numerical optimization over independent sets.

## 13. Scope of the checks

[Finite rational checks](HorizontalMatch.lean), Lean 4.36.0, using Std and kernel reduction. The five declarations in namespace Ramsey.HorizontalMatch all passed locally. The printed dependencies in each case were propext, Classical.choice and Quot.sound.

* **initial** and **medium** test (16) at three and at each integer from 19 to 100. They subtract the nonsquare term, check that the difference is positive and compare squares.
* **exceptional** checks the sign and domain conditions and all three affine vertex inequalities (23) for each of $5,7,11,13,17$.
* **numerical** performs those vertex checks also at the smaller trial values $.19818$ for three and $.11101$ for five.

The [separate Python implementation](check_horizontal_match.py) uses rational arithmetic and checks the five stated upward roundings, the two additional trials, and the formulas for $B,d_0$ in (14) at the basic test points. Its search only proposes additional sufficient trials. No monotonicity of that search is needed.

One additional Lean check was made after the uniform margin was proposed.

* **margin** checks all 147 vertices in (23) for the later trial $x_0=1/(2p-1)-1/(80p^3)$ of [horizontal margin §§2–3](../horizontal-margin.md) at every odd integer from 3 to 99. This separately confirms the finite part of the BES session's uniform margin, using the stronger test for the whole range.

These are scalar checks. Translating the analytic argument into the tested expressions, the large-prime tail in §8, the product projections and the passage to the limit remain hand arguments. The analytic transfer to marked group tables is a separate dependency. See the [review guide](../horizontal-review.md) for the external inputs and the steps still needing independent review.

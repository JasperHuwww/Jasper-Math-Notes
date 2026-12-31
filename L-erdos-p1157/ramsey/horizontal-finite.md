# Finite horizontal supersaturation at the spectral threshold

[PROOF mod LIT, provisional hand proof. Independent challenge requested.] This gives a finite bound at the density of [horizontal percent (8)](horizontal-percent.md). The geometry used here is [horizontal polar pairs (1)](horizontal-polar-pairs.md), in fact just its independent set consequence. The spectral ingredients are the [two-factor sign rule](horizontal-match.md) from [horizontal grading](../horizontal-grading.md), the [shared variance](horizontal-joint.md) and [residual identity](horizontal-residual.md). No inverse theorem on actual marks is needed. The dimension bounds in §6 are very large.

## 1. Statement

Let $p\ge10^7$ be prime, $r=1/p$, $c=.0049$ and $x_0=r/2-cr^2$. Use $V_0=\mathbb F_p^m$, $Z=\wedge^2V_0$ and the group $\mathcal H_m=V_0\oplus Z$ with product $(u,z)(v,w)=(u+v,z+w+u\wedge v)$. The graph joins $(u,z)$ to $(v,z+u\wedge v)$ for $v\ne u$. Let $f$ be a mark indicator, $x$ its density and $\nu$ the probability both ends of a uniform directed nonloop edge are marked. Use the walk $A$ including the loop.

Let $F,G$ be the orthogonal projections of $f$ on the $-1/p,+1/p$ eigenspaces of $A$ respectively. For $X=F,G$ put
$$
 M_\ell(X)=\sum_{\xi:L_\xi\supset\ell}\|X_\xi\|_2^2,\qquad
 \mu=\max_{\ell,X} M_\ell(X).
$$
Here $\ell$ ranges over lines in $V_0^*$, $\xi\in Z^*$ is a central Fourier frequency, $X_\xi$ its coefficient function on $V_0$, and $L_\xi$ the image of its alternating form. All measures are uniform probability measures except for the explicitly rescaled brackets below.

We claim the finite alternative
$$
       \boxed{\quad m\ge48,\quad x\ge x_0
                    \quad\Longrightarrow\quad
                      \max(\nu,\mu)>p^{-48}.\quad}                   \tag{1}
$$
In §6 we also obtain a bound without the spectral hypothesis, with a far smaller edge constant. In particular at $x\ge1/(2p)$ the latter gives $\nu>.0098p^{-2}/(p^M-1)$ for every $m\ge M$, where $M$ is defined by a finite recursion involving density Hales–Jewett numbers with alphabet $p$ alone.

## 2. Finite product error

Suppose to the contrary that both quantities in (1) are at most $p^{-48}$. In the notation of [horizontal match §§2–3](horizontal-match.md), each $X$ has central rank two, with walk sign $\epsilon_X$. For $X,Y\in\{F,G\}$ we use
$$
 \|XY\|_2\le p^6,\qquad
 \left\|XY-\mathbb E XY-
     (P_2^{\epsilon_X\epsilon_Y}+P_4^{\epsilon_X\epsilon_Y})(XY)
 \right\|_2\le p^8\sqrt\mu\le r^{16}.                              \tag{2}
$$
Here $P_j^\pm$ denotes central rank $j$ and eigenvalue $\pm p^{-j/2}$ of $A$. We give the constants since a fixed-$p$ asymptotic error would be insufficient.

* Disjoint input planes give exactly the rank-four product sign. At any output there are at most $p^6$ decompositions, by choosing the first alternating form on the four-dimensional support. The squared norm is at most $p^8$ by Cauchy and $\sum_\xi|X_\xi(u)|^2\le p^2$ since each coefficient uses just two readings.
* At central frequency zero the nonconstant part has squared norm at most $p^2\mu$. At a nonzero horizontal frequency $\theta$ its coefficient is a sum of integrals of $X_\xi Y_{-\xi}$ against the character, only over planes containing $\theta$. Apply Cauchy using $M_{\langle\theta\rangle}(X)$ and sum over the at most $p^2-1$ nonzero $\theta$ per plane. Same-plane terms with nonzero central output have squared norm at most $p^3\mu$ by at most $p-1$ choices of the first frequency, $\|X_\xi\|_\infty\le p\|X_\xi\|_2$ and the mass bound on each plane.
* Project the pencil products $X_\ell Y_\ell$ onto the nonzero rank-two outputs containing $\ell$, where the subscript restricts to the inputs defining $M_\ell$. Sum over lines, then subtract $p$ copies of the preceding same-plane nonzero terms. This counts every rank-two output exactly, since different intersecting planes have a unique common line, also contained in their sum frequency. Use the arrays $j_{ab},k_{ab}$ from horizontal match §3. They have entries bounded by one, and their squared norms under averaging in $a$ and summation in $b$ are $M_\ell(X),M_\ell(Y)$. Equal indices $b$ give the product sign by transposition and centering. Their squared norm per line is at most $M_\ell(X)$ by orthogonality after centering. For unequal indices use pair independence at each $a$ and Cauchy over fewer than $p^2$ terms. The squared norm is at most $p^3 M_\ell(X)M_\ell(Y)$, with one factor $p$ to bound a maximum over $a$ by its sum. Projection does not enlarge this. There are at most $p+1$ lines per output and $\sum_\ell M_\ell(Y)\le p+1$, likewise for $X$.

Thus the error norm is bounded by $(p+p^{5/2}+(p+1)p^{3/2})\sqrt\mu$, and adding the constant, the rank-four part and the equal-index part gives (2). The proof uses the bounded original mark in the pencil arrays.

## 3. Restoring the two geometric bounds in mean

Set $C=(1-r)^{-1}$ and $W=C-pAf$. Write $W_*=C$ on the mark and $W_*=\max(W,0)$ off the mark. Then
$$
     0\le W_*\le C,\qquad \|W_*-W\|_2\le r^{22}.                    \tag{3}
$$
In fact $\delta=\mathbb E fAf\le\nu+p^{-m}\le2r^{48}$, giving a cost at most $p\sqrt{\delta}$ on the mark. At a uniform vertex take a random left-translated horizontal line through it and let $k$ count the marks there. The conditional expectation of $k$ is $f+(p-1)A'f$, with $A'$ the nonloop walk. Hence $pAf\le C\,\mathbb E(k\mid\text{vertex})$. A uniform ordered distinct pair on the random line is a uniform directed edge, so $\mathbb E(k-1)_+^2\le\mathbb E k(k-1)=p(p-1)\nu$. Jensen proves (3).

Put $g=f-x$, $T=-pA$, $D=Tg$. Then
$$
        \left\|(TD-.49p-1.01)_+\right\|_2\le r^{18}.                \tag{4}
$$
At each vertex choose a uniform two-space and the left coset of its horizontal subgroup through this vertex. If this chart has $e$ unordered marked edges, there are at most $.99p^2+e$ marks, by removing an endpoint per edge and using [horizontal polar pairs (1)](horizontal-polar-pairs.md) on the chart. The mean $\bar e$ at fixed vertex has $\|\bar e\|_2\le p^5\sqrt{\nu}$ since $e\le p^5$ and $\mathbb E e\le p^5\nu$ by the uniform edge law. As in [horizontal ovoids §5](horizontal-ovoids.md), conditional on linear independence the two steps end uniformly in a region of $(p^2-1)(p-1)$ points in the uniform chart. The exceptional probability is at most $(p+1)p^{-m}$. Therefore
$$
 TD=p^2(A^2 f-x)
 \le \frac{.99p}{(1-r)(1-r^2)}-p^2x_0
             +p^2(p+1)p^{-m}+2\bar e/p .
$$
The first two terms are at most $.49p+1.01$. This proves (4). The estimates use the original edge distribution before any weighting by spectral fields.


## 4. A finite variance estimate and residual identity

Use the notation
$$
 \begin{gathered}
  [a]=\mathbb E a/x,\quad \|a\|_*^2=[|a|^2],\quad
  U=[F^2],\quad V=[G^2],\quad b=C-px,\quad
  K=F+G,\quad P=F-G,\quad J=P-D,\quad n_J=[J^2].
 \end{gathered}
$$
In particular $\|a\|_2$ without a star still uses probability measure. Since $\delta\ge x^2-rx(1-x)$ and $x\ge x_0$, it follows that $x<r$ and $b>0$. Put $\omega=p\delta/x\le r^{45}$. We have
$$
 \begin{gathered}
 [fD]=px-\omega\le U-V+r(1-x-U-V),\\
 U\ge\frac{(p^2+1)x-1}{p-1}+\frac{1+r}{1-r}V-\frac{\omega}{1-r}
       \ge .5-.51r+V,\\
 J=-T(g-K),\quad K=TD+TJ,\quad [JF]=[JG]=0,\quad
 \|TJ\|_*\le r\sqrt{n_J},\qquad n_J\le r^2(1-x-U-V).
 \end{gathered}                                                    \tag{5}
$$
The first inequality and the last two norm bounds use the residual spectrum of $T$, of magnitude at most $r$ on the complement of the constants and the two indicated eigenspaces.

The two identities needed from [horizontal match (5)](horizontal-match.md) and [horizontal residual (3)](horizontal-residual.md) now read
$$
 \begin{aligned}
      [DFK]+r[gFP]&=e_1,\\
      r[gPK]+r^2[gFP]&=[W(J+rG)K]-rbV+[J^2TD]-[(TJ)D(P+J)]+e_2,
 \end{aligned}
 \qquad |e_1|+|e_2|\le r^{12}.                                    \tag{6}
$$
For details, write $q=[GF^2]$, $s=[G^3]$. Up to error at most $100r^{16}/x$ in **each** relation,
$$
 \begin{aligned}
 [DF^2]&=-(1-r)q-r[gF^2], & [DFG]&=(1-r)q+r[gFG],\\
 [JPK]&=r([gPK]-q+s),&
 [(TJ)P^2]&=-r^2([gP^2]+q-s),\\
 [DGK]&=(1-r)(q-s)+r[gGP].
 \end{aligned}
$$
Indeed use (2) against $D,F,G,g,J,TJ$, all of probability $L^2$ norm at most one by the spectrum. In positive walk products the rank-two pairing with $g$ uses $G$ and the rank-four multiplier of $T$ is $-r$. In negative products they are $F,r$. Constants pair to zero. In the $TJ$ relation use $[KP^2]=[F^3]-q-[FG^2]+s$ and $|[F^3]|,|[FG^2]|\le r^{16}/x$. The exact expansion
$$
    [JPK]=[WJK]+[J^2 TD]+[(TJ)P^2]-[(TJ)D(P+J)]
$$
follows by $P=D+J$, $K=TD+TJ$ and $[JK]=0$. Substitution gives (6) by $P^2+GP=FP$.

We may replace $W$ by $W_*$ in the second relation of (6), and $D$ by $W_*-b$ in the first, with each resulting error at most $r^{10}$ including (6). In fact (2) and $|D|\le p$ give $\|F\|_4,\|G\|_4\le p^3$, $\|J\|_4,\|J+rG\|_4\le4p^3$. Use (3), Hölder and $1/x\le3p$. The same bounds with (4) give
$$
       [J^2 TD]\le(.49p+1.01)n_J+r^9.                              \tag{7}
$$
Indeed the exceptional contribution is at most $3p\cdot16p^6 r^{18}$.

Define $a=(C-r)/(2(C+r))$, let $\alpha=a$ on the mark and $1/2$ off it, and put
$$
  R=F+\alpha G-(U+aV)f,\qquad
  \mathcal S=[(W_*+rf)R^2],\qquad \Delta=.5+cr+2r^2-U.
$$
This centers only on the mark. Completing the square in the first relation of (6) as in [horizontal joint §3](horizontal-joint.md), with $W_*=C$ on $f=1$, gives
$$
 \begin{split}
 \mathcal S
 &\le (b+rx)U-(C+r)(U+aV)^2+CV/4+r^{10}\\
 &\le (b+rx)U-(C+r)U^2-.24V+r^{10}.
 \end{split}
$$
Indeed $[f(F+aG)]=U+aV$, $(C+r)a^2\le C/4$ and $(C-r)U-C/4\ge.24$ by (5). Moreover
$$
 \frac{b+rx}{C+r}\le
 \frac{C-(p-r)x_0}{C+r}
 =\frac12+\frac{cr(1-r^2)+(C+1)r^2/2}{C+r}
 \le .5+cr+1.01r^2 .
$$
Absorb $r^{10}$ using the slack of $.99r^2$ times $(C+r)U$. Thus $\Delta\ge0$, $(C+r)U\le .51$ and
$$
      \mathcal S+.24V\le .51\Delta,\qquad
      \Delta\le .52r,\qquad V\le .52r.                              \tag{8}
$$
The last two inequalities follow by (5).

## 5. Contradiction

The left side of the second identity in (6) is at least $r/4-4r^2$ since $[gPK]\ge U^2-xU-V$ by Cauchy on the mark, and $|[gFP]|\le1$. For the right side put $J'=J+rG$. Then
$$
 [W_*J'K]= C(U+aV)[fJ']+[W_*J'R]+[W_*(1-\alpha)J'G].
$$
The coefficient of $[fJ']$ is between $.49$ and $.51$, and
$$
     [fJ']=U-(1-r)V-px+\omega\le 2cr+2r^2-\Delta+\omega .
$$
The first term therefore costs at most $1.02cr+1.03r^2-.49\Delta$. Since $\|J'\|_*^2=n_J+r^2V\le r^2$, the other two cost at most
$$
     r\left(\sqrt{C\mathcal S}+C\sqrt V\right)\le 2r\sqrt{\Delta}.
$$
Cauchy on the sum with the common budget (8) gives $\sqrt{.51(C+C^2/.24)}<2$.

From (7) and $n_J\le r^2(.5+\Delta)$ the contribution of $[J^2 TD]$ is at most $.245r+.50r\Delta+r^2$. The remaining cost has
$$
   |[(TJ)D(P+J)]|\le 2r^2 .
$$
To see this bound, $D=W_*-b+(W-W_*)$, where $|W_*-b|\le1$ by $px\ge.5-cr$ and $x<r$. Use $\|TJ\|_*\le r^2$, $\|P+J\|_*^2=U+V+n_J\le1$ and bound the other part of the integral by
$x^{-1}\|W-W_*\|_2\|TJ\|_4\|P+J\|_4$. The walk contracts $L^4$, so $\|TJ\|_4\le p\|J\|_4$. This part is at most $3p r^{22}\cdot4p^4\cdot6p^3<r^2$.

Drop $-rbV\le0$. Combining gives
$$
   0\le (1.02c-.005)r+9r^2-.48\Delta+2r\sqrt\Delta
      \le -.000002r+12r^2<0 .
$$
This proves (1).


## 6. Removing the pencil assumption at the cost of dimension

Write $\rho=p^{-48}$ and $\theta=\rho/4$. For each positive integer $k$ define
$$
  \theta_0=\theta,\qquad
  l_i=\operatorname{DHJ}(p,\theta_i/2),\qquad
  \theta_{i+1}=\frac{\theta_i}{2(p+1)^{l_i}},\qquad
  L(k)=\sum_{i=0}^{k-1}l_i .
$$
Use any valid numbers from the [density Hales–Jewett theorem, Theorem 1.4](https://arxiv.org/pdf/0910.3926#page=2). A set of density at least $\theta$ in dimension at least $L(k)$ contains an affine $k$-space. Indeed on a block of length $l_i$ at least $\theta_i/2$ of the tails give density at least $\theta_i/2$ in the block. Each such fibre contains a combinatorial line. Some common line works on a set of tails of density at least $\theta_{i+1}$ since there are at most $(p+1)^{l_i}$ lines. Keep this line and iterate on these tails. The product of the lines has dimension $k$ over the field since the varying coordinate sets occupy disjoint blocks. Fix a surviving tail at the end.

Let $f$ be independent of density $x\ge x_0$ in dimension $m\ge \max(48,1+L(k))$. By (1) there is a line $\ell=\langle l\rangle$ of mass $>\rho$. With $H=\ker l$, the conditional density
$$
             d=\mathbb E(f\mid u,\ z\bmod\wedge^2 H)
$$
has variance $>\rho$. Indeed every rank-two frequency whose plane contains $\ell$ vanishes on $\wedge^2 H$, and the walk sign projection at each retained frequency is orthogonal. Since $|d-x|\le1$, we have $\mathbb E(d-x)_+>\rho/2$, and a fraction $>\theta$ of the conditional cells have $d>x+\theta$.

A conditional cell is a row of a left coset of $H\oplus\wedge^2 H$. In fact at row $a+h$ in the coset with representative $(a,z_0)$ the central coordinate is fixed to $z_0+a\wedge h$ modulo $\wedge^2H$. All cells have equal size, so some coset has a fraction $>\theta$ of these high rows. Find an affine $k$-space of them as above. The full fibres within this coset over that space partition into left translates of the horizontal group on its direction space. The average mark density is $>x+\theta$. One of these translates therefore gives an independent indicator in dimension $k$ with density $>x+\theta$.

Define
$$
        M_0=48,\quad M_{i+1}=1+L(M_i),\quad
        M=M_{\lceil r/\theta\rceil},\qquad
        Q=p^{M(M+1)/2}.
$$
Every independent fraction in dimension $M$ is strictly less than $x_0$. Otherwise repeated restriction would give density greater than $r$ in dimension 48, impossible by the parallel partition into horizontal lines of size $p$. In every dimension $m\ge M$, for **arbitrary** mark indicators, we obtain
$$
       \boxed{\quad \nu\ \ge\
          \frac{2}{p^M-1}
             \left(x-\frac{\lceil Qx_0\rceil-1}{Q}\right)_+ .\quad}     \tag{9}
$$
Average over uniform $M$-spaces and their uniform left cosets. The expected marked vertex count is $Qx$ and the expected marked edge count is $Q(p^M-1)\nu/2$. This uses the uniform nonzero direction in the sampled space and a uniform starting vertex. Deleting one endpoint per marked edge leaves an independent set. The integer upper bound in dimension $M$ proves (9), including positivity right at $x=x_0$.

This argument uses (1) for independent sets only in the recursion. The nonloop edge term in (1) gives a separate, much larger lower bound in dimensions already starting at 48 for marks of small pencil mass. Neither estimate supplies a uniform inverse theorem or an effective count in the original group table.

## 7. Check scope

The [checker](check_horizontal_finite.py) checks rational endpoint estimates and also acts directly on all 59,049 vertices at $p=3,m=4$, including rank four. It uses integer-scaled powers of $T$, with $K=T^2(T^2-r^2)g/(1-r^2)$ and $P=T(T^2-r^2)g/(1-r^2)$ in this dimension. It checks the signs, the residual norm identities and both error decompositions in (6). The finite errors in this sample are nonzero. This test concerns the identities alone. The large-prime conclusion uses the hand estimates and geometric input above.


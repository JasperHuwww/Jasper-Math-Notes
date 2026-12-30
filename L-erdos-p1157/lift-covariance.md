# A two-pivot bound on the mean squared signed internal degree

**Update, 2026-12-30.** For a joint estimate under the three relative cuts see [lift three energies](lift-three-energies.md). By [universal adjacent](universal-adjacent.md) every group base supplies the needed absolute comparisons.

**Update, 2026-12-30.** The three signed degree variances can all vanish in a half-dense sequence at all three pivots. See [three stars](three-stars.md).

[PROOF, provisional hand proof] This continues [lift reflections](lift-reflections.md). We use two relative cuts, a stronger hypothesis than for its (17). The new estimate uses an inequality on each base square followed by a bound for the covariances of Boolean functions.

## 1. Statement

Keep the notation $F,G,H$ on $XY,YZ,XZ$ and the base $s=B(i,j)$ from [lift reflections §1](lift-reflections.md). We need only the following assumptions.

* The density tends to half, with $o(n^3)$ ordered occupied squares at pivot $Z$.
* The relative cut (1) there on $XZ$ holds, and (10) there holds on the internal degrees at $Y$.

In particular it suffices to have density tending to half with subcubic counts at **two** pivots $Z,Y$ and property (L) for both corresponding base orientations. Indeed [triangle lift cap (2)](triangle-lift-cap.md) then gives the two tests. The $XZ$ test implies the global cut there by the triangle inequality, so the proof of [lift reflections (11)](lift-reflections.md) applies as well. There is no hypothesis on the pivot $X$.

Set
$$
 r_i(y)=\mathbb E_{x\in X_i} f(x,y),\quad
 a_{ij}=\mathbb E_{y\in Y_j} r_i(y)^2,\quad
 T_y=\mathbb E_i r_i(y)^2,\quad \tau=\mathbb E a .
$$
For a uniform base square with $B(i,j)=B(k,l)$ we have
$$
      \mathbb E\big(a_{kj}-(1-a_{il})(1-a_{kl})\big)_+=o(1).
                                                                  \tag{1}
$$
This already gives $\tau\le (3-\sqrt5)/2+o(1)$. The Boolean covariance bound below gives
$$
                              \limsup \tau < 37/100.                \tag{2}
$$
Thus the mean squared deviation of the **unsigned** conditional degree from half has limsup below $37/400$. With (L) and subcubic counts at all three pivots this holds for all three choices of vertex. This controls the distribution of degrees in a putative saturated sequence. It leaves the global half-density question open.

## 2. A loss at every base square

In this section an inequality of random scalars up to error means that the mean positive violation tends to zero. Sample $i,j,l$ independently, write $s=B(i,j)$ and solve $B(k,l)=s$. The triple $i,k,l$ is also independent uniform. Write
$$
           K_l(x,z)=\mathbb E_{v\in Y_l} f(x,v)g(v,z).
$$
Use just the **first** equality of [lift reflections (5)](lift-reflections.md) on the full mark. It uses only the pivot $Z$ and the $XZ$ test. At fixed $i,j,l,y$ the integral of $K_l$ over the $y$-matching from $X_i$ to $Z_s$ equals $-d_i(y)r_k(y)$ up to absolute mean error, where the integral has mass $d_i(y)=(1+r_i(y))/2$. By Cauchy, then averaging $y$,
$$
       \mathbb E_{y\in Y_j} d_i(y) r_k(y)^2
                  \le\mathbb E_{X_i,Z_s} H(x,z) K_l(x,z)^2+o(1).
                                                                  \tag{3}
$$
One may use $2|\int K_l|\, |r_k|-d_i r_k^2\le\int K_l^2$ to avoid any division by the mass.

The left side equals $a_{kj}/2$ up to absolute mean error by the degree test (10) applied at $j$ with $r_k^2$ before averaging over the independent $i$. On the right replace $H$ by half. Indeed expand the square using independent $v,w\in Y_l$. For fixed $l,v,w$ the $x$ and $z$ tests separate, and the absolute error can be taken separately at each $i,s$ by (1) of lift reflections. These two indices are independent uniform given $l$.

In $K_l$ one may replace the two factors by
$$
 f_0(x,v)=f(x,v)-r_i(v),\qquad
 g_0(v,z)=g(v,z)-r_k(v).
$$
Denote the new kernel by $K_l^0$. For fixed $x,l$ the average of $|\mathbb E_{Y_l} f(x,v)r_k(v)|$ over $k$ is controlled by the local supremum in (10). For fixed $z,l$, the index $k$ is fixed, and the same argument applies to $|\mathbb E_{Y_l}r_i(v)g_0(v,z)|$ over $i$. Both bounds tend to zero on averaging. All kernels are bounded so this works for the square as well. We obtain
$$
       a_{kj}\le\mathbb E_{X_i,Z_s} (K_l^0)^2+o(1)
                          \le(1-a_{il})(1-a_{kl})+o(1).          \tag{4}
$$
The second step is Cauchy on $Y_l$ followed by independence of $x,z$. The mean of $g(v,z)$ over $Z_s$ is $r_k(v)$ since $s=B(k,l)$. This proves (1).

## 3. Row and column consequences

Write $b_l=\mathbb E_k a_{kl}$ and $p_k=\mathbb E_j a_{kj}$. Averaging (1) over $i$ at fixed $k,l$ gives
$$
                    p_k\le(1-b_l)(1-a_{kl})+o(1),\qquad
                    \tau\le(1-b_l)^2+o(1),                      \tag{5}
$$
since $j$ runs bijectively and the second inequality follows by averaging over $k$. Thus $b_l\le1-\sqrt\tau+o(1)$ in mean positive excess. Averaging proves the first bound of §1, and also gives
$$
                  \mathbb E b_l^2\le \tau(1-\sqrt\tau)+o(1).
                                                                  \tag{6}
$$
For the improved estimate work along a subsequence with a fixed positive limit of $\tau$. The following lower bound will be used:
$$
                         \mathbb E a(1-a)\ge
                               \frac{\tau^2}{1-\tau}-o(1).      \tag{7}
$$
In fact $\mathbb E a_{kl}\sqrt{p_k}=\mathbb E p_k^{3/2}\ge\tau^{3/2}$. By (5) and Cauchy this is at most
$$
       \sqrt{(\mathbb E a(1-a))(\mathbb E b_l(1-b_l))}+o(1).
$$
Use $\mathbb E b_l(1-b_l)\le \tau(1-\tau)$. Taking square roots in (5) costs at most the square root of the mean positive violation.

## 4. Boolean covariance

Draw $l$ uniform and $v,w$ independently uniform in $Y_l$. Define
$$
   C(v,w)=\mathbb E_{x\in X} f_0(x,v) f_0(x,w),\qquad
   D(v,w)=\mathbb E_{z\in Z} g_0(v,z) g_0(w,z).
$$
By the first part of (4), expansion in $v,w$ and independence of the full $x,z$ in the resulting average,
$$
             \tau\le\mathbb E CD+o(1)
                     \le \tfrac12\mathbb E(C^2+D^2)+o(1).        \tag{8}
$$

Put $U=T_v$, $V=T_w$ and $J=\mathbb E_i r_i(v)^2 r_i(w)^2$. We claim that both $|C|,|D|$ are at most
$$
                L-e+o(1),\qquad
       L=1-(U+V)/2,\qquad e=\tfrac14(U+V-2J).                 \tag{9}
$$
Here $0\le e\le 1/4$, since for $a,b\in[0,1]$ one has $0\le a+b-2ab\le1$. Also $e\le L/2$ by using $a+b-2ab\le 2-a-b$.

For $C$, take $\sigma$ the sign of $C$, allowing either sign at zero. Put $u=r_i(v), t=\sigma r_i(w)$. The two signs $f(x,v),\sigma f(x,w)$ on $X_i$ have disagreement probability at least $|u-t|/2$. Consequently
$$
      |C|\le \mathbb E_i (1-|u-t|-ut).
$$
For $d=|u-t|$ the inequality $ut\le1-d$ follows by expanding $(1-\max(u,t))(1+\min(u,t))\ge0$. Hence $d(3+ut)\le d(4-d)\le4$, giving
$$
                          d\ge (3+ut)(u-t)^2/4 .
$$
Substitution gives
$$
     |C|\le L-e+\tfrac14\mathbb E_i ut(2-u^2-t^2).
$$
The three cross averages of $ut,u^3t,ut^3$ vanish in absolute mean. To see the latter, for each $l$ let $\epsilon_l$ denote the supremum in (10) of lift reflections. For any $|b_i|\le1$,
$\mathbb E_{w\in Y_l}|\mathbb E_i b_i r_i(w)|\le\epsilon_l$
by using the sign of the inner average. Fix $v$ first for the first two terms and $w$ first for the third. The common sign $\sigma$ disappears inside the absolute value. This proves (9). The proof for $D$ is identical since at fixed $l$ the base labels are indexed bijectively by $i$ and the fibre means of $g$ are the same.

## 5. The scalar bound

We have
$$
   L^2=(1-U)(1-V)+(U-V)^2/4,\qquad
   (L-e)^2\le L^2-(7/4-U-V)e .
$$
Thus $\mathbb E L^2=1-2\tau+\mathbb E b_l^2/2+\mathbb E T_y^2/2$. By [lift reflections (11)](lift-reflections.md) we may use $U,V\le1-\tau$ in bounded expressions at a total cost $o(1)$, in particular $\mathbb E T_y^2\le\tau(1-\tau)+o(1)$.

For the loss, by symmetry and (9),
$$
 \begin{split}
 \mathbb E(7/4-U-V)e
   &=\tfrac12\mathbb E_{i,l,v,w}
      r_i(v)^2(1-r_i(w)^2)(7/4-U-V)\\
   &\ge\tfrac12\left[(3/4+\tau)\mathbb E a(1-a)
                     -\mathbb E b_l^2+W\right]-o(1).
 \end{split}                                                     \tag{10}
$$
For the second line bound $U$ by $1-\tau$. The cost for $V$ is exactly
$\mathbb E b_l^2-\mathbb E_{i,l,w}a_{il} r_i(w)^2 T_w$.
Write the subtracted term as $W$. We have
$$
      \mathbb E T_w^{3/2}
      =\mathbb E_{i,l,w}r_i(w)^2\sqrt{T_w}
      \le\sqrt{W}\sqrt{\mathbb E r_i(w)^2/a_{il}} \le\sqrt W .
$$
Take the quotient zero when $a_{il}=0$. Its expectation is at most one by averaging at fixed $i,l$. The second derivative of $z^{3/2}$ is at least $3/4$ on $(0,1]$. Subtracting $3z^2/8$ therefore gives a convex function on $[0,1]$. Jensen followed by squaring yields
$$
          W\ge \tau^3+\tfrac34\tau^{3/2}
                                (\mathbb E T_w^2-\tau^2).
$$

Suppose a subsequential limit $t$ of $\tau$ is at least $37/100$. We can use $\sqrt\tau\ge3/5$ and $\tfrac34\tau^{3/2}\ge4/25$ for late boards on this subsequence. Combining (6)–(10), the coefficient of $\mathbb E T_w^2$ remaining after the last estimate is $1/2-2/25>0$. Thus we can use $\mathbb E T_w^2\le\tau(1-\tau)+o(1)$ there. We obtain
$$
  0\le 1-\tfrac52 t-\tfrac12 t^2+\tfrac25 t
    -\tfrac12\left[(3/4+t)t^2/(1-t)+t^3+
                                    \tfrac4{25}t(1-2t)\right].   \tag{11}
$$
This rational function is strictly decreasing on $[0,1)$, as seen by combining the linear and quadratic terms separately. At $t=37/100$ its value is $-581/3600000$. This proves (2).

## 6. Checks

[DATA] [Checker](code/check_codex_lift_covariance.py) used exact fractions. It checked the scalar inequality and expansion on 20474 sign-pair histograms with fibre size through 24 and (5)–(7) on 1595 feasible two-by-two arrays of multiples of $1/12$. The two endpoint families in §4 had matching means but independent internal permutations. There were 80 such array tests, 1400 same-fibre pairs, 1140 base pairs and 19950 full pairs, retaining the finite absolute correlation errors, the signed excess in the $U$ cutoff and the full covariance contraction. The endpoint value in §5 was computed independently from the separate source and loss terms. These tests are arithmetic checks. They do not prove the passage from small counts to (4).

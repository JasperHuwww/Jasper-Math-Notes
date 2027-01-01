# A first harmonic with both signs balanced

[PROOF, provisional hand proof] Use [cycle projections §§1–4](cycle-projections.md). The six-slot observation and the zero-mode test come from the [Round 8 signed-structure report §3](literature/round8/03-signed-structure.md). We checked them on the doubled words including repetitions. Here we retain the **two separate sign masses** on a changing cycle and the active mass on the other cycles. We also spend the zero-change surplus before discarding pairs with four or more changes.

## 1. Statement

Let $N$ be the number of unordered monochromatic four-sets using at most seven letters in a two-colouring of a full Latin table. Write $c_X=s_X+(s_Y+s_Z)/2$, $s_{xt}$ for the number of doubled transitions of the ordered row pair and $z=\Pr(s_{xt}=0)$. The diagonal has negligible mass. For $0\le W\le1$ symmetric put $\omega=\mathbb E W$, $z_W=\mathbb E W1_{s_{xt}=0}$ and $b_W=\mathbb E W1_{s_{xt}\le2}$. Let $l_{xt}$ be the longest relative cycle length divided by $n$.

At $N=o(n^2)$ put $h=41/400$. Then
$$
\begin{aligned}
 \Lambda_0(W)&\ge z_W/4+\mathbb E W1_{s_{xt}=2}(1-l_{xt})/9-o(1),\\
 \Lambda_1(W)&\ge z_W/4+h(b_W-z_W)-o(1),\\
 \Lambda_1(1)&\ge h(1+c_X/2)+(1/4-2h)z-o(1)
                  \ \ge\ h+(1/4-h)c_X/2-o(1).                       \tag{1}
\end{aligned}
$$
In particular $\Lambda_1(W)\ge h(2\omega-1)_+-o(1)$. At **one** choice of row axis a fixed gap below $41/400$ for the unweighted host number forces $\Omega(n^2)$ actual monochromatic four-sets in every two-colouring. No general gap for this parameter is assumed.

If $\Lambda_0(1)=o(1)$ as well as $N=o(n^2)$, then almost every relative permutation has a cycle of length $(1-o(1))n$. In this case even the projection onto the **first sine and cosine of a longest cycle only**, with no constants, has unweighted host number at least
$$
            \frac{8}{\pi^2}\left(1-\frac23\sin(3\pi/8)\right)^2-o(1)
                  >.1195-o(1).                                    \tag{2}
$$

## 2. A changing cycle

On the doubled cyclic word use
$$
 U_i=(-1)^iX_i(1-2\,1_{X_{i-1}=X_i=X_{i+1}}),\qquad
 D_j=(X_{2j}-X_{2j-1})/2.
$$
Thus $D_j$ is zero or $U_{2j}$. In any three successive pairs with all six $U_i$ constant, at least one $D_j$ is nonzero. Otherwise within each equal pair exactly one index is the centre of a constant triple. Adjacent centres give a transition, and centres two apart force the intervening centre, so three centres cannot fit. This argument uses a periodic extension and covers short cycles. In particular on a cycle with constant doubled $U$ at least a third of the positions are active, even for arbitrarily many such cycles.

For all but $o(n^2)$ pairs the global mean of $D$ tends to zero and $\mu=\mathbb E |D|=1/2+o(1)$, by line balance and [three Gram matrices (7)](three-gram.md). When the even restriction of $U$ is constant on each cycle, the squared cycle-constant projection is at least $\mu^2$ by testing with these constants. At $s_{xt}=2$ only one cycle can carry transitions. This already proves the first inequality of (1) by testing on the actual rows, since on the unchanged cycles the squared means are at least $1/9$. Dropping a single global constant has negligible mean cost.

We prove the second bound by taking any sequence of typical pairs with two changes. Pass to limits as needed. If the changing cycle occupies a vanishing fraction, Cauchy on the others gives energy at least $1/4-o(1)$. Otherwise take its limiting fraction $r>0$ and suppose its even restriction changes. Reverse all signs if necessary so the positive interval occupies fraction $(1+u)/2$, $0\le u\le1$. Centre the circle coordinate $\theta$ there. On this cycle alone let $q$ be the limiting active proportion and $m_0$ the limiting mean of $D$. The active density on the circle is between $1/3$ and one in the limit. Indeed on every arc the count is between a third of its length in slots minus an absolute constant and the length itself, by disjoint three-slot windows away from the two changes. One can extract a limit by uniform convergence of the interpolated cumulative counts. In particular
$$
               0\le a:=1-q\le2/3,\qquad |u-m_0|\le a .
$$

Write $J$ for the limiting average of $D\cos\theta$ on the cycle. Were every slot active, it would equal $(2/\pi)\cos(\pi u/2)$. The positive and negative intervals have inactive masses $(a+u-m_0)/2$ and $(a-u+m_0)/2$. Since inactive density is at most $2/3$, the largest loss at each sign is obtained by filling a centred interval at that density around $0$ or $\pi$, respectively. Indeed the signed cosine decreases with distance from the respective centre. Integration and the sine addition formula give
$$
 J\ge \frac2\pi\left(\cos(\pi u/2)-
              \frac23\sin(ka)\cos(k(u-m_0))\right),
                   \qquad k=3\pi/4.                                 \tag{3}
$$
For example a mass $d$ at density $2/3$ costs $(2/(3\pi))\sin(3\pi d/2)$ on its interval.

## 3. Paying for the other cycles

Let $m=|m_0|$. Replacing $m_0$ by $m$ in (3) can only decrease the right side. If $u<m$ further replace $u$ by $m$, again decreasing it. We may thus put $u=m+v$ with $0\le v\le a$ and $0\le m\le1-v$ in the resulting lower bound.

Use
$$
      A=769/1800,\qquad B=431/1800,\qquad
             A+B=2/3,\quad A/2-1/9=41/400.
$$
The limiting projected energy on the cycle is at least $m^2+2J^2\ge m^2+4J/5-2/25$. By the scalar estimate in §4 this gives
$$
              m^2+2J^2 \ge A q-Bm-1/9.                            \tag{4}
$$
The active mass outside this cycle is $w=1/2-rq$. Since the global signed mean vanishes, $w\ge rm$. On each other cycle the absolute mean equals its active proportion. Their total energy is at least $2w/3-(1-r)/9$ by squaring the difference from $1/3$. Consequently the total is at least
$$
 r(Aq-Bm-1/9)+(A+B)w-(1-r)/9
              =h+B(w-rm)\ge h .
$$
This proves the required pair assertion, including $r=1$. The subsequence proof gives the bound uniformly on pairs with both balance errors tending uniformly to zero.

## 4. Scalar estimate

Here is an elementary verification of the lower bound used in (4). It suffices to show
$$
 F=m^2+Bm+7/225-A+Aa+
   \frac8{5\pi}\cos(\pi(m+v)/2)-\frac{16}{15\pi}\sin(ka)\cos(kv)\ge0,
 \quad 0\le v\le a\le2/3,\quad 0\le m\le1-v.                         \tag{5}
$$
All decimals below are outward bounds. The endpoint arithmetic is also checked with rational Taylor intervals in [the checker](code/check_codex_harmonic_balance.py).

For $v\ge1/3$ minimize at $a=v$, since $F_a=A-(4/5)\cos(ka)\cos(kv)>0$. For $v\ge1/2$ the derivative along $a=v$ at fixed $m$ is
$$
  A-(4/5)\sin(\pi(m+v)/2)-(4/5)\cos(3\pi v/2)>0 .
$$
It remains in this case to take $1/3\le v\le1/2$. Here $F(m,v,v)$ is jointly convex. Its Hessian is $\operatorname{diag}(2,D)-c\mathbf1\mathbf1^\top$ with
$$
 c=(2\pi/5)\cos(\pi(m+v)/2)\le1.09,\quad
 D=(6\pi/5)\sin(3\pi v/2)>2.66.
$$
In particular $c(1/2+1/D)<1$. At $(m,v)=(.20064,.39066)$ its value exceeds $.00043$ and both first derivatives have magnitude below $.00001$. The supporting plane is positive throughout.

For $0\le v\le1/3$ relax $v\le a$ to $0\le a\le2/3$. Minimize the $a$ and $m$ terms separately. The former has an interior minimizer with $\cos(ka)=5A/(4\cos(kv))$. The latter has second derivative $2-c>0$. Its minimizer is zero until $v_0=(2/\pi)\arcsin(5B/4)$, then interior with $2m+B=(4/5)\sin(\pi(m+v)/2)$. Indeed at $m=1/6$ the derivative is positive even at $v=1/3$, so $m<1/6$. We have $.19<v_0<.20$.

Up to $v_0$ the derivative of the minimized function is
$$
            (4/5)(\sin(ka)\sin(kv)-\sin(\pi v/2))\ge0.
$$
Here $\cos(kv)>.89$, so $\sin(ka)>.79$, and $\sin(kv)\ge .95 k v$ by the cubic Taylor bound. From $v_0$ to $1/3$ the minimized function is concave. The minimized $m$ part has second derivative $-2c/(2-c)<-1.58$ since $m+v\le1/2$. The minimized $a$ part has second derivative at most its partial second derivative in $v$, namely
$$
       (3\pi/5)\sqrt{\cos^2(kv)-(5A/4)^2}<1.41
$$
using $\cos(kv)<.91$. It suffices therefore to check $v=0$ and $1/3$. At $(v,m,a)=(0,0,.428)$ the value exceeds $.008$ with positive $m$ derivative and absolute $a$ derivative below $.001$. At $(1/3,.16,.304)$ it exceeds $.0038$ with both partial derivatives in $m,a$ below $.001$ in absolute value. Convexity at fixed $v$ gives positivity by the two supporting planes. This proves (5).

## 5. Averaging and the zero-mode case

Use the full row signs as the input in the host quadratic form. [Cycle projections (4)](cycle-projections.md) gives
$$
 \mathbb E(s_{xt}-2)_+=2z-c_X+o(1),\qquad
       b_W\ge\omega-z+c_X/2-o(1)
$$
by evenness. Hence
$$
 \Lambda_1(W)\ge h(2\omega-1+c_X/2)+(1/4-2h)z_W-o(1)
$$
since $z-z_W\le1-\omega$. At unit weight use $z\ge c_X/2-o(1)$ to conclude (1). In particular even the original Round 8 pair estimate $2/(3\pi^2)$ gives that same coefficient for **all** pairs on average, by spending the extra projection of zero-change pairs.

If $\Lambda_0(1)=o(1)$ then $z,c_X$ and $\mathbb E(s_{xt}-2)_+$ all vanish. The first bound in (1) now forces the claimed longest cycle on almost all pairs. Moreover $S=o(1)$ and $\|L_X\|_F^2=o(n^3)$, since $|L_X(x,t)|\le\min(2s_{xt},2n)$ and the mean of the excess above two tends to zero. This also supplies the hypotheses of [cycle projections §7](cycle-projections.md) for its incident energy cap, and for its three-board cap when two axes qualify.

On almost all pairs the changing cycle must be this longest cycle, since the total projection on constants is negligible, and any other cycles have total length $o(n)$. On it $q=1/2+o(1)$ and $m=o(1)$. In the limit (3) then has $0\le u\le1/2$. Its right side is minimized at $u=0$. Indeed its derivative is
$$
            -\sin(\pi u/2)+\sin(3\pi/8)\sin(3\pi u/4)\ge0,
$$
since the ratio of the two sines with variable arguments decreases to $\sin(3\pi/8)/\sin(\pi/4)$ in the order larger argument over smaller. This follows by the monotonicity of $x\cot x$ on $(0,\pi)$. Squaring and using just the cosine in the centred coordinate proves (2). The projection in (2) is fixed by the host, since the centring only rotates the span of the two harmonics.

# A cubic error estimate for horizontal independent sets

[Provisional hand proof using [horizontal pencils §§1–3,6](../horizontal-pencils.md), in particular the vanishing cubic moment at a maximum. This improves the loss in §5 of that note. It applies to the actual independent-set density, beyond the relaxation of [horizontal polar §3](horizontal-polar.md).]

The later [mixed-projection argument (24)](horizontal-match.md) strengthens these bounds to $\lambda_p^\infty<1/(2p-1)$ for every odd prime. It uses the pointwise line estimate and the interpolation method here.

## 1. Result and inputs

Fix an odd prime $p$. For the limiting independence ratio $x=\lambda_p^\infty$ of [horizontal squares (1)](../horizontal-squares.md) we obtain
$$
          \boxed{\quad\lambda_3^\infty<23/100,\qquad
       (p+1)\lambda_p^\infty\le 1-\frac{12+8\sqrt{2}+o(1)}p
                                        \quad(p\to\infty).\quad}      \tag{1}
$$
There is a finite formula at each prime in §4. The order of limits is first dimension tending to infinity for a fixed prime, then the prime tending to infinity. A uniform positive improvement for each prime does not resolve vanishing at a fixed prime.

Write $N=p^m$. Take a maximum independent set $S$, indicator $f$, density $x_m$. Put $g=f-x_m$. Let $A$ denote horizontal averaging **including** the zero step, and let $T=-pA$. Use the uniform inner product. On mean-zero functions the spectrum of $T$ is contained in
$$
                \{-1,1\}\cup[-1/p,1/p],
$$
by the central frequency computation of [horizontal polar §3](horizontal-polar.md), since the rank of an alternating form is even. Let $F$ be the projection of $g$ to eigenvalue one. We use the BES session's result $\mathbb E F^3=o(1)$ for this sequence. At three it is zero even without maximality. We do not use its fourth-moment estimate.

Put $R=g-F$, $w=\|R\|_2^2$, and write $w_s$ for the squared norm of the component of $R$ at eigenvalue $s$. Thus
$$
    \sum_s w_s=w,\qquad
    \sum_s(1-s)w_s=\langle g,(I-T)g\rangle
                =x_m(1-(p+1)x_m+p/N).                               \tag{2}
$$
Indeed $Af=1/N$ on $S$. We also have
$$
                     0\le Af\le 1/(p-1).
$$
For each base vertex the $N-1$ nonzero steps partition into $(N-1)/(p-1)$ lines through it, and each line is a clique. Off $S$ at most one neighbour is chosen per such line. These claims are pointwise.

Expanding $F=g-R$ and using $g^2=(1-2x_m)g+x_m(1-x_m)$ gives
$$
  x_m(1-x_m)(1-2x_m)
        \le 3(1-x_m)w-3w^2/x_m+\mathbb E R^3+o(1).                   \tag{3}
$$
Here $\mathbb E gR=w=\mathbb E fR$ and $\mathbb E fR^2\ge w^2/x_m$. This last term improves the final numerical bound at three.

## 2. Interpolating bounded approximations

The problem is that $R$ need not be uniformly bounded. For a parameter $a$ use the mean-zero approximations
$$
   R_0=g-[aI+(1-a)T]g,\qquad
   R_k=g-T^k(I+T)g/2\quad(k\ge1).
$$
All annihilate the $F$ component. Up to an irrelevant minus sign the residual multiplier of $R-R_k$ on $R$ is
$$
 q_0(s)=a+(1-a)s,\qquad q_k(s)=s^k(1+s)/2\quad(k\ge1).
$$
Take any increasing, unbounded list $B_k$ with $R_k\le B_k$ pointwise and $B_0>0$. With $B_{-1}=0,\ R_{-1}=0,\ q_{-1}=1$, we claim
$$
 \mathbb E R^3\le\sum_s L(s) w_s,\qquad
 L(s)=\sum_{k\ge-1}(B_{k+1}-B_k)
           [q_k(s)^2+q_k(s)q_{k+1}(s)+q_{k+1}(s)^2].                 \tag{4}
$$
Interpolate between consecutive approximations. At $t=(1-u)B_k+uB_{k+1}$, the corresponding convex combination is at most $t$. Thus the squared positive part of $R-t$ has mean at most the squared residual norm of that combination. Integrate with $3\,dt$, using $z_+^3=3\int_0^\infty(z-t)_+^2\,dt$. The integral of the squared linear multiplier gives exactly (4). The signed cross term is essential, especially at $s=-1$.

Here are the envelopes we will use. For $0\le a\le1$,
$$
\begin{aligned}
 R_0 &\le (1-a)\big[p/(p-1)-(p+1)x_m\big],\\
 R_1 &\le 1-x_m+\tfrac p2\big[(p-1)x_m+1/N\big],\\
 R_k &\le 1-x_m+C_m p^k\qquad (k\ge2),\\
 C_m &=\tfrac12\max\{p/(p-1)-(p-1)x_m,\ 1/(p-1)+(p-1)x_m\}.
\end{aligned}                                                       \tag{5}
$$
The first bound uses $f+pAf\le p/(p-1)$ for $N\ge p^2$. For the next two put $D=(I+T)g/2$, so $AD=(Af-pA^2 f+(p-1)x_m)/2$. Its absolute value is at most $C_m$. For $R_1=g+pAD$ keep $Af=1/N$ on $S$. Off $S$ the unit drop in $g$ dominates the possible increase $p/(2(p-1))$ in the upper bound. The last estimate follows from the contraction of $A$ in supremum norm.

Below we state limiting upper envelopes, allowing a vanishing addition $\eta_m(1+p^k)$ on each $B_k$ to ensure the actual bounds. This changes every $L(s)$ by $O_p(\eta_m)$ uniformly on the residual spectrum. Indeed at $-1$ all $q_k$ with $k\ge1$ vanish, and elsewhere $|q_k|\le p^{-k}$ for $k\ge1$. Thus no unbounded error is passed through (4).

## 3. Three

Suppose $23/100\le x\le1/4$. The upper endpoint follows from (2). Take $a=0$ and use
$$
      B_0=.58,\qquad B_1=1.5,\qquad B_k=.77+.52\cdot3^k\quad(k\ge2).
$$
These are valid in (5) with the limiting convention. For $s=-1$ the first three multipliers are $1,-1,0$, so $L(-1)=B_1=3/2$. For $|s|\le1/3$ take absolute values and bound by the expression at $s=1/3$. The interval ending at $B_0$ contributes $.58(13/9)$ and the next interval contributes $.92(19/81)$. The rest contributes at most
$$
      \frac{52}{81}\left(\frac{5.45-1.5}{9}+\frac{.52}3\right),
$$
since $\sum_{k\ge2}(.52)(3-1)3^k 3^{-2k}=.52/3$. The total is $52729/36450<3/2$. Thus $\mathbb E R^3\le(3/2)w+o(1)$.

Take a subsequential limit $y$ of $w/x_m$. By (2), $0\le y\le(3/2)(1-4x)$. From (3),
$$
             (1-x)(1-2x)\le[3(1-x)+3/2]y-3y^2 .
$$
The right side is increasing over the allowed interval since $y\le .12$. Substitute its upper endpoint and write $t=1/4-x\in[0,1/50]$. The left side minus that upper bound is
$$
                     3/8-(41/2)t+92t^2\ \ge\ 9/5000>0 .
$$
This contradiction proves the strict bound at three. The identity used for the cubic input is finite, so the argument also applies to arbitrary sequences of independent sets at three.

## 4. General odd primes

For $p\ge5$ let $a=1-1/\sqrt2$. Take
$$
          B_0=2,\qquad B_1=(p+1)/2,\qquad
          B_k=1+C p^k\quad(k\ge2),\qquad C=\frac p{2(p-1)} .
$$
These bounds follow from (5) since $x\le1/(p+1)$, with the same limiting convention. With $b=2a-1$ we have
$$
                L(-1)=L_-:=B_0(1+b)+B_1 b^2 .
$$
For $|s|\le1/p$ use the upper bound at $s=1/p$. Put $u=a+(1-a)/p,\ v=(1+1/p)/2$. Then
$$
\begin{aligned}
 L(s)\le L_+={}& B_0(1+u+u^2)
      +(B_1-B_0)(u^2+uv/p+v^2/p^2)\\
       &+v^2(1+1/p+1/p^2)\left((B_2-B_1)/p^2+C/p\right).
\end{aligned}
$$
The final term sums the geometric tail. Set
$$
             M_p=\max\{(3+L_-)/2,\ (3+L_+)/(1-1/p)\}.
$$
Using (2)–(4) and dropping the negative quadratic term in (3) yields, when $x>0$,
$$
        (1-x)(1-2x)\le M_p(1-(p+1)x).
$$
In particular
$$
            (p+1)x\le1-\frac{p(p-1)}{(p+1)^2 M_p}.                    \tag{6}
$$
It holds trivially as well when $x=0$. As $p$ grows, $M_p/p\to\max\{b^2/4,a^2/2\}=a^2/2$. The reciprocal is $12+8\sqrt2$. This gives (1). The coefficient describes this choice of approximations. No optimality claim is made.


## 5. Checks and dependency boundary

[Exact checker](check_horizontal_cube.py) evaluates (4) at $-1,-1/3,0,1/3$ for the limiting envelopes, giving respectively $3/2,47507/72900,29/50,52729/36450$. It checks the scalar margin and the geometric sum. On the horizontal graph for $p=3,m=4$ the checker builds all 4,782,969 directed positions including self steps. Its greedy independent set has 3,438 of the 59,049 vertices. This is a test input, not a maximum claim. All five possible eigenvalues on mean-zero vectors occur on this input. The polynomial $T(1+T)(9T^2-1)/16$ projects exactly to eigenvalue one in this dimension. Integer arithmetic gives a zero cube, the residual identity in (2) and the cubic inequality (3). The example is below the asymptotic contradiction regime. The analytic implication uses §3.

For transferring (1) to class-at-most-two groups of exponent $p$, the assumptions and external inputs of [horizontal squares](../horizontal-squares.md) remain. In particular the numerical conclusion at three concerns a single matched orientation when applying that reduction. The bound at three is a direct graph conclusion without those transfer inputs. A subcubic threshold of zero still requires a new argument.

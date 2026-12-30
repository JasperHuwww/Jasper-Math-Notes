# A direct radius bound from a one-sided variation

Local proof, 2026-12-27. This proves (5) in [the integrated estimate](sharp-slicing-constant.md) using the existing real energy inequality and qualitative profile convergence. It replaces the use of quantitative Hausdorff–Young stability there.

## 1. Hypotheses

Write $u\to\infty$, $v=\log\log u$, $\Delta=v/u$, $g(x)=\pi^{-1/2}e^{-x^2}$ and $\kappa=4/(3\sqrt3)$. Let $F$ be an even decreasing probability density supported on $[-D,D]$, with $F\to g$ in $L^1$. Put $f=F^{3/4}$. Assume
$$
 \mathcal E_{\mathbb R}(f)\ge\kappa-O(\Delta).
$$
Then
$$
 \boxed{ D\ge(1-o(1))\sqrt{\log u}. } \tag{1}
$$
This part does not need an upper bound on the diameter. If also $D=O(\sqrt{\log u})$ and $U$ is a probability density supported on the same interval with $\|U-F\|_1=O(\Delta)$, then
$$
 -\int U\log U\le\tfrac12\log(\pi e)+o(1). \tag{2}
$$
In the application $F=s\bar\tau^*(s\,\cdot\,)$, $U=s\sigma^*(s\,\cdot\,)$, $D=p^2/(4s)$, with the hypotheses from [the integrated estimate, (4)](sharp-slicing-constant.md). The entropy on the left of (2) is $H(\sigma)-\log s$.

## 2. A lower bound propagating from a third of the radius

Use an even representative of $f$, nonincreasing and right continuous on the positive half-line. For $r>0$ put $h=1_{[r,r+1]}$ and let $J_r$ be the four-linear energy with $h$ in one slot and $f$ in the other three. Uniformly in $r$,
$$
 J_r\le\kappa\int h f^{1/3}+O(\Delta^{1/4})
       \le\kappa f(r)^{1/3}+O(\Delta^{1/4}). \tag{3}
$$
To see this, for $0<t\le1$ use $(a+b)^{4/3}\le a^{4/3}+\tfrac43 a^{1/3}b+b^{4/3}$ for $a,b\ge0$, by integrating the subadditivity of the cube root. Thus
$$
 \begin{aligned}
 \kappa-O(\Delta)+4tJ_r
   &\le\mathcal E_{\mathbb R}(f+t h)\\
   &\le\kappa\left(1+\tfrac43 t\int h f^{1/3}+t^{4/3}\right)^3\\
   &\le\kappa+4\kappa t\int h f^{1/3}+O(t^{4/3}).
 \end{aligned}
$$
The second step is the [real sharp inequality](sharp-slicing.md) and the last uses $\int h f^{1/3}\le1$ by Hölder. Choose $t=\Delta^{3/4}$.

On the equation $x+y=z+w$, take $x\in[r,r+1]$ and both $z,w\in[x/3,x/3+1/2]$. Then $|y|,|z|,|w|\le r/3+2$. Positivity and monotonicity give
$$
 J_r\ge\tfrac14 f(r/3+2)^3 . \tag{4}
$$
The fixed point of the map $r\mapsto r/3+2$ is $3$. Centering the estimates there avoids any accumulated error in the quadratic exponent.

Fix $0<\epsilon<1$ and choose $A>3/4$ so close to $3/4$ that $A(1-\epsilon)^2/3<1/4$. Choose $B>0$ large enough that $e^{8B}\ge(8\kappa)^3$. We claim that for a sufficiently large fixed $R_0>3$, and all sufficiently large $u$,
$$
 f(r)\ge\exp\big(-A(r-3)^2+B\big)
 \quad\text{for } R_0\le r\le(1-\epsilon)\sqrt{\log u}. \tag{5}
$$
Choose $R_0$ so the right side is at most $g(r)^{3/4}/2$ for all $r\ge R_0$, possible since $A>3/4$. On the fixed interval $[R_0,3R_0-6]$ the claim follows from uniform convergence there. Indeed $L^1$ convergence of monotone densities to a continuous limit gives pointwise convergence away from zero by bracketing with interval averages, and then uniform convergence on compact subintervals by a finite mesh.

For the induction step suppose (5) holds at $r'=r/3+2$. Then
$$
 f(r')^3\ge\exp\big(-A(r-3)^2/3+3B\big)
       \ge e^{3B}u^{-A(1-\epsilon)^2/3}.
$$
This dominates the error in (3) by a factor tending to infinity, uniformly in the whole range. Consequently (3)–(4) imply
$$
 f(r)\ge(8\kappa)^{-3}f(r')^9
 \ge(8\kappa)^{-3}\exp\big(-A(r-3)^2+9B\big).
$$
This implies (5) at $r$. Induct on the successive intervals with endpoints $3+3^j(R_0-3)$, stopping at the desired radius. The constants and the threshold for $u$ are independent of the number of steps. Positivity in (5) proves (1).

## 3. Second moment and entropy

Write $\epsilon(R)=\int_{|x|>R} F(x)\,dx$. As in [the earlier tail estimate, (10)](sharp-slicing-next-term.md), the real energy of the part supported inside $[-R,R]$ is at most $\kappa(1-\epsilon(R))^3$, and any other tuple needs two coordinates outside $[-R/4,R/4]$. Young on each such pair gives
$$
 \epsilon(R)\le C\big(\Delta+\epsilon(R/4)^{3/2}\big)
$$
with fixed $C$. Choose $R_1$ sufficiently large. Convergence to $g$ makes $C\sqrt{\epsilon(R_1)}\le1/64$ for all late terms. For $R\ge4R_1$ the second term is thus at most $\epsilon(R/4)/64$, and iteration yields
$$
 \epsilon(4^jR_1)\ll64^{-j}+\Delta .
$$
For $|x|\ge4^J R_1$, summing over these annuli up to the support endpoint gives a contribution to the second moment at most $O_{R_1}(4^{-J})+O(\Delta D^2)$. The second term tends to zero. First taking $u\to\infty$ and then $J\to\infty$ gives $\int x^2 F(x)\,dx\to1/2$. Replacing $F$ by $U$ changes the moment by $O(\Delta D^2)=o(1)$. Now comparison with $g$ by nonnegative relative entropy proves (2).

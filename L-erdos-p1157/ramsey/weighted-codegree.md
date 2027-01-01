# A degree-weighted third moment for the anchored hole problem

[PROOF, provisional, priority independent review] We prove the weighted obstruction in [adjacent holes §1](adjacent-holes.md) at the smaller threshold
$$
       d=.367,\qquad \lambda=1-2d=.266,\qquad L=\lambda(1-d)-d^2=.033689 .
$$
The degree hypotheses are one-sided. The reduction from two changes, the prescribed axes and the preparation transfer are in §§5–6 of that note. We use its §§2–3 but do not use its §4 or the scalar argument of [common column](common-column.md).

## 1. Column profiles and a cap on actual degrees

Assume a sequence as in adjacent holes §1 with these new constants. Write $r_y=\mu(N(y))$ and $\rho_x=\nu(N(x))$. Orient the two parts so that $\int\rho^2\le\int r^2$. Ignore $o(1)$ mass of columns to make $r_y\ge d-o(1)$ and the incident bad mass $o(1)$ uniformly. For each remaining $y$ use the profiles $p_y,q_y$ of adjacent holes §3, averaging the two hole indicators over the good edges at $y$. For the moment abbreviate them by $p,q$, and put $r=r_y$, $A_y=\int p^2$, $B_y=\int q^2$. The cap (2) there uses $3d>1$ and remains valid. The estimates (3)–(6) there give, with uniform additive $o(1)$ errors,
$$
  A_y\ge\frac{d^2}{1-r},\quad
  B_y\le d-\lambda+L/r,\quad
  \lambda(A_y-B_y)\le\int qg,\qquad
  g=(\lambda(1-q)-F^*p)_+,\quad \int g\le L.
$$
Here $1-r\ge d-o(1)$ from the row side of the hole. For $l_t=\mu(N(t)\setminus N(y))$ we have $l_t\ge d-r+r q(t)$ in mean negative error, and $\int q(t)(l_t-\lambda)_+=o(1)$. Thus $\int(q-\lambda/r)_+=o(1)$ by restricting first to $q>\lambda/r$. The boundedness of $g$ gives
$$
             \frac{d^2}{1-r}\le d-\lambda+2L/r+o(1).
$$
The left side increases and the right side without error decreases. At $M=.458$ the left exceeds the right by $1937/4964720$. Therefore almost all columns have $d-o(1)\le r\le M$. We do not need a cap on every vertex.

For two good columns write
$$
 u_{yt}=\mu(N(y)\cap N(t)),\qquad k=k_y(t)=u_{yt}/r_y,\qquad
 b=b_y(t)=(r_t-d)/r_y .
$$
We have $q+k\le1$ in mean positive excess by the anchoring at $x$, as in common column §2. Also $0\le b\le1/4$ up to $o(1)$ since $4(M-d)<d$. The exact identity $l_t=r_t-r_y k$ and the cap on $Fq$ on $X\setminus N(y)$ give
$$
       r_y\int q_y(t)(k_y(t)-b_y(t))\,d\nu(t)
       =d^2-\int q_y(t)l_t\,d\nu(t)
       \ge r_y\lambda-L-o(1).                                      \tag{1}
$$
This keeps the degree of the second column inside the charge. The equality uses $\int q_y=d$ and integrates over every $t$. Restricting to good $t$ changes the result only by $o(1)$.

## 2. A symmetrized cubic moment

For any Boolean bipartite graph on probability spaces, restrict both columns to any common measurable set on which their degrees are at least $d>0$. With the **original** column measure on that set,
$$
              \iint r_y(k_y(t)-d)^3\,d\nu(y)d\nu(t)\ge0.            \tag{2}
$$
To prove it write $r=r_y$, $s=r_t$, $u=u_{yt}$ and $D=u-rs$. Then
$$
      \frac12\left(\frac{(u-rd)^3}{r^2}+
                    \frac{(u-sd)^3}{s^2}\right)
                        \ge \frac{D^3}{rs}.
$$
For $D\ge0$ use $u-rd,u-sd\ge D$ and the arithmetic-geometric mean inequality. For $D<0$, $u-rd\ge(d/s)D$ since $u\ge0$. Thus the first summand before averaging is at least $D^3/(rs)$ by $d^3\le rs^2$, taking care with its sign. Interchange $r,s$ for the other. Finally $D$ is the Gram kernel of $F(\cdot,y)-r_y$ in $L^2(\mu)$. The integral of $D^3/(rs)$ is the squared norm of the mean of the third tensor powers divided individually by $r_y$. This proves (2). For the good columns of §1 use $d-o(1)$ first, then replace it by $d$ at additive cost $o(1)$.

## 3. Averaging the scalar comparison

For $0\le k,q$, $k+q\le1$, $0\le b\le1/4$, we have
$$
      q(k-b)+.2 b k+.992(k-d)^3
                 \le .3481 k+.2512 q-.0462.                       \tag{3}
$$
For an exact check, the difference right minus left is separately affine in $q,b$. Set $q=f(1-k)$ with $f=0,1$ and $b=0,1/4$. For each of the four cubics $P(k)$ split $[0,1]$ into 32 equal intervals $[u,v]$. Its cubic Bernstein coefficients there are
$$
       P(u),\quad P(u)+P'(u)/96,\quad P(v)-P'(v)/96,\quad P(v).
$$
The least of the 512 rational coefficients is $311728519/1500000000000>0$. This computation and the constants below are in [check_weighted_codegree.py](check_weighted_codegree.py). The program also checks (2) on 220 finite examples with nonuniform column weights.

Use (3) with the weight $r_y$ and integrate in both good columns. Clipping $q$ to $1-k$ and $b$ to its interval costs $o(1)$ by §1 and bounded derivatives. Write $a=\int r$ and $E=\int r(r-d)$ over all columns. Up to additive $o(1)$,
$$
 \begin{split}
   \iint r_y k &=\int\rho^2\le da+E,\qquad
   \iint r_y q=da,\\
   \iint r_y b k
     &=\iint (r_t-d)u_{yt}/r_y
          \ \ge\ (d/M) E .
 \end{split}
$$
Indeed $r_t-d$ has negligible negative part, $r_y\le M$ on the retained set, and $\int u_{yt}\,d\nu(y)=\int_{N(t)}\rho_x\,d\mu(x)\ge d r_t-o(1)$. No reweighting by the selected holes occurs in this last lower bound. Equations (1)–(3) imply
$$
        H a-L\le (.3481-.2d/M) E+o(1),\qquad
        H=\lambda+.0462-(.3481+.2512)d .
$$
Now $a\ge d-o(1)$ and $E\le M(a-d)+o(1)$. The coefficient of $E$ is positive, while
$$
       H-.3481 M+.2d=.0062271>0,\qquad Hd-L=.0001692823>0.
$$
This contradicts the preceding inequality and completes the proof.

## 4. Interpretation

With the four mean degree shortfalls of [adjacent holes §5](adjacent-holes.md) now taken below $.367$, the two specified shifts give a positive total success probability. In particular its §6 transfer under the moment products works at $\liminf |T|/n^2\ge .367$. The cap in §1 is a consequence under a hypothetical failure and is not a hypothesis. The interval from $1/3$ to $.367$ remains undecided by this argument. The general density-only bound in [cyclic rows](cyclic-rows.md) is a different result.

# A cut test on one strip controls the fourth moment of a different shadow

[PROOF, provisional hand proof for audit] This comparison is finite, uses only one orientation of actual boxes and has no density hypothesis. In the half regime it permits testing the two centre signs on **either of the other shadows** at a cut scale. No singular vector estimate is needed for the transfer.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square of order $n$. Use indicators $F(x,s),H(z,s)$ and signs $f=2F-1,h=2H-1$, with $s\in Y$. Let $S\subseteq Y$, $\rho=|S|/n$. All sums use full denominators. Write
$$
 \begin{split}
 \beta&=\sup_{|a|,|b|\le1}\left|\mathbb E_{z,d} h(z,d)1_S(d)a(z)b(d)\right|,\\
 c_{sd}&=\mathbb E_x f(x,s)f(x,d),\qquad
 D_4(f1_S)=\mathbb E_{s,d}1_S(s)1_S(d)c_{sd}^2,\\
 \mu(x)&=\mathbb E_s 1_S(s)f(x,s).
 \end{split}
$$
Thus $\beta$ is at most four times the normalized rectangle cut norm of $h1_S$ and at most $\sqrt\rho\,\|h1_S/n\|_{\rm op}$. The fourth moment is the sum of fourth powers of the singular values of $f1_S/n$ by matrix multiplication.

Write $T_s z=x$ at $(x,s,z)\in E$. Include repetitions in
$$
 Q_Z(S)=\sum_{z;\ s,d\in S:\ H(z,s)H(z,d)=1}
                        F(T_s z,d) F(T_d z,s).
$$
The distinct-label count is at most $12N$ by the actual box count in [sampled angles §1](sampled-angles.md), and the rest costs at most $n^2$. Then
$$
 \boxed{\quad D_4(f1_S)+\mathbb E_x\mu(x)^2
            \le 8Q_Z(S)/n^3+(4+2\rho)\beta .\quad}                \tag{1}
$$
The direction of the transfer matters. A strip means any subset in the common part with the entire opposite part. We do not assume $h$ has any control outside that strip.

## 2. A nonnegative weight from one independent row

Use the symmetric weight
$$
 W(s,d)=1_S(s)1_S(d)(1+c_{sd})/2.
$$
It is the probability that the two signs agree on a random row, with the label restrictions. In particular $0\le W\le1$. Pair the two orders at $z$ and use the bit inequality $i+j-1\le ij$ to obtain
$$
    \frac1{n^3}\sum_{(x,s,z)\in E,d} W(s,d)H(z,d)f(x,d)
                          \le Q_Z(S)/n^3.                        \tag{2}
$$
For the constant part of $H=(1+h)/2$ this gives on the left
$$
 \frac12\mathbb E_{x,s,d} W(s,d)F(x,s)f(x,d)
       =\frac14\mathbb E_{s,d}W(s,d)(c_{sd}+\alpha_d),            \tag{3}
$$
where $\alpha_d=\mathbb E_x f(x,d)=\mathbb E_z h(z,d)$ since the two degrees of a label agree. The term $\mathbb E W\alpha_d$ has absolute value at most $\rho\beta$ by using the column weight $\mathbb E_s W(s,d)\le\rho 1_S(d)$.

The remaining term of (2) has absolute value at most $\beta/2$. Indeed $W$ is the half sum of $1_S\otimes1_S$ and the average of $(1_S f(y,\cdot))^{\otimes2}$ over $y$. For a factor $b\otimes b$ in this combination, fix $x$. Define $a_x(z)=b(s)$ when $(x,s,z)$ is an edge, zero otherwise. Linearity makes this single valued. The test against $h$ at fixed $x$ is exactly
$$
                  \mathbb E_{z,d}h(z,d)a_x(z)b(d)f(x,d),
$$
bounded in absolute value by $\beta$. The choices of $x,y$ never depend on $z,d$ in this averaging argument. Finally
$$
          2\mathbb E W c_{sd}=D_4(f1_S)+\mathbb E_x\mu(x)^2 .
$$
Combine this with (2)–(3) to prove (1).

The very same argument with $W=b\otimes b$ for one $0\le b\le1_S$ gives
$$
      \mathbb E_x(\mathbb E_s b(s) f(x,s))^2
               \le 4Q_Z(S)/n^3+(2+\mathbb E b)\beta.              \tag{4}
$$
Splitting a signed $b$ into its two parts and using the squared triangle inequality bounds the square of the normalized infinity-to-two norm of $f1_S$ by four times the right side with $\rho$ for $\mathbb E b$.

## 3. Use in the half regime

Now rename the axes as in [local descent §1](local-descent.md). For output $Y$ the input sign is $g$ on $XZ$, and $f,h$ are adjacent signs. For any positive-density $I\subset X$ apply (1) with common part $X$, source $1_I f$ and target $1_I g$. For $J\subset Z$ use source $h1_J$ and target $g1_J$. Either one suffices below. Write $\beta_n$ for the source cut test above.

At $N=O(n^2)$, suppose $\beta_n=O(n^{-\gamma})$ with some fixed $\gamma>0$. Then a vanishing centre sign implies
$$
                 M=\Omega\big(n^{\min(\gamma,1)}\big),\qquad
                 \mathcal N_E=\Omega\big(n^{3+2\min(\gamma,1)}\big). \tag{5}
$$
Here $M=n^{-3}\sum_\omega m(\omega)^2$ is the normalized prism moment on missing roots and $\mathcal N_E$ counts ordered Latin octahedra. Indeed (1) gives the same fourth moment rate with exponent $\min(\gamma,1)$ on a positive-area rectangle of $g$. Invoke [local descent (1)](local-descent.md) and [prism overlaps (2)](prism-overlap.md). In particular $M=o(n^\gamma)$ suffices for positive lower limits at both signs for $0<\gamma\le1$. More exactly, it suffices to have polynomial decay of $\beta_n$ and $M\beta_n=o(1)$, since $M=o(n)$ along a contrary subsequence by [octahedron diamonds](ramsey/octahedron-diamonds.md).

For $N=o(n^3)$ the occupied bit already requires $\liminf M(\beta_n+1/n+N/n^3)>0$ on a sequence where it vanishes, by [local centres §10](local-centres.md). These implications are about the two signed three-step counts. They do not prove a half-density gap.

## 4. A limitation

One cannot discard the error from the degree term in (3) by centring only on the test rectangle. On a restricted set of pivots $C\subset Z$ the constant contribution uses the indicator of labels matched **into $C$** in place of $F(x,s)$, and still uses the original $f(x,d)$ on the other factor. Their cross product need not be a squared norm. Formula (1) avoids this by retaining the opposite part in full.


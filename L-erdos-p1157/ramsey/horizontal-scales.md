# A second-order asymptotic bound for the horizontal problem

[JOINT PROOF, provisional hand proof. Independent challenge requested.] The underlying fixed-rank product calculation is [horizontal match §§2–4](horizontal-match.md) and [horizontal grading](../horizontal-grading.md). Use the elementary spectral and common variance estimates of [horizontal joint §§2–3](horizontal-joint.md). No cubic interpolation from that note and no box inverse is needed here.

## 1. Statement

For the independent fraction in the free horizontal graph over $\mathbb F_p$,
$$
  \boxed{\quad \liminf_{p\to\infty}
      p^2\left(\frac1{2p-1}-\lambda_p^\infty\right)
             \ \ge\ \frac14 .\quad}                       \tag{1}
$$
Equivalently the upper bound is $1/(2p)+o(p^{-2})$. This does not decide the strict inequality at $1/(2p)$. The dimension tends to infinity **first** at every fixed odd prime. There is no estimate on the required dimensions uniform in $p$.

Take any prime sequence on which the expression on the left converges to a finite $a$. It suffices to show $a\ge1/4$, since the expression is nonnegative by horizontal match (24). For each prime take the fixed-prime limiting notation from horizontal joint §2, passing to further subsequences as needed. Write
$$
     [b]=\mathbb E b/x,\qquad \|b\|_*=[|b|^2]^{1/2},
     \qquad x=\lambda_p^\infty=\frac1{2p-1}-\frac{a+o(1)}{p^2}.
$$
These are rescaled integrals, not probability means. In particular we use $\|b\|_*$ only on fields with the indicated mass. All identities at fixed $p$ involving the product rule are limiting ones. The operator estimates below hold in each finite dimension with errors from the scalar parameters tending to zero. One may use subsequential upper limits in all norm bounds.

Apply horizontal joint (5) at the **actual** $x$. In its notation $L=L(x)$, $U\ge L$, and the coefficient $\eta$ there is positive for large $p$. Hence
$$
 \begin{split}
 L&=1/2-(1/4+a+o(1))/p,\\
 U&\le B=1/2+(-1/4+a+o(1))/p,\\
 0&\le kV\le d=U-L\le(2a+o(1))/p,\qquad \mathcal S=O(1/p).
 \end{split}                                                       \tag{2}
$$
In particular $\|Y\|_\infty\le M=1/2+o(1)$ by (2) of that note, $\|H\|_*^2\le2h(d-V)=O(p^{-2})$ and $t_*=O(1/p)$. Here $V$ is the normalized squared norm of the positive rank-two field $G$.

## 2. Two signed fields and the remaining spectral error

Let
$$
          X=F-kG,\qquad R=F+kG=TX,\qquad Z=X-Y,\qquad
          H=F-G-Y,\qquad k=(p+1)/(p-1).
$$
Thus $Z$ is **not** $Z_*$ of horizontal joint. Write $\theta=1/(p+1)$. Then
$$
    R=TY+TZ,\qquad
    H=Z+\theta(R-X)=Z+2hG .
$$
On $\pm1$ for $T$ the new $Z$ is identically zero. On $|s|\le1/p$ it has multiplier $l_s=h(1-ps)$ applied to $g$. In particular $\|Z\|_*=O(1/p)$, $\|TZ\|_*=O(1/p^2)$ and $\|X\|_*+\|R\|_*+\|Y\|_*=O(1)$. Also $\|R-Y\|_*=O(1/\sqrt p)$.

By horizontal joint (3),
$$
      2h[g(F^2-k^2G^2)]=[HXR]=[HYR]+[HZ\,TY]+[HZ\,TZ].            \tag{3}
$$
The left side is at least $2h(U^2-xU-k^2 V)=(1/2+o(1))/p$ by Cauchy on the mark and $0\le f\le1$.

## 3. Remove a cubic term by an exact spectral cancellation

Let $B'=(T+1/p)Z$. In each finite dimension, this field has zero projection on the constants and all four nonconstant eigenspaces of ranks two and four. Indeed $Z$ is zero on $s=1,-1,1/p$, and $T+1/p$ kills the remaining $s=-1/p$. Thus, by the two-factor rule at fixed $p$,
$$
          [B'F^2]=[B'FG]=[B'G^2]=0 .
$$
We have $\|B'\|_*\le2\|Z\|_*/p=O(p^{-2})$. Consequently
$$
     [HXB']=-[YXB']=O(p^{-2}).
$$
Also $[HX^2]=2h[g(F^2+k^2G^2)]=O(p^{-1})$ and $[HXY]=O(p^{-1})$, using the bounded $Y$. Hence $[HXZ]=O(p^{-1})$. Substituting $R=TY-Z/p+B'$ now gives
$$
         [HXR]=[HY\,TY]+[HZ\,TY]+O(p^{-2}).                          \tag{4}
$$
This avoids the need for any estimate of a fourth moment uniform in $p$.

Pass to a further prime subsequence and set
$$
            D_0=\lim p(d-kV)\in[0,2a].
$$
Since $p(k-1)V=o(1)$, also $p(d-V)\to D_0$. By horizontal joint (6) at the actual $x$,
$$
      [HYF]\le(1/2+o(1))(d-V)+O(p^{-3/2}).
$$
Here $j=O(p^{-2})$ and $\sigma,V=O(p^{-1})$. The marked term involving $[fH]=d-V$ **must be retained**. A preliminary estimate that treated the entire mixed term as $o(p^{-1})$ is withdrawn. Since $TY=F+kG-TZ$ and $\|G\|_*=O(p^{-1/2})$, we have
$$
                  [HY\,TY]\le (D_0/2+o(1))/p.                      \tag{5}
$$

## 4. Subtract a bounded field before using the maximum

By $H-Z=2hG$, $\|TY\|_\infty\le pM$ and Cauchy,
$$
              [HZ\,TY]=[Z^2\,TY]+O(p^{-3/2}).
$$
Use $Q=f-Y$. It is bounded, $\|Q\|_*^2=1-2L+\|Y\|_*^2=1/2+o(1)$, since $Y=X-Z$, $[XZ]=0$ and $\|X\|_*^2=U+k^2V$. Moreover
$$
 \begin{split}
       \|Z\|_*^2 &\le2h(d-kV),\\
       [ZQ]&=d-kV+\|Z\|_*^2 .
 \end{split}
$$
The first line uses $0\le l_s\le2h$ on the residual spectrum and the second uses $[fZ]=U-kV-L$. Define $\widetilde Z=Z-2D_0 Q/p$. Expanding its squared norm gives
$$
      p^2\|\widetilde Z\|_*^2\le2D_0-2D_0^2+o(1).
$$
On the other hand
$$
  |[(Z^2-\widetilde Z^2)TY]|
    \le \frac{2D_0}{p}\|Q\|_\infty
        \|Z+\widetilde Z\|_*\|TY\|_*=O(p^{-2}) .
$$
Using the supremum bound only on the remaining term yields
$$
           [HZ\,TY]\le (D_0-D_0^2+o(1))/p .                         \tag{6}
$$
Combine (3)–(6). We get $1\le D_0(3-2D_0)$, so $D_0\ge1/2$. This gives (1).

In particular, approaching the reciprocal to within $o(p^{-2})$ forces $a=1/4$, $D_0=1/2$, $V=o(1/p)$ and $\mathcal S=o(1/p)$ by (2) and horizontal joint (5). Equality in the last step requires both $p^2\|\widetilde Z\|_*^2\to1/2$ and $p^2[\widetilde Z^2(M-TY/p)]\to0$. These are necessary concentration conditions only.

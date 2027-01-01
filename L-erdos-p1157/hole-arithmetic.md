# Two arithmetic scales in the density-only sign problem

[PROOF, provisional hand proof] We sharpen the strict gap in [hole classes](hole-classes.md) to matching orders for **every** real parameter near the cap. The second grid, of step $1/4$, comes from a sum rule over the four primary neighbor classes. It is not enough to round the global density to the nearest single alphabet size.

## 1. Statement

Use [exact signs §1](exact-half-signs.md). Write $v=\delta/(1+\delta)$, $L=1/v$ and $\|a\|_{\mathbb Z}=\operatorname{dist}(a,\mathbb Z)$. Denote by $P_{\min}$ the infimum of limiting positive proportions, in either of the two regular table regimes and for either real test model there. For all sufficiently small $v>0$,
$$
  P_{\min}-p_*(\delta)
         \ \asymp\ v^3\|4L\|_{\mathbb Z}
                          +v^4\|L\|_{\mathbb Z}^{\,2}.              \tag{1}
$$
This means upper and lower inequalities with absolute positive constants. At integers both sides vanish. In particular at nonintegral quarter-integers the order is $v^4$, whereas away from the quarter grid it is $v^3$. The original order limit still precedes all variation of $v$.

## 2. A local almost-integer estimate

Take three finite measure spaces of masses $m_1,m_2,m_3\le 4$ with nonnegative kernels $f,g,h\le1$ on pairs $12,23,31$. Write $a_f=\int f$ and let $r_{f,1},r_{f,2}$ be its row and column integrals. Assume all six degrees are at most $4v$. Put
$$
 E=\sum_{f,i}\int(r_{f,i}-v)^2+
       \int \big(fg(1-h)+gh(1-f)+hf(1-g)\big),\qquad
                  l_f=\frac{m_1+m_2}{v}-\frac{a_f}{v^2}
$$
and similarly for $g,h$. Then
$$
                         \|l_f\|_{\mathbb Z}\ll E/v^3 .            \tag{2}
$$

For each kernel form $M_f=f/\sqrt{r_{f,1}r_{f,2}}$, taken as zero where a denominator vanishes. This is a contraction in the original measures by Cauchy applied with weight $f$. Set its entries to zero also at every vertex where either incident degree lies outside $[v/2,3v/2]$. These principal two-part restrictions leave contractions. We show
$$
 \|M_f\|_F^2\le l_f+O(E/v^3),\qquad
 \operatorname{tr} M_f M_g M_h=\tfrac13(l_f+l_g+l_h)+O(E/v^3).      \tag{3}
$$

Write $b_{f,i}=r_{f,i}-v$. Bad vertices have total mass $O(E/v^2)$, so their incident pair mass is $O(E/v)$ and their incident triangle mass is $O(E)$, using the degree caps. In the squared norm use $f^2\le f$. Expand the reciprocal degrees on good vertices to first order with quadratic remainder. One can restore all vertices in the constant and linear terms, since $|b|\le 3v$. The squared norm is at most
$$
  a_f/v^2-v^{-3}\int f(b_{f,1}+b_{f,2})+O(E/v^3).
$$
Indeed $\int f b_{f,1}^2\le4v E$ and the same holds at the other end. Now $\int f b_{f,1}=v(a_f-m_1 v)+O(E)$, proving the first assertion.

Set $t=\int fgh$. Similarly on the six inverse square roots,
$$
 \operatorname{tr} M_f M_g M_h
       = t/v^3-\tfrac1{2v^4}\sum_{f,i}\int fgh\, b_{f,i}
                   +O(E/v^3).
$$
Here each quadratic remainder uses $\int fgh\, b_{f,i}^2\le16v^2 E$. At vertex 1 replace $fgh$ by $fh$ at cost $E$ before the factor $b_{f,1}$ or $3vE$ with it. Integrating the two incident degrees gives
$$
 t=v(a_f+a_h)-m_1v^2+O(E),\qquad
 \int fgh\, b_{f,1}=v^2(a_f-m_1v)+O(vE).
$$
The second formula follows by expanding the two degrees around $v$, applying Cauchy and $|b|\le3v$. Averaging the first formula over vertices gives $3t=2v\sum a_f-v^2\sum m_i+O(E)$. Substitution proves the second assertion of (3).

For any contractions $A,B,C$ write $s_i(A)$ for their singular values. We use $3|\operatorname{tr} ABC|\le\sum_{A,B,C}\sum_i s_i^3$. One elementary verification expands in singular pairs of $A$ and bounds the absolute trace by
$\sum_i s_i(A)(\|B^*v_i\|^2+\|Cu_i\|^2)/2$ for $A v_i=s_i u_i$. Apply $ab^2\le(a^3+2b^3)/3$ and convexity of $t^{3/2}$ in an eigenbasis of the corresponding Gram matrix. Also
$$
 \operatorname{dist}\left(\sum_i s_i^2,\mathbb Z\right)
       \le\sum_i\min(s_i^2,1-s_i^2)
       \le4\sum_i(s_i^2-s_i^3)
$$
by rounding $s_i^2$ individually. By (3) the summed difference between the squared norms and the cubes is $O(E/v^3)$, and each squared norm differs from its $l_f$ by $O(E/v^3)$ since the summed upper bounds are attained to that accuracy. This proves (2). The normalization by the **actual two degrees** is what cancels the first-order degree errors.

## 3. Application to the three shadows

Work in the finite laws of exact signs. Let $\epsilon=T_+-p_*D$. If $T_+>D/4$, there is already slack of order $v^2$ by (2) there. Otherwise its (5),(8) give $H_*+B_*\ll\epsilon$, and also
$$
      0\le \rho\sum_X\int I W_{XY} W_{ZX}-3J_c\ll\epsilon .
$$
For each of the sixteen compatible primary triples take the **unnormalized** restricted marginal measures multiplied by four, so $m_i=4p_X(i)$ on a first class and similarly on the other parts. Take $f=W_{XY}/\rho$ and cyclically. The degrees are at most $4v$ and their centered squared errors sum to $O(\epsilon)$ by the definition of $H_*$. The three open losses sum over all blocks to $64/\rho^3$ times the last displayed deficit. Thus (2) gives
$$
                       \|l_{ij}\|_{\mathbb Z}\ll \epsilon/v^3
$$
on the $XY$ block of every compatible triple. For fixed $i$, exactly
$$
    \sum_j a_{ij}=4v m_i,\qquad
    \sum_j l_{ij}=\frac{4m_i+4}{v}-\frac{4m_i}{v}=4L.
$$
This proves the first lower bound in (1). For the second observe that $m_i,m_j=1+O(\sqrt\epsilon)$, and $a_{ij}=v m_i+O(\sqrt\epsilon)$ by the degree error. Hence
$$
             \|L\|_{\mathbb Z}\ll \epsilon/v^3+\sqrt\epsilon/v^2 .
$$
This implies $\epsilon\gg v^4\|L\|_{\mathbb Z}^2$ (if $\epsilon\ge v^4$ it is automatic). Transfer both bounds by [exact signs §5](exact-half-signs.md), since $D$ stays bounded above and below.

## 4. Four compatible alphabet sizes per row

Choose the nearest integer to $4L$ and write it $4p+r$ with $0\le r\le3$. On $V=\mathbb F_2^2$ choose $A$ such that $A,I+A$ are invertible. Assign to a compatible block $i,j,i+j$ the order $p+1$ if $j+Ai$ belongs to a fixed $r$-set, and $p$ otherwise. Every class on every axis sees exactly $r$ larger orders. The mean missing rate of these four sizes is
$$
 v'=(1-r/4)/p+(r/4)/(p+1),\qquad
 |v'-v|\ll v^2\|4L\|_{\mathbb Z}+1_{r\ne0}v^3.                    \tag{4}
$$
Indeed linear interpolation of $1/x$ on $[p,p+1]$ costs $O(v^3)$, zero at an endpoint, and the rounding error in $x$ is $\|4L\|_{\mathbb Z}/4$.

Give each vertex a uniform auxiliary point on a cyclic grid of size divisible by $4p(p+1)$ on $\mathbb R/\mathbb Z$. Fix a bijection $\lambda:V\to\{0,1,2,3\}$. In a block of order $l$ use the readings
$$
         \lfloor l\{x+\lambda(j)/4\}\rfloor,\quad
                       \lfloor ly\rfloor,\quad \lfloor lz\rfloor
$$
in the auxiliary coordinates. All have equal fibre sizes. Fill by the deleted-diagonal idempotent Latin equation on these readings and full Latin equations within surviving fibres as in [hole classes §3](hole-classes.md). A triangle of three forbidden pairs forces the two first-coordinate shifts at circular distance at most $3/p$, so for $p>12$ the primary triple is compatible. Notice that the orders tested at incompatible triples need not coincide.

If $v'\le v$, use this table and thin after growing to reach the desired density. An independent thinning at a fixed retention rate preserves the limiting positive proportion, since a loose triangle uses exactly three distinct entries, there are $O(n^2)$ entries and one affects $O(n)$ triangles. The variance is $O(n^4)$ by the bounded differences estimate, and ordinary degree concentration gives asymptotic regularity. If $v'>v$, restore fraction $\alpha=1-v/v'$ of the deleted cells within each diagonal reading triple, asymptotically regularly on **all three pairs**. For example, append an odd tag order $b$ with $z=x+y$ on the tags. Use full fillings on the equal original fibres, and on each diagonal reading triple keep the tag entries for which $x+2y$ belongs to a fixed set of size $\lfloor\alpha b\rfloor$. Each tag in any part has exactly that many partners. The excluded diagonal readings were unused on each pair, so no collision is introduced. Take $b\to\infty$.

## 5. Evaluating the construction

Before any thinning write $\bar v=\min(v',v)$ and $w_l=(\bar v/v')/l$. We suppress vanishing rounding errors in tag order. All three global missing degrees are $\bar v$, and within each compatible primary triple the three conditional missing degrees are $w_l$. The variance of $w_l$ over the sixteen blocks is $O(1_{r\ne0}v^4)$. If $t_l$ denotes the all-missing probability in such a block, then
$$
                     0\le w_l^2-t_l\ll v|v'-\bar v|.
$$
Before any restoration this difference is zero. Restoring entries loses at most three times the restored pair fraction times $1/l$ in the old closed triangles, since a forbidden pair originally had third-neighborhood intersection $1/l$. This proves the estimate, using the open two-edge upper bound $t_l\le w_l^2$.

Let bars denote the compatible block average. The positive fraction from the primary vertex signs is
$$
             \frac{(1-3\bar v+3\overline{w_l^2}-\overline{t_l})/4}
                       {1-3\bar v+3\bar v^2-\overline{t_l}/4}.
$$
Indeed all missing triangles remain compatible. This is within $O(v|v'-v|+1_{r\ne0}v^4)$ of $p_*(\delta)$ by substituting $\bar v^2$ for both moments and using that the derivative of $(1-3u+2u^2)/(4-12u+11u^2)$ is $O(u)$ near zero. For $r\ne0$ we have $\|L\|_{\mathbb Z}\ge1/8$. Thus (4) gives the upper bound in (1). Actual triangles are negligible after increasing order. The subcubic versions follow by the same direct product as in hole classes §3. These order estimates do not determine the exact off-grid infimum.

## 6. Leading constant at the interpolated densities

Fix $t\in\{1/4,1/2,3/4\}$ and take $v=(1-t)/p+t/(p+1)$ for integers $p\to\infty$. At these densities
$$
          P_{\min}-p_*(\delta)
                  =\left(\frac9{16}t(1-t)+o(1)\right)v^4 .        \tag{5}
$$
In §4 no restoration or thinning is needed. The variance $V$ of the inverse alphabet sizes is $t(1-t)v^4(1+o(1))$. In the ratio in §5 the numerator increases relative to $p_*$'s numerator by $V/2$, and the denominator decreases by $V/4$, in the normalization with denominator tending to one. This proves the upper bound.

For the converse it is enough to take finite laws with $\epsilon=O(v^4)$. Here $H_*,B_*,e=O(v^4)$ and $T_+\le D/4$. Formula (7) of exact signs, with the linear penalty and (6) there, yields
$$
                \epsilon\ge (3/4-o(1)) H_* -o(v^4).
$$
In §3 above, $m_i,m_j=1+O(v^2)$ and $l_{ij}=n_{ij}+O(v)$ for integers $n_{ij}=L+O(1)$. Their sum at fixed $i$ is $4p+4t$, by the exact row sum and $L=p+t+O(v)$. Jensen on $r_{f,1}$ in that block gives
$$
 \int(r_{f,1}-v)^2\ \ge\ (a_{ij}-m_i v)^2/m_i
                   = v^4(p+t-n_{ij})^2+O(v^5).
$$
The mean square on the right before its factor $v^4$ is at least $t(1-t)$ in each row, by rounding to the two consecutive integers. Apply the same estimate to every directed pair of axes. In $H_*$ the conversion from these integrals is $\rho^2/128$ per directed block, as $w=\rho(r-v)/4$ and the measure was scaled by four. Thus $H_*\ge(3/4-o(1))t(1-t)v^4$ from $6\cdot16$ blocks. Since $D\to1$, this proves (5) after transfer.

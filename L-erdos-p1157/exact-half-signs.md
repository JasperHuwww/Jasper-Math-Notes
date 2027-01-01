# An exact envelope for the real sign test near half

[PROOF, provisional hand proof] This strengthens the asymptotic estimate in [near-half signs](near-half-signs.md). The qualitative four-class theorem suffices for the sign step. There is no quantitative input from the fifth singular value. The arithmetic restriction in the equality statement concerns a fixed limiting density.

## 1. Statement

Use asymptotically regular partial Latin tables of density tending to $d$, with $o(n^3)$ four-entry sets on at most seven letters. Put $\delta=1/(2d)-1$. For the version with no four-entry bound put $\delta=1/d-1$. Use real signs on the three shadows having product one on all but $o(n^2)$ actual entries. Let $p$ be the proportion of loose triangles on which the three signs have positive product. This includes the six-vertex parity test of [signed tip stability §6](signed-tip-stability.md).

There exists an absolute $\delta_0>0$ such that at every fixed $0\le\delta\le\delta_0$,
$$
            \liminf p\ \ge\ p_*(\delta)
                  =\frac{1-\delta}{4-4\delta+3\delta^2}.             \tag{1}
$$
At $\delta=0$ the bound is sharp. For positive $\delta$ in this interval it is attainable **if and only if**
$$
                          L=(1+\delta)/\delta
$$
is an integer. In the nonintegral case even the infimum of limiting values is strictly above (1). We give no explicit $\delta_0$ or formula for that infimum away from the attaining densities. The construction at each attaining density works with vertex signs alone. [Hole classes](hole-classes.md) gives the equality and realization arguments.

Here and below the limiting proportions can equivalently be computed on all shadow triangles. The denominator is bounded below in $n^3$ units. As in the previous sign results, these triangle bounds do not supply a fourth occupied cell.

## 2. Finite laws and qualitative rigidity

Take an actual probability law on triples $x,y,z$ and signs $a,b,c\in\{\pm1\}$ with $abc=1$. The vertices range over finite probability spaces with their actual marginal measures. Write $P,Q,R$ for the three pair densities relative to products of these measures in the order $XY,YZ,ZX$. Assume $P,Q,R\le\rho=1+\delta$. Let $A=P\,\mathbb E(a\mid x,y)$ and define $B,C$ cyclically. The expectation here is in the actual law. Unqualified integrals use independent marginals. Put
$$
       D=\int PQR,\qquad T_+=\frac12(D+\int ABC),\qquad
       W_{XY}=\rho-P
$$
and similarly on the other two pairs. All six one-sided marginal integrals of the deficits $W$ equal $\delta$. Thus
$$
              D=1+\delta^3-J_a,\qquad J_a=\int W_{XY}W_{YZ}W_{ZX}
                   \le \rho\delta^2 .                              \tag{2}
$$

It suffices to consider $T_+\le D/4$. We prove a uniform finite inequality $T_+\ge p_*D$ for all sufficiently small $\delta$. In the proof $o(1)$ denotes a quantity tending to zero as $\delta\to0$, uniformly over such laws, allowing arbitrary finite sizes.

Use $V=\mathbb F_2^2$, $Q_0(j)=1_{j\ne0}$ and
$$
                 H(i,j)=(-1)^{[i,j]+Q_0(j)}
$$
where $[i,j]$ is the alternating determinant. The product of the three cyclic readings is $2I-1$ with $I=1_{i+j+k=0}$. Choose vertex labels $i,j,k$ in $V$ and vertex gauges in $\{\pm1\}$ minimizing the sum $e$ of the three actual sign mismatch probabilities with these readings, multiplied by their endpoint gauges. Absorb the gauges in the actual signs. Then
$$
          e=o(1),\qquad p_X,p_Y,p_Z=\mathbf u+o(1),\qquad
                       \Pr_{\rm actual}(I=0)\le e,                 \tag{3}
$$
where $p_X,p_Y,p_Z$ are the respective label laws and $\mathbf u$ is uniform.

Here are details on the qualitative input. The positive block condition of [phase triangles §1](phase-triangles.md) holds by integrating the rank-one forms for each actual triple. The squared Frobenius norms are at most $\rho$ and $-\int ABC\ge D/2\to1/2$ in the lower-bound sense. Consequently all three squared norms tend to one and there are four leading singular values tending to $1/2$ on each pair, the remaining squared sums tending to zero. This follows directly by summing the scalar slacks in that note, as in [signed tip stability §2](signed-tip-stability.md). The three factorizations there apply in the finite marginal measures with no trimming or compression. In detail the aligned orthonormal lists $U,V',W'$ give $A=-U(V')^*/2+o_F(1)$ and cyclic versions. One can choose uniformly bounded rows, by the singular equations for the first two lists and by orthonormalizing $-2CU$ for the third. The rows divided by two have moment matrices tending to $I_4/4$.

On passage to weak limits of these bounded vectors with the signs, the vector pairs have product laws since each relative density tends to one in $L^1$. The readings minus twice the pairwise dot products have modulus one almost surely and give the actual signs. Indeed the signed kernels differ from those readings in $L^2$ by $o(1)$, have modulus at most $\rho$, and squared norms tending to one. Pairing each reading with its signed kernel gives the corresponding actual correlation tending to one. The support and reflection argument in [signed tip stability §§3–5](signed-tip-stability.md) now gives the four balanced lines on each part and the displayed signs up to gauges. This produces some assignments of cost $o(1)$ and proves the first assertion of (3) for the minimizer.

For any minimizer $A$ differs from the gauged label matrix by $o_F(1)$ since $\int |A-PH(i,j)|\le 2e$ after gauging and $P=1+o_{L^2}(1)$. No label mass can tend to zero, as otherwise deleting it would give a rank-three approximation. Since $abc=1$, the incompatibility has mass at most $e$. Conditional on any first label $i$, the other two label laws therefore agree up to translation by $i$ and $o(1)$ in total variation. Each differs from its unconditioned law by at most $\delta$. Averaging over all four translations proves the rest of (3).

## 3. Linear penalty for sign errors

There is an absolute $c_0>0$ such that
$$
                           T_+\ge\int I PQR+c_0e .                 \tag{4}
$$
Set $A^0=PH(i,j)$ and use cyclic versions. The sum of the three $L^1$ distances to the ideal kernels is exactly $2e$. Call a vertex exceptional if the sum of its two incident conditional mismatch probabilities exceeds a small **fixed** $\xi>0$. The total exceptional mass is at most $2e/\xi$.

On triples with no exceptional vertex expand $\int (ABC-A^0B^0C^0)$ in the three errors. Each linear term is at least $(1/2-o(1))$ times the corresponding $L^1$ error on pairs with both endpoints ordinary. Indeed $A-A^0=-H(i,j)|A-A^0|$, and at every fixed pair the third-variable mean of $H(i,j)B^0 C^0$ is $-1/2+o(1)$ by (3), the row and column $L^1$ deviations at most $2\delta$, and omission of $o(1)$ exceptional mass. The terms of order at least two together cost at most an absolute constant times $\xi$ times the ordinary pair error, by integrating first at their common vertex. Choose $\xi$ small enough to retain a positive absolute coefficient.

For a fixed exceptional $x$, put
$$
 U_j=\frac{\int_{Y_j} A(x,y)}{\int_{Y_j}P(x,y)},\qquad
 W_k=\frac{\int_{Z_k} C(z,x)}{\int_{Z_k}R(z,x)} .
$$
Each denominator is $1/4+o(1)$ uniformly, so $U,W$ belong to $[-1,1]^4$. The conditional integral of $ABC$ over ordinary $y,z$ equals $U^\top H W/16+o(1)$, since $\|B-H\|_1=o(1)$ and kernels are bounded. The ideal conditional integral is $-1/2+o(1)$. The minimum of the displayed bilinear expression is $-1/2$ and its only minimizing pairs are
$$
           U_j=\lambda H(i,j),\qquad W_k=\lambda H(k,i)
                    \quad (i\in V,\ \lambda=\pm1).
$$
Indeed $HH^\top=4I_4$, so equality requires sign vectors and $HW=-2U$. The vector $W$ must have an even number of negative coordinates, since the rows of $H$ have odd parity and their dot products with $W$ are $\pm2$. These eight possibilities are exactly the listed ones.

The conditional mismatch at $x$ is **minimal** under relabelling and regauging that vertex alone. If $U,W$ approached any of the eight minimizers, making that change would give mismatch tending to zero. Since $x$ is exceptional, compactness gives a gap bounded below by a positive constant depending only on $\xi$. The same proof applies to the two other parts. Triples with at least two exceptional vertices cost $O_\xi(e^2)$. The ordinary pair mismatch plus twice the total exceptional mass dominates $e$. Combining the estimates and dividing the trace difference by two gives (4), also when $e=0$.

## 4. An exact expansion in the deficits

Set $b_X=p_X-\mathbf u$ and cyclically,
$$
 B_*=\sum_X\|b_X\|_2^2,\qquad
 c_*=\sum_{i+j+k=0} b_X(i)b_Y(j)b_Z(k),\qquad J_c=\int I W_{XY} W_{YZ} W_{ZX}.
$$
Thus $\int I=1/4+c_*$ and $|c_*|=O(B_*^{3/2})$. At $x$ of label $i$ define two centered vectors indexed by $j$,
$$
 w_x(j)=\int_{Y_j}W_{XY}(x,y)-\delta/4,\qquad
 w'_x(j)=\int_{Z_{i+j}}W_{ZX}(z,x)-\delta/4.
$$
Define their cyclic counterparts and put
$$
 H_*=\frac12\sum_X\int_x(\|w_x\|^2+\|w'_x\|^2),\qquad
 E_*=\frac12\sum_X\int_x\|w_x-w'_x\|^2 .
$$
In particular $E_*\le2H_*$. Conditional on $x$, the actual two label vectors differ after translation by at most twice the conditional incompatibility in $\ell^1$. Thus
$$
 E_*=\rho^2(B_*-3c_*)+O((\delta+\sqrt{B_*})e).                     \tag{5}
$$
Indeed replace the differences by $\rho(b_Y(j)-b_Z(i+j))$. The total $L^1$ error is at most $6e$, the two vectors being compared have entries $O(\delta+\sqrt{B_*})$ in absolute value, and each integrated cross product of the $b$ vectors equals $c_*$. In particular $B_*\le 4H_*+o(1)e$ for small $\delta$ by (3).

The exact compatible two-deficit sum is
$$
      \sum_X\int I W_{XY}W_{ZX}
          =3\delta^2/4+H_*-E_* .
$$
It follows that with $J_0=\rho\delta^2/4$,
$$
                    J_c\le J_0+\rho(H_*-E_*)/3 .                  \tag{6}
$$
For the linear terms, $\int I P=\mathbb E_{\rm actual}p_Z(i+j)=1/4+\|b_Z\|^2+O(\sqrt{B_*}e)$ by (3). Expand around $\rho$, retaining the full constant terms. This gives
$$
\begin{aligned}
 \int I PQR
  &=-2\rho^3(1/4+c_*)+\rho^2(3/4+B_*)
                   +\rho(3\delta^2/4+H_*-E_*)-J_c+O(\sqrt{B_*}e)\\
  &=(1+\delta^3)/4+\rho H_*-\delta\rho^2 B_*+\rho^3 c_*
                   -J_c+O((\delta+\sqrt{B_*})e) .
\end{aligned}                                                     \tag{7}
$$
The second equality uses (5). In particular all the omitted costs in the lower bound $(1+\delta^3)/4+\rho H_*-J_c$ are $o(1)(H_*+e)$.

Now $p_*=((1+\delta^3)/4-J_0)/(1+\delta^3-J_0)$. Combining (2),(4),(6),(7), there is an absolute $c>0$ such that for every sufficiently small $\delta$ and $T_+\le D/4$,
$$
 T_+-p_*D \ \ge\ c\left(e+H_*+
                J_a-J_c+J_0+\rho H_*/3-J_c\right).               \tag{8}
$$
All four quantities $e,H_*,J_a-J_c,J_0+\rho H_*/3-J_c$ are nonnegative. For clarity, before absorbing errors the last two have coefficients $p_*,1-p_*$ and the remaining coefficient of $H_*$ is $\rho(1-(1-p_*)/3)$. This proves the claimed finite envelope. At $\delta=0$ the same conclusion for the proportion follows directly from the trace inequality.

## 5. From finite laws to the original tables

Use [near-half signs §6](near-half-signs.md), with arbitrarily small tolerance at **fixed** $d$. In brief, remove $o(n)$ letters on each axis to make the nonzero degrees uniformly $(d+o(1))n$, and repair signs on $o(n^2)$ entries by uniqueness. Compress the six unsigned and signed pair kernels in the actual marginal measures to bounded vertex partitions preserving the two traces to the required tolerance. Pass to limits of class frequencies with their actual sign triples. The limiting pair densities are at most $\rho$ on every positive-mass class pair by [half cap §1](half-cap.md), or by pair uniqueness alone for $\delta=1/d-1$. The compressed denominator is bounded away from zero by (2). Letting the tolerance decrease proves (1).

At positive fixed $\delta$, any limiting equality sequence supplies finite laws with $T_+/D\to p_*<1/4$. Equation (8) then gives
$$
          e,H_*,B_*,J_a-J_c\longrightarrow0,\qquad J_c\to J_0.     \tag{9}
$$
These implications include arbitrary near-attainment along the finite laws. They will be used to distinguish equality from a strict gap at fixed density.

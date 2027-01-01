# Exact extra trace at small energy excess

[PROOF, provisional hand proof] The linear bound in [shadow frames](shadow-frames.md) improves to an exact nonlinear bound just to the right of each rank threshold. The matrix and trace bounds work also with complex phases. See [frame localization](frame-localization.md) and [joint excess](frame-joint-excess.md) for rigidity and sharp list sizes in the real case. At the first threshold the improved bound is attained by actual regular partial Latin tables even under a subcubic count condition. The proof does not depend on [frame exclusion](frame-exclusion.md).

## 1. Finite matrix statement

Use three complex matrices $A,B,C$ as in [phase triangles §1](phase-triangles.md), with identity diagonal blocks and positive semidefinite full block matrix. Write
$$
     E_0=\|A\|_F^2+\|B\|_F^2+\|C\|_F^2,\qquad
     q=-\operatorname{Re}\operatorname{tr}ABC.
$$
For each fixed positive integer $r$ there exists $\epsilon_r>0$ such that
$$
     E_0\le 3r/4+\epsilon,\quad 0\le\epsilon\le\epsilon_r
       \quad\Longrightarrow\quad
     q\le r/8+(\epsilon/3)^{3/2}.                                 \tag{1}
$$
This is attained by the direct sum of $r$ scalar triples at $-1/2$ and one at $-\sqrt{\epsilon/3}$, shrinking $\epsilon_r$ so $\epsilon_r\le3/4$. We make no claim for the size of the interval.

We only need the regime $q\ge r/8$. As $\epsilon\to0$, the leading $r$ singular values of **each** block tend to $1/2$, and the sum of all remaining squared singular values tends to zero, uniformly in the matrix sizes. Indeed otherwise take a violating sequence. In the proof of (2) in the phase note the total slack $E_0/6-q$ tends to zero. A singular value $s\le1/3$ contributes at least $s^2/6$ in slack, and one above that threshold contributes at least $(2s-1)^2/6$. Pass to fixed counts $r_A,r_B,r_C$ above the threshold, bounded by the energy. Their sum tends to $3r$ and the leading triple has absolute trace at most $\min(r_A,r_B,r_C)/8+o(1)$. The neglected terms are $o(1)$ by Frobenius bounds. Hence all counts equal $r$. The limiting assertions follow.

## 2. A penalty for misaligned leading spaces

Use leading singular vectors $A V_A=U_A S_A$ with $r$ columns and singular values $s_i$, similarly for $B,C$. Use $U,V$ for the left and right lists, with their subscripts. On the $X$ space put
$$
 d_X=\|(I-V_C V_C^*)U_A\|_F=\|(I-U_A U_A^*)V_C\|_F
$$
and rotate for $d_Y,d_Z$. Write $A_0=U_A S_A V_A^*$ and $u_A=\|A-A_0\|_F^2$. Put $u=u_A+u_B+u_C$ and $\lambda=\sqrt u$. Define
$$
 H_A=r/8+\operatorname{Re}\operatorname{tr}A_0 B C,\qquad
 H=H_A+H_B+H_C
$$
with just the indicated block truncated in each term. For one leading pair $v_i,u_i$ of $A$ put $b=B^*v_i$, $c=Cu_i$. The Schur inequality $\|c-b\|^2\le2(1-s_i)$ implies
$$
    H_A\ge\sum_{i=1}^r\left(\tfrac12(s_i-1/2)^2+
                                \tfrac{s_i}4\|c+b\|^2\right).      \tag{2}
$$
Here $-\operatorname{Re}\langle b,c\rangle=(\|c-b\|^2-\|c+b\|^2)/4$.

We have $d_X,d_Y,d_Z=o(1)$ in the regime of §1. Indeed $|\operatorname{tr} A_0B_0C_0|\ge r/8-o(1)$, while the three diagonal singular matrices have norms $1/2+o(1)$ and the three overlap matrices are contractions. For example $V_C^*U_A$ has nuclear norm at most $\sqrt{r(r-d_X^2)}$. Hence $d_X=o(1)$, and likewise on the other parts.

The sharper fact needed below is
$$
                       d_X^2+d_Y^2+d_Z^2=O(H).                   \tag{3}
$$
Project $CU_A+B^*V_A$ orthogonally away from $V_B$. Its norm in Frobenius is $O(\sqrt{H_A})$ by (2). The leading part of $B^*$ disappears. The two tails cost at most $\lambda(d_X+d_Y)$ because they kill the corresponding leading input spaces. The remaining matrix is
$$
     (I-V_B V_B^*)U_C S_C(V_C^*U_A).
$$
Its Frobenius norm is at least $d_Z\min_i s_i(C)\sqrt{1-d_X^2}$ by the least singular values of the last two factors. Summing the three estimates proves (3) by absorption for small enough $\epsilon$.

## 3. Paying for the tails

First,
$$
                     u\le\epsilon+5H.                             \tag{4}
$$
In fact $-\operatorname{Re}\operatorname{tr}A_0BC$ is at most one third of the sum of the **leading** singular cubes on the three sides. Compute the trace on the $r$ columns using $S_A,V_A^* B,C U_A$. Apply Schatten Hölder with exponents three and arithmetic-geometric means, since the compressed singular values are bounded by the corresponding leading ones. Alternatively expand the trace over the $r$ pairs, bound each term by $(s_i^3+\|B^*v_i\|^3+\|Cu_i\|^3)/3$ and use convexity of $t^{3/2}$ on the squared norms in the respective singular bases. The sums of the weights at any singular direction are at most one. Sum cyclically and use
$$
          s^3=\tfrac34 s^2-\tfrac1{16}+(s+\tfrac14)(s-\tfrac12)^2 .
$$
Thus $3r/8-H\le 3r/8+3(\epsilon-u)/4+5H/2$ by (2) and $s\le1$, giving (4).

The remaining trace at $A-A_0$ is bounded in absolute value by
$$
 \frac{\sqrt{u_A}}{2}\left(u_B+u_C+d_X^2+d_Y^2\right).
$$
Indeed expand in trailing singular pairs, bound the largest singular value by $\sqrt{u_A}$ and take the arithmetic mean of the two squared output norms at each pair. The two leading output contributions have sums at most $d_Y^2,d_X^2$ since the block operator norms are at most one. Summing the three bounds and using (3) gives
$$
     3q\le 3r/8-H+\frac{u^{3/2}}{\sqrt3}+O(\sqrt u\,H).            \tag{5}
$$
Here $\sum_A\sqrt{u_A}(u-u_A)\le 2u^{3/2}/\sqrt3$ by concavity of the square root and convexity of the power $3/2$. By (4), $u^{3/2}\le\epsilon^{3/2}+(15/2)\sqrt u\,H$ when $u\ge\epsilon$, and the same upper bound is automatic otherwise. Since $u=o(1)$, the terms proportional to $\sqrt u\,H$ are absorbed by the **full** penalty $H$. This proves (1).

## 4. Partial Latin consequence

Use the minimum positive degree, energy $E$ and signs or phases of [shadow frames §1](shadow-frames.md). For $0\le E-3r/4<\epsilon_r$,
$$
      -\operatorname{Re}\operatorname{tr} ABC
             \le r/8+\left((E-3r/4)/3\right)^{3/2}+o(1).          \tag{6}
$$
Indeed use the slow diagonal compressions of §§2–3 there. The squared Frobenius sum is at most $E+o(1)$ and the trace error is $o(1)$, so (1) applies with an arbitrarily small extra allowance. One can shrink $\epsilon_r$ once to include an endpoint. This uses the order of limits defining $E$.

For example, write $E=3+3t^2$ with $t\ge0$ sufficiently small. The bound is $1/2+t^3+o(1)$. Also
$$
          |\operatorname{tr}PQR-1|\le t^3+o(1).
$$
Remove the stationary rank-one terms from the unsigned matrices. Mixed products vanish by the two marginal identities. The remaining macroscopic squared Frobenius sums are $E_P-1,E_Q-1,E_R-1$. Use finite leading truncations on all three, bound the absolute trace by the product of their Frobenius norms, then pass to the limit by the uniform operator tail and apply arithmetic-geometric means. Hence for real signs the weighted proportion of positive loose triangles is at least
$$
          \frac12-\frac{1/2+t^3}{2(1-t^3)}-o(1)
                  =\frac14-\frac{3t^3}{4(1-t^3)}-o(1).           \tag{7}
$$
Use weights $1/(d_xd_yd_z)$ per triangle. Under regularity ordinary counting gives the same conclusion. The construction in §5 attains (6) over a wider density range, and §6 attains both (6) and (7).

## 5. Realizing the cubic loss with a real test

Take $0\le t\le1/3$. Start with three copies of $V=\mathbb F_2^2$, with compatible indices $i+j+k=0$, and signs as in [signed tip stability (2)](signed-tip-stability.md),
$$
      a_{ij}=(-1)^{[i,j]+Q(j)},\qquad b_{jk},c_{ki}\text{ cyclic}.
$$
Their product is positive exactly on compatible index triples, by the quadratic identity for $Q$. Their mean product on the full index cube is $-1/2$. Add one independent binary coordinate in $\{\pm1\}$ to each index, denoted $u,v,w$ respectively. On each compatible index triple put the conditional law
$$
      \Pr(u,v,w\mid i,j,k)=
       \big(1-t(a_{ij}uv+b_{jk}vw+c_{ki}wu)\big)/8.              \tag{8}
$$
The mean of each bit is zero and the bracket is in $[1-3t,1+t]$. With compatible index triples uniformly weighted, each enlarged part has the uniform law. The relative pair kernel on the first two parts is $1-t a_{ij}uv$ and the signed kernel is $a_{ij}-tuv$, with cyclic versions. Each unsigned energy is $1+t^2$. Expanding the traces and averaging over $u,v,w$ kills every mixed term, giving
$$
        \operatorname{tr}ABC=-1/2-t^3,\qquad
        \operatorname{tr}PQR=1+t^3/2 .
$$
Thus the positive proportion is $1/4-3t^3/(8(1+t^3/2))$.

Here is a physical realization at each fixed $0<d\le 1/(1+t)$. Give the letters also independent tag coordinates running over a cyclic group of order $M$ in each part. Require the three tags to sum to zero. For each of the $16M^2$ compatible triples of indices and tags independently, choose a uniform sign $\omega$, and in the two-point coordinates use the full Latin table $uvw=\omega$. Keep each available entry with probability $d$ times the bracket in (8), using independent choices conditional on the table. The index and tag of a missing part are unique, and the two given bits determine the remaining bit once $\omega$ is fixed. This is partial Latin.

At a given pair the remaining bit is uniform before retention, so the expected pair indicators are $d$ times the indicated unsigned kernels. Each degree has expectation $8Md$. As in [frame realization §2](frame-realization.md), bounded independent blocks give $o(M)$ errors in all degrees and $o(M^2)$ errors in all cuts with probability tending to one. The same cut claim holds for the signed shadows. The fixed eight-class kernels therefore give the limiting macroscopic singular values and traces by cut-to-operator comparison. Signs have product one on every actual entry. This proves sharpness of (6) at $r=4$ on asymptotically regular tables.

For $d\le 1/(2(1+t))$ first realize $2d$ and then take a direct product with one colour of a growing [three stars](three-stars.md) system as in [frame examples §4](frame-examples.md). The same kernels and signs persist and the count of four-entry sets on at most seven letters is $o(n^3)$. This last assertion concerns subcubic counts and does not produce a BES-free table.

## 6. Sharp positive proportion as well

For $0\le t\le1/12$ keep the same construction but replace the bracket of (8) by
$$
          1-4t\,1_{\{i=j=k=0\}}(uv+vw+wu).                       \tag{9}
$$
This is between $1-12t$ and $1+4t$. Now the relative unsigned pair kernel on the first two parts is
$$
                     1-t\,(2u1_{i=0})(2v1_{j=0}) .
$$
Each factor in parentheses is a unit vector orthogonal to functions of the old index. The signed pair kernel is the old $a_{ij}$ plus the **same** perturbation, since $a_{00}=1$. Thus each unsigned energy is still $1+t^2$ and the traces are
$$
        \operatorname{tr}ABC=-1/2-t^3,\qquad
        \operatorname{tr}PQR=1-t^3 .
$$
The positive proportion in (7) is attained exactly in the limit. The physical construction works unchanged at fixed $0<d\le1/(1+4t)$, or at $0<d\le1/(2(1+4t))$ with subcubic counts required. These sufficient density ranges need not be best possible. In particular for every fixed $0<d<1/2$, the optimal limiting real-sign positive proportion among asymptotically regular subcubic examples of energy $3+3t^2$ is
$$
                 \boxed{\ \frac14-\frac{3t^3}{4(1-t^3)}\ }
$$
throughout some interval $0\le t\le t_0(d)$ with $t_0(d)>0$. As in §4 all energies are taken on subsequences with fixed-index singular limits. The same formula holds for every fixed $0<d<1$ on dropping the subcubic requirement.

## 7. A numerical interval without an optimization of constants

For $r=4$ we can take $\epsilon_4=3/10^6$ in (1). Here are details so the claim does not require a compactness modulus. Assume $q\ge1/2$ and $\epsilon\le3/10^6$. Then $3\le E_0\le 3+\epsilon$. On each side the total squared mass at or below $1/3$ plus four times the sum of squared deviations from $1/2$ on the other singular values is at most $\epsilon$, by the slack estimate of §1. The total count $m$ above $1/3$ over the three blocks is at most $9E_0<28$, and
$$
      |E_0-m/4|\le 3\epsilon+3\epsilon/4+\sqrt{28\cdot3\epsilon/4}<1/8.
$$
Hence $m=12$, and every leading singular value is between $.499$ and $.501$. Removing the three tails costs at most $3\sqrt\epsilon\, E_0$ in trace, leaving absolute leading trace greater than $.484$. Since $3(.501)^3<.484$, the counts are all four. Since $2\sqrt{4-.6^2}(.501)^3<.484$, each $d_X,d_Y,d_Z<.6$.

In (3) the lower coefficient of $d_Z$ is at least $.499\cdot.8>1/3$, and (2) bounds the projected norm by $3\sqrt{H_A}$. Use Euclidean norms over the three inequalities and $\lambda\le\sqrt{3\epsilon}\le.003$ to obtain
$$
        (1-6\lambda)\sqrt{\textstyle\sum d_X^2}\le 9\sqrt H,
         \qquad \sum d_X^2\le100H.
$$
Thus the error in (5) is at most $100\sqrt u\,H$ and $105\sqrt u<1$, as needed. For (6) at the right endpoint, one may also scale the compressed off-diagonal matrices together by a factor $1-o(1)$ to enforce the exact energy budget. Positive semidefiniteness persists by convexity with the identity. Consequently the boxed formula in §6 applies at least for
$$
       0\le t\le \min\{1/1000,(1/(2d)-1)/4\}
$$
in the subcubic regime, with $2d$ replaced by $d$ if that restriction is omitted.

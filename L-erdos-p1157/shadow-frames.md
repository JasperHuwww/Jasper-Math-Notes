# A signed triangle bound and finite frames for nonconstant shadows

[PROOF, provisional hand proof] This replaces the constant-cut assumption in [phase triangles](phase-triangles.md) by measurable costs of the three **unsigned** shadows. Near equality in this bound will be used in [frame probes](frame-probes.md). No small BES count is assumed in either estimate.

## 1. Statement

Let $T$ be a partial Latin table on three sets of size $n$. Suppose each nonisolated letter has degree at least $\kappa n$, for some fixed $\kappa>0$, and $T$ is nonempty. Ignore isolates. Write $d_x=\deg(x)/n$, $d=|T|/n^2$, $p_x=d_x/(dn)$, and likewise on the other parts. Thus $p$ on each part is the marginal of a uniform actual entry. These hypotheses give $d\ge\kappa^2$. A fixed positive density suffices to find such a subtable by repeatedly deleting the entries at a low-degree letter, at most $3\kappa n^2$ deletions. Statistics below refer to the table being tested.

On $XY$ use the unsigned and signed matrices
$$
   P_{xy}=\frac{F(x,y)}{n\sqrt{d_xd_y}},\qquad A_{xy}=P_{xy}a(x,y),
$$
where $F$ indicates the shadow. Write $Q,B$ and $R,C$ on $YZ,ZX$. The signs $a,b,c$ have product one on every actual entry. We allow $o(n^2)$ exceptions, uniformly for the tests being studied. Repair one sign per exception using Latin uniqueness. The change to any normalized trace below is $o(1)$.

Take a subsequence on which each fixed-index singular value of the three unsigned matrices converges, padding by zeros. Set
$$
 E_P=\sum_{i\ge1}(\lim_n \sigma_i(P))^2,\qquad
 E=E_P+E_Q+E_R .
$$
The order of summation and limit matters. The following holds uniformly in the sign test.
$$
 \frac1{n^3}\sum_{\text{shadow triangles}}
        \frac{a(x,y)b(y,z)c(z,x)}{d_xd_yd_z}
       =\operatorname{tr} ABC \ \ge\ -E/6-o(1).                   \tag{1}
$$
In the complex case take real parts. For real signs the weighted mass of positive **loose** triangles is at least $\operatorname{tr}(PQR)/2-E/12-o(1)$ in the same normalization. The bound can be vacuous. For constant positive cut density and almost regular degrees we recover $E=3$ and $\operatorname{tr}(PQR)\to1$. Balanced disjoint unions of any fixed number of the four-class examples of [signed tip stability](signed-tip-stability.md) attain (1), with $E$ three times the number of components. The same holds for unequal component sizes bounded below in proportion.

Suppose **real** tests attain equality asymptotically in (1). Then
$$
           E_P=E_Q=E_R=r/4\qquad (r\text{ an integer},\ r\ge4).    \tag{2}
$$
After passage to a further subsequence each part has a fixed **finite** list of nonzero vectors in $\mathbb R^r$, taken modulo sign. Each vertex receives one such vector, and an individual orientation. If $u_x,v_y,w_z$ include these orientations, then
$$
  A_{xy}=-2\sqrt{p_xp_y}\langle u_x,v_y\rangle+o_{\rm op}(1),
  \quad P_{xy}=2\sqrt{p_xp_y}|\langle u_x,v_y\rangle|+o_{\rm op}(1) .\tag{3}
$$
Errors here are operator norms of matrices. There are cyclic versions. The marginal vector laws tend to isotropic laws with second moments $I_r/4$. On all but $o(n^2)$ actual entries the three vectors can be independently reoriented to sum to zero with pairwise strictly negative scalar products. The sign $a$ on such entries is minus the sign of the original oriented scalar product, and likewise on the other two sides. In particular every unsigned shadow has bounded limiting rank, even if its density is far from constant.

## 2. Compression with an unsigned cost

All the matrices are bounded in Frobenius norm by $1/\kappa$, and their entries by $1/(\kappa n)$. The block matrix of [phase triangles §1](phase-triangles.md) with $A,B,C$ and identity diagonal is positive semidefinite by scaling each actual entry's rank-one form by the inverse square roots of the three degrees. For $A$ let $L$ be the singular truncation to values above a fixed $\rho>0$. We claim
$$
                         \limsup\|L\|_F^2\le E_P .               \tag{4}
$$
For each fixed $j$, the best rank-$j$ truncation $P_j$ satisfies $\|P-P_j\|_{\rm op}\le1/(\kappa\sqrt{j+1})$. At any fixed accuracy $\epsilon>0$, the entrywise modulus $|L|$ is within $\epsilon$ in Frobenius norm of matrices of bounded nuclear norm, with bound depending only on $\kappa,\rho,\epsilon$. Indeed the retained rank is bounded and each singular vector has entries bounded by $1/(\kappa\rho\sqrt n)$ by the row and column norms. Quantize the scaled vectors to a finite grid to approximate $n|L|$ uniformly, then divide by $n$. The result has bounded rank and Frobenius norm. Hence
$$
  \|L\|_F^2\le\langle P,|L|\rangle_F
        \le \|P_j\|_F\|L\|_F + O_\kappa(\epsilon)
                              +O_{\kappa,\rho,\epsilon}(1/\sqrt{j+1}).
$$
Take limits first in $n$, then $j$, then $\epsilon$ to get (4).

On each vertex space project onto the sum of the incident retained singular spaces, compressing all three matrices at once. The discarded operator norms are at most $2\rho$ and the squared Frobenius norms retained are at most the sums over the first $O_{\kappa,\rho}(1)$ singular values squared. Each such fixed leading sum has limsup at most the corresponding energy by (4) at arbitrarily small fixed thresholds. The trace error is $O_\kappa(\rho)$ by two Frobenius norms. The diagonal stays the identity on the compressed spaces. Apply (2) of [phase triangles](phase-triangles.md) and let $\rho$ decrease. This proves (1).

## 3. Equality and the pair laws

Take a slow diagonal of the compressions so the operator error tends to zero and the three squared norms are at most $E_P+o(1),E_Q+o(1),E_R+o(1)$ respectively. Equality forces all three estimates to be tight. For a singular value $s$ the slack in (3) of the phase note dominates $s^2/6$ below $1/3$ and $(2s-1)^2/6$ above. Thus, for each matrix, finitely many singular values tend to $1/2$ and the remaining squared sum in the compression tends to zero. Pass to fixed leading counts. If they are $r_A,r_B,r_C$, the absolute trace is at most $\min(r_A,r_B,r_C)/8+o(1)$ by the leading ranks and norms. Equality requires their average to equal their minimum. This proves (2), since $P\sqrt{p_Y}=\sqrt{p_X}$ gives $E_P\ge1$.

As in [signed tip stability §2](signed-tip-stability.md), choose orthonormal columns $U,V$ with the compression of $A$ equal to $-UV^\top/2+o_F(1)$. The trace forces the $r$ corresponding columns of $CU$ and $B^\top V$ to have norms $1/2+o(1)$ and to agree up to $o_F(1)$, by the upper bounds on the operator norms and equality in Cauchy. Their Grams tend to $I_r/4$. Orthonormalizing $-2CU$ gives $W$ and the other two compressed matrices are $-VW^\top/2,-WU^\top/2$ up to $o_F(1)$ by exhaustion of their squared norms. The full matrices have these approximations in operator norm. Replace $U,V,W$ simultaneously by $-2AV,-2BW,-2CU$ respectively, changing each by $o_F(1)$ and ensuring all entries are $O_\kappa(1/\sqrt n)$.

Write $u_x=U_x/(2\sqrt{p_x})$ and similarly $v_y,w_z$. These vectors are bounded, with marginal second moments tending to $I_r/4$. Put $J=-UV^\top/2$. We have
$$
        \langle A,J\rangle_F=E_P+o(1),\qquad
        \||J|\|_F^2=E_P+o(1).
$$
By the same grid argument as in §2 applied to $|J|$,
$\langle P,|J|\rangle_F=E_P+o(1)$. In fact the lower bound is the signed pairing and the upper bound follows by taking $j$ large. With $j=j(n)$ tending to infinity sufficiently slowly, $\|P_j\|_F^2\to E_P$ and $\langle P-P_j,|J|\rangle_F\to0$. Thus $\|P_j-|J|\|_F=o(1)$, proving the operator claim in (3) before rounding.

Pass to a compact limiting law on the vectors and signs of a uniform actual entry. Write $\mu_X,\mu_Y,\mu_Z$ for its marginal vector laws. The pair law on $XY$ is exactly
$$
        2|\langle u,v\rangle|\,d\mu_X(u)d\mu_Y(v).               \tag{5}
$$
Indeed $P_{xy}\sqrt{p_xp_y}=F(x,y)/|T|$, so the operator estimate tests all continuous products, which determine the joint law. A zero scalar product therefore has zero probability in this pair law. Equality of the two pairings above gives $a=-\operatorname{sgn}\langle u,v\rangle$ almost surely, by testing their nonnegative difference on actual entries. Both arguments apply cyclically.

On an actual entry evaluate $\|u_x+a v_y+c w_z\|^2$. Its mean tends to zero, since the norm terms contribute $3r/4$ and each of the three doubled mixed terms contributes $-4\int\langle u,v\rangle^2\,d\mu_Xd\mu_Y=-r/4$ by (5) and $ac=b$. Thus on the limit, after reorientation, the three vectors sum to zero and all three inner products are negative almost surely.

## 4. A compact completion law has finite support

Let $X_*,Y_*,Z_*$ denote the compact vector supports enlarged by their negatives. For each $u\in X_*$ the marginal equation in (5) holds by continuity. With $a_0=\|u\|^2$ and $t=|\langle u,v\rangle|$ this gives
$$
      \int t\,d\mu_Y=1/2,\qquad \int t^2\,d\mu_Y=a_0/4.           \tag{6}
$$
In particular $a_0\ge1$. There is always $v\in Y_*$ with $0<\langle u,v\rangle<a_0$, since $\int t(a_0-t)=a_0/4>0$.

For **every** $u\in X_*,v\in Y_*$ with $\langle u,v\rangle>0$ we have
$$
     u-v\in Z_*,\qquad \langle u,v\rangle\le\min(\|u\|^2,\|v\|^2).\tag{7}
$$
To see this, orient the original representatives and approximate by actual limiting pairs satisfying the almost sure conclusion of §3. Every neighbourhood has positive pair probability by (5). The orientation giving positive dot product forces the third vector to be $\pm(u-v)$, and the two other dot products give the bounds. Take limits. All permutations of (6),(7) hold. In particular compactness does not require the two inequalities at limiting pairs to be strict.

If $u$ is approached by other points $u_i$ of its own support, take a limiting direction $e$ of $(u_i-u)/\|u_i-u\|$. At $v$ supplied by (6) put $w=u-v$. The two moves
$$
       v'\longmapsto u-v'\longmapsto u_i-(u-v')
               =v'+(u_i-u)
$$
are legal by (7) for all $v'\in Y_*$ in a fixed neighbourhood of $v$ and all sufficiently large $i$. Indeed the two required dot products at the limit are $\langle u,v\rangle$ and $\langle u,w\rangle$, both strictly positive. Iterate the moves from $v$ and let $i$ increase, taking the integer part of $s/\|u_i-u\|$ steps for each sufficiently small positive $s$. Compactness gives a nondegenerate segment $v+se$ in $Y_*$.

No support can contain a segment. Relabel such a segment as $u(x)=u_\perp+xe$ in $X_*$, with $u_\perp\perp e$. Reverse $e$ and shrink the open interval if necessary to have $x>0$. At an interior $x$ choose $v=v_\perp+y_0e$ as in (6). Keep it fixed on a smaller open interval of $x$ on which both strict inequalities hold. Put $A_0=\langle u_\perp,v_\perp\rangle$. For fixed $x$ the set of $y$ with $v_\perp+ye\in Y_*$ contains the entire interval
$$
       -A_0/x<y<x+(\|u_\perp\|^2-A_0)/x .
$$
Indeed its intersection with that interval is nonempty and relatively closed. It is relatively open by the two moves above using $u(x)$ and $u(x+\delta)$ for any sufficiently small positive or negative $\delta$. But by (7) the upper endpoint is also an upper bound for **all** $y$ on this line belonging to $Y_*$. Hence the supremum is $x+(\|u_\perp\|^2-A_0)/x$ for every $x$ in an open interval. Multiplying by $x$ contradicts the nonzero quadratic coefficient.

Thus the three compact supports are finite. Round each vector to its nearest support point. The mean squared errors tend to zero by compactness and weak convergence, so (3) survives in operator norm. On the finite rounded joint law all atoms outside the required relations have total mass $o(1)$, giving the assertion of §1.

## 5. Exact finite records and their sizes

Identify opposite representatives, retaining their individual orientation as a gauge. Write $p_i,q_j,r_k$ for the strictly positive limiting class masses on the three sides. A cross pair has positive probability exactly when its dot product is nonzero. Its unique completing class is the line with representative $u_i-\operatorname{sgn}\langle u_i,v_j\rangle v_j$, where here and below a line label retains the length. At every supported triple
$$
   \pi_{ijk}=2p_iq_j|\langle u_i,v_j\rangle|
            =2q_jr_k|\langle v_j,w_k\rangle|
            =2r_kp_i|\langle w_k,u_i\rangle| .                  \tag{8}
$$
For each class choose its orientation once. Up to the vertex gauges, the pair sign is a fixed function of the two classes on all but $o(n^2)$ occupied pairs.

There is even a bound on the number of support points depending only on $\kappa$. Here is a compactness argument for uniformity. The bound $r\le4/\kappa^2$ and the uniform vector norm bounds of §3 apply to every resulting system. If their support sizes are unbounded, take fixed $r$, weak limits of the three laws and Hausdorff limits of their symmetrized compact sets. For example, the latter follow by extracting the distance functions on finite grids and using their common Lipschitz bound. Each law is carried by the corresponding limiting set. Equations (6) hold on the entire limiting sets by boundedness and continuity, and (7) passes to them by strict positivity of its premise. The proof of §4 therefore applies even to points of zero limiting mass. Moreover the large finite sets have two distinct points at distances tending to zero. Pass to limits of those points and of their difference directions. Use (6) in the limit to choose the starting $v$, and approximating starting points in the finite sets. Iteration of the same two moves inside each finite set gives a segment in the limiting set, again impossible. This also bounds the separation of distinct representatives away from zero in these systems. We give no effective numerical bound here.

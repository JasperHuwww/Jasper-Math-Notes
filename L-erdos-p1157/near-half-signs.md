# Sharp quadratic loss for real signs near the density cap

[PROOF, provisional hand proof] This argument uses the leading singular space penalty from [frame excess §§1–3](frame-excess.md) and the four-class rigidity at the constant kernel. It does **not** assume energy saturation, fixed energy, a spectral gap on the shadow, or an additive chart.

**Update, 2027-01-01.** [Exact signs](exact-half-signs.md) gives an exact lower envelope and a shorter proof based on the eight local minimizing responses. See also [hole arithmetic](hole-arithmetic.md) for the off-grid orders and [irregular signs](irregular-half-signs.md) for the different exponent without regularity.

## 1. Result

Use asymptotically regular partial Latin tables of limiting density $d$, with $o(n^3)$ four-entry sets on at most seven letters. Let $p$ be the proportion of loose triangles with positive product for real signs on the three shadows having product one on all but $o(n^2)$ actual entries. Write
$$
                      \delta=1/(2d)-1 .
$$
Then the infimum of limiting proportions is
$$
                \boxed{\quad 1/4-\tfrac3{16}\delta^2
                                    +o(\delta^2)\quad}             \tag{1}
$$
as $\delta\downarrow0$. This also holds for the more restrictive six-vertex sign tests of [signed tip stability §6](signed-tip-stability.md). With no restriction on the four-entry count it holds at $\delta=1/d-1$ as $\delta\downarrow0$. The limit in order comes **first** at each fixed $d$. No uniform rate in order is claimed.

We first work on finite probability spaces. Let an actual triple have marginals $\mu_X,\mu_Y,\mu_Z$, and carry three real signs $a,b,c$ with $abc=1$. The three pair densities relative to products of marginals are $P,Q,R$ on $XY,YZ,ZX$, bounded by $\rho=1+\delta$. The signed pair densities are $A,B,C$, for example $A=P\,\mathbb E(a\mid X,Y)$. The signs need not be determined by these coarsened pairs. Take all operator norms, moments and traces in marginal measures. Put $D=\operatorname{tr}PQR$ and $q=-\operatorname{tr} ABC$. We prove
$$
                  \tfrac12-q/(2D)\ge 1/4-3\delta^2/16-o(\delta^2) . \tag{2}
$$
The error is uniform over the finite spaces. All little-oh estimates may equivalently be read on an arbitrary sequence with $\delta\downarrow0$, after subsequences. Section 6 transfers to the physical tables.

Each unsigned matrix has both marginal integrals one. Writing $J$ for a constant-one kernel,
$$
  W_{XY}=\rho J-P\ge0,\quad L_{XY}=P-J=\delta J-W_{XY},\qquad
  \|L_{XY}\|_{\rm op}\le\delta,\quad\|L_{XY}\|_F^2\le\delta .       \tag{3}
$$
Indeed $W$ has marginal integrals $\delta$, and on mean-zero inputs $L=-W$. Row and column absolute integrals of $L$ are at most $2\delta$. Use cyclic versions without further mention. Hence $D=1+O(\delta^2)$, by the three centered factors, one operator norm and two Frobenius norms. We may assume $q\ge D/2$.

## 2. A preliminary estimate from the large singular spaces

The three signed matrices have the positive block condition of [phase triangles §1](phase-triangles.md) by averaging the rank-one forms for the actual triples. Their summed squared Frobenius norm is at most $3+3\delta$. Use the notation $H,u_A,u,d_X$ of frame excess §§1–3 with $r=4$, and write $\lambda$ for the **largest operator norm** of the three trailing blocks after rank four. The proof of §1 there still gives four singular values tending to $1/2$ on each side, since $q\ge1/2-O(\delta^2)$. In fact $u=O(\delta)$ by the slack bound. The inequalities (2),(3) of that note apply unchanged, giving total squared singular deviations and total squared misalignment $O(H)$. Using the operator tail $\lambda$ instead of $\sqrt{u_A}$ in the last trace estimate of §3 there gives
$$
    3q\le 3/2-H+O(\lambda(u+H)),\qquad
                   H=O(\delta^2+\delta\lambda).                  \tag{4}
$$
We will improve $\lambda=O(\sqrt\delta)$ to $O(\delta)$.

Write $U,V$ for the first four orthonormal singular lists at $A$, negating its right list, so $A V=-U S_A$. Put $W_0=-CU-B^*V$. These three lists have uniformly bounded rows since the signed densities are bounded and the retained singular values exceed $1/3$. For vertex vectors write $u_x=U(x)/2,v_y=V(y)/2,w_z=W_0(z)/2$. The following estimate on a uniform actual entry is important:
$$
               \mathbb E\|u_x+a v_y+c w_z\|^2=O(H).               \tag{5}
$$
To see this, four times the left side equals
$$
          8-2\operatorname{tr}S_A-\|CU+B^*V\|_F^2 .
$$
Here $ac=b$. The Schur penalty gives $\|CU-B^*V\|_F^2=O(H)$ with the negated right list. Therefore the last squared norm is twice the sum of the leading squared singular values of $B,C$ up to $O(H)$, by the misalignment bound. Also $\operatorname{tr}S_A=1+\operatorname{tr} S_A^2+O(H)$. The leading squared sum of the three matrices is at least $3-O(H)$ by the leading singular cube argument in frame excess §3. These prove (5). In particular $W_0$ has Gram tending to the identity, by alignment and the limiting singular values.

## 3. Rounding with a controlled exceptional mass

We claim that there are four-class labels on the vertices and gauges on the signs so that the actual probability of any incorrect pair sign or incompatible index triple is $O(H)$. The required arrays $a^0,b^0,c^0$ are the canonical four-class signs of [signed tip stability](signed-tip-stability.md), with positive product exactly on $i+j+k=0$ in $\mathbb F_2^2$.

First take weak limits of the bounded vectors and the actual signs. The vector pairs have limiting product laws by (3). The signed kernels have approximations $-2\langle u_x,v_y\rangle$ and their cyclic versions in Frobenius norm up to $o(1)$ by the leading alignment and $u=o(1)$. For clarity, $B^*V=-W_0/2+o_F(1)$ and $CU=-W_0/2+o_F(1)$, and the leading spaces on the other ends are exhausted. Since $|A|\le P\le1+\delta$ and $\|A\|_F^2\to1$, the absolute limiting reading is one and it determines the actual sign almost surely. By (5) or [signed tip stability §§3–5](signed-tip-stability.md), the limiting vectors on each part are four orthogonal unit lines, with mass $1/4$ each. Choose representatives with the canonical pair signs.

Partition by nearest limiting lines, adjusting the vertex signs to orient the vectors. On each part all but $o(1)$ mass is within any prescribed small constant $\eta$ of the four representatives. Consider the first part. For every $x$ the other two vertices conditioned on $x$ are each within total variation $\delta$ of their marginal laws. Thus with conditional probability $1-o(1)$ both are within $\eta$ of representatives. Unless the residual in (5) exceeds $\eta$ in norm, $u_x$ is then within $3\eta$ of a signed sum of two such representatives. The unit sums lie on the first four lines. Every sum of length $\sqrt3$ has one coordinate of magnitude $3/2$ and three of magnitude $1/2$ in the second basis. The exceptional coordinate gives the **only possible second label** in any representation of this longer sum. Choose $\eta$ small enough to separate all distinct candidates. Thus for an $x$ farther than $3\eta$ from all signed first representatives, the probability of residual norm exceeding $\eta$ is at least $1/2$ for all late spaces. This follows since any one second label has conditional probability at most $1/4+o(1)$. By (5) the mass of these $x$ is $O(H)$. Apply the same argument on the other parts, using $abc=1$ to rotate the residual.

Outside these three exceptional sets and the residual event of mass $O(H)$, all signs and labels obey the exact rules by separation of the finitely many signed sums, taking $\eta$ sufficiently small. In particular with $A^0=a^0 P$ and cyclic versions,
$$
        \|A-A^0\|_1=O(H),\qquad \|A-A^0\|_F=O(\sqrt H) .          \tag{6}
$$
Gauges preserve traces and singular values. The kernel $a^0$ has rank at most four, and $\|a^0 L_{XY}\|_{\rm op}\le16\delta$ by splitting into its sixteen rectangles. Singular value approximation and (4) now give
$$
       \lambda\le16\delta+O(\sqrt H),\qquad
           \lambda=O(\delta),\qquad H=O(\delta^2).               \tag{7}
$$
Indeed the resulting quadratic inequality for $\lambda/\delta$ bounds it by a constant.

## 4. Sign errors cannot improve the leading coefficient

Write $p_X,p_Y,p_Z$ for the four label laws, $e_X=p_X-\mathbf u$ with $\mathbf u$ uniform on the four labels, and likewise on the other parts. We have
$$
                         \|e_X\|=O(\delta).                       \tag{8}
$$
Indeed, for each first label $i$, the conditional second and third label probabilities given $i$ differ by $O(\delta^2)$ after translation by $i$, by the actual error and $p_X(i)\to1/4$. They are within $O(\delta)$ of their respective marginal laws by (3). Average over the four translations with equal weights, then rotate.

We show
$$
              \operatorname{tr} ABC\ge
                   \operatorname{tr} A^0B^0C^0-o(\delta^2).       \tag{9}
$$
Call a vertex exceptional if the marginal integral in either incident direction of the absolute error in (6) exceeds $\sqrt\delta$. Their masses are $O(\delta^{3/2})$ by (7). Two such vertices in an independent triple cost $O(\delta^3)$ as all densities are bounded.

With none exceptional, expand by the three errors. Terms with two or more errors cost $O(\sqrt\delta\,\delta^2)$ by conditioning on their common vertex. Each one-error term is nonnegative for sufficiently small $\delta$. Indeed $A-A^0=-a^0 |A-A^0|$, and at fixed $x,y$ the mean over the third vertex of $a^0 B^0 C^0$ is $-1/2+O(\delta)$ by (8), the row bounds (3) and the compatibility rule. Omitting exceptional third vertices changes this by $o(1)$.

With just $x$ exceptional, one may replace $B$ by $B^0$ at cost $O(\delta^{3/2}\delta^2)$ and include all $y,z$ at cost $O(\delta^3)$. For fixed $x$ the signed trace integrand averaged over $y,z$ is at least $-1/2-O(\delta)$ since $\|B^0\|_{\rm op}\le 1/2+O(\delta)$ and both outside vectors have norm at most $1+\delta$. The operator estimate follows from (3) and (8) since the canonical sign matrix has orthogonal rows. At the ideal signs the same average is $-1/2+O(\delta)$ for every $x$ by (3),(8). Multiply the difference by the exceptional mass and rotate to get (9). This step keeps the bound one-sided even for errors concentrated along a few vertices.

## 5. The price of a change in the conditional label laws

All integrals below without an actual-law qualifier use independent vertex marginals. Write $I$ for the indicator of $i+j+k=0$. Define
$$
       D_x(j)=\Pr_{\rm actual}(Y_j\mid x),\qquad
       S_X=\mathbb E_x\|D_x-\mathbf u\|^2,\quad
       S=\sum S_X,\qquad B_*=\sum\|e_X\|^2 .
$$
Here $D_x$ is a probability vector, distinct from the scalar $D$ of §1. Define the other conditional vectors cyclically. The analogous third law at $x$, indexed by $k=i+j$, equals $D_x(j)$ with total mean absolute error $O(\delta^2)$ by (7). All centered conditional probabilities are $O(\delta)$ uniformly by (3),(8).

Expand $PQR$ as a pointwise product around one and integrate with $I$. Constant, linear and quadratic terms give respectively
$$
          1/4+O(\delta^3),\qquad B_*+O(\delta^3),\qquad
                       S-2B_*+O(\delta^3).                       \tag{10}
$$
For the constant term use the product of the three class laws. For the linear term in $L_{XY}$, integrate against $e_Z(i+j)$, since $L_{XY}$ has mean zero. The actual law of $i+j$ differs from $p_Z$ in total variation by $O(\delta^2)$ and under independent input labels its departure from uniform is $O(\delta^2)$ by convolution. For the quadratic term at $x$, use
$$
      \mathbb E_x\sum_j (D_x(j)-p_Y(j))(D_x(j)-p_Z(i+j)).
$$
The replacement of the third conditional law here costs $O(\delta^3)$. Expanding gives $S_X-\|e_Y\|^2-\|e_Z\|^2+O(\delta^3)$ since the shifted $D_x$ averages to $p_Z$ up to $O(\delta^2)$ and $p_X$ is $O(\delta)$ from uniform. This proves (10).

For either $I$ or the constant one, the cubic term is the negative of the integral with the three $W$ factors, up to $O(\delta^3)$. This uses (3), since any two $W$ factors have integral $\delta^2$. Write $J_c=\int I W_{XY}W_{YZ}W_{ZX}$ and $J_a$ for the same integral without $I$. Then
$$
       J_c\le \delta^2/4+(S-B_*)/3+O(\delta^3).                  \tag{11}
$$
To see this, bound $W_{YZ}\le\rho$. The other two factors at fixed $x$ give on compatible labels the dot product of two vectors with entries $\rho p_Y(j)-D_x(j)$ and their third analogues at $i+j$. Each has sum $\delta$. Apply Cauchy in the form of the mean of their squared norms. The first squared norm has integral
$$
         \delta^2/4+S_X-\|e_Y\|^2+O(\delta^3)
$$
by expanding around its mean $\delta p_Y$. The other has $e_Z$ instead. Rotate and average. Also $S\ge B_*$ by Jensen.

Now (9) implies that the weighted positive numerator $(D-q)/2$ is at least $\int I PQR-o(\delta^2)$. Subtract this integral from $D/4$. By (10),(11) the result is at most
$$
       J_c-J_a/4-(S-B_*)+O(\delta^3)
             \le 3\delta^2/16-\tfrac34(S-B_*)+O(\delta^3),
$$
using $J_a\ge J_c$. Since $D=1+O(\delta^2)$, this proves (2). In particular equality to second order forces $S-B_*=o(\delta^2)$, $J_c=\delta^2/4+o(\delta^2)$ and $J_a-J_c=o(\delta^2)$. In fact $B_*=o(\delta^2)$ as well. Each conditional vector $D_x$ is within $o(\delta)$ of $p_Y$ in root mean square by this Jensen equality. The corresponding third vector is within $o(\delta)$ of $p_Z$ by the same argument, using the expansion with the reversed conditional vector. Their translation discrepancy has mean $O(\delta^2)$, so $p_Y$ differs from **each** translate of $p_Z$ by $o(\delta)$, since each first label has mass tending to $1/4$. Average the translations and rotate.

## 6. Passing to tables

Under regularity one can discard $o(n)$ letters on each part to make the nonzero degrees uniformly $(d+o(1))n$, with $o(n^2)$ deleted entries by Latin uniqueness. Use the resulting entry marginals, and repair the actual signs. The ratios of the normalized traces give the ordinary proportions up to $o(1)$ when the triangle denominator stays bounded below.

For completeness, at each fixed $d$ and each fixed tolerance partition every part into boundedly many classes so replacing the three unsigned and three signed densities by their block averages changes both triple traces by at most the tolerance. The densities in marginal measure are bounded by $2/d$ for large orders. In each matrix keep the singular directions above a small fixed threshold. There are boundedly many and the singular equations bound the corresponding unit functions uniformly. Quantize them on a common finite grid on each part. Conditional expectation onto these partitions thus preserves the six operators to the required operator accuracy, and two bounded Frobenius norms suffice for traces. Pass to limits of the finitely many signed actual triple frequencies and ignore zero-mass classes. The coarsened signed law is allowed in §1. On every positive-mass pair of classes the limiting relative density is at most $1/(2d)$ by [half cap §1](half-cap.md), or at most $1/d$ without the count restriction. Thus (2) applies, and the denominator stays bounded below by (3) at small $\delta$. One may use tolerance $\delta^4$ before sending $\delta$ to zero. This argument requires no quantitative order threshold for the half cap.

## 7. Sharpness

Let $L\ge3$ be odd. Give each vertex one four-class index and four slots with alphabet $\mathbb Z/L$. At a compatible triple of indices $i,j,k$, distinguish one slot at each vertex by the **other indices**, for instance slot $j$ at $X$, slot $k$ at $Y$ and slot $i$ at $Z$. On these three slots impose the idempotent Latin equation $z=(x+y)/2$ with the diagonal deleted. Match the three remaining slots on each part in any fixed order by full Latin equations. Each pair of vertices prescribes the missing index and the missing slots uniquely if allowed, so this is a regular partial Latin table of density $1-1/L$.

On independent vertices with compatible indices the three shadow conditions mean that the distinguished slot values are all different, of probability $(1-1/L)(1-2/L)$. At incompatible indices the two slots tested at each vertex are different since each pair uses its own compatible completion. All six readings are independent and the probability is $(1-1/L)^3$. Use the canonical signs or their individual vertex realization from signed tip stability §6. The positive fraction on all shadow triangles is therefore
$$
    \frac{1-\delta_L^2}{4-\delta_L^2}
       =\frac14-\frac{3\delta_L^2}{16(1-\delta_L^2/4)},\qquad
                   \delta_L=1/(L-1).
$$
Append a growing full Latin coordinate to make the original entries negligible. One can decrease the density by independent thinning while preserving the limiting proportion. Every loose triangle uses three distinct entries, so its retention probability is the cube of the retention rate, and the count concentrates since changing one entry affects $O(n)$ triangles. The degree concentration follows directly from independence. For the subcubic case take the product with one colour of three stars as in [frame examples §4](frame-examples.md). The sign test ignores the new coordinate. The proportions on all triangles are preserved by multiplication, and actual triangles are negligible. At any small $\delta>0$ choose $L$ with the largest $\delta_L\le\delta$, giving $\delta_L=\delta+O(\delta^2)$. This proves (1).

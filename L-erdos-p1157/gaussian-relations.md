# Approximate real relations on the diffuse extremum

[PROOF, provisional hand proof] The extremal condition used here is the variational test of [diffuse extremum §1](diffuse-extremum.md). The Gaussian argument is included in detail. It is an equality argument for a convolution inequality. No stability theorem for that inequality is needed.

## 1. Statement

Assume $d_*>0$ and use a diffuse extremizing sequence with entry law $\mu$. Give the vertices vector labels $A_x,B_y,C_z\in\mathbb R^k$ for fixed $k$. Suppose their three laws are tight and
$$
                          A_x+B_y+C_z\longrightarrow0               \tag{1}
$$
in $\mu$-probability. There is no prescribed speed. Every joint subsequential limit on actual entries is Gaussian, including possibly a point mass. Its means add to zero. The three covariances are the same matrix $\Sigma$ and each cross-covariance is $-\Sigma/2$. Furthermore
$$
                         2d_*\le(\sqrt3/2)^{\operatorname{rank}\Sigma}.
                                                                       \tag{2}
$$
In particular **bounded real labels are asymptotically constant on each axis**. Section 5 allows bounded vectors in Hilbert spaces of unrestricted dimension. We measure the conclusions on vertices with their respective laws, or on entries by the marginal comparison. Tightness in the statement can be checked in either set of laws. The same applies with the sign of the third label reversed for additive charts.

## 2. Integrating translations with sum zero

Take a joint limit $\gamma$, supported on the plane
$$
          \mathcal P=\{(a,b,c)\in(\mathbb R^k)^3:a+b+c=0\}.
$$
Use Euclidean volume on this $2k$-dimensional subspace. By (3) of diffuse extremum, for nonnegative bounded continuous $h_i$,
$$
  \int\prod_i h_i(x_i)^{2/3}\,d\gamma(x)
                 \ \le\ \prod_i\left(\int h_i\,d\gamma_i\right)^{2/3}. \tag{3}
$$
Here $\gamma_i$ are its marginals. Write $\phi_t(v)=(4\pi t)^{-k/2}\exp(-|v|^2/(4t))$ and $u_i=\phi_t*\gamma_i$ for $t>0$. Apply (3) to $h_i(x_i)=\phi_t(y_i-x_i)$ with $y\in\mathcal P$. Integrating over $\mathcal P$ gives
$$
            C_k:=\int_{\mathcal P}\prod_i \phi_t(y_i)^{2/3}\,dy
             \ \le\ \int_{\mathcal P}\prod_i u_i(y_i)^{2/3}\,dy
             =: L(t).                                                 \tag{4}
$$
Indeed the translated integral on the left is constant on the support of $\gamma$, and scaling gives $C_k=(3/2)^k$. All integrals are finite. In the two free variables the volume factor is $3^{k/2}$, and Hölder on the geometric mean of the three pair products bounds $L(t)$ by $3^{k/2}$.

## 3. The reverse inequality and its equality case

First take compactly supported probability laws in the three convolutions, independent of any hypothesis (3). Write $W=\prod_i u_i^{2/3}$ and $b_i=\nabla\log u_i$ at $y_i$. Each convolution solves the heat equation. The orthogonal projection onto $\mathcal P$ has diagonal blocks $2I/3$ and subtracts the mean vector from each coordinate. Consequently
$$
   (\partial_t-\tfrac32\Delta_{\mathcal P})W
                     =\tfrac29 W\,|b_1+b_2+b_3|^2 .                   \tag{5}
$$
Indeed $\Delta_{\mathcal P}\log W=(4/9)\sum_i\Delta\log u_i$ and $|\nabla_{\mathcal P}\log W|^2=(4/9)(\sum_i|b_i|^2-|\sum_i b_i|^2/3)$. Integration over the plane kills the Laplacian. For $t$ in a compact interval away from zero the Gaussian tails dominate the derivatives, since the logarithmic derivatives have polynomial growth for these compactly supported initial measures. Thus $L$ is nondecreasing. After scaling by $\sqrt t$ each density converges in $L^1$ to $\phi_1$ as $t\to\infty$ by translation continuity. The integral is continuous under this convergence. In telescoping one factor use $|u^{2/3}-v^{2/3}|\le |u-v|^{2/3}$ and the pair-product Hölder bound from §2. Hence $L(t)\le C_k$.

For general probability laws truncate and renormalize them separately. The integral at each fixed time converges by the same continuity bound. The convolutions and their spatial gradients converge on compact space-time sets away from zero. On every interval $0<t_0<t_1$ the integral of the right side of (5) for the limiting convolutions is at most $L(t_1)-L(t_0)$ by Fatou. In (4) both end values must equal $C_k$, so $b_1(a)+b_2(b)+b_3(-a-b)=0$ for every $a,b$ and every $t>0$, by positivity and continuity.

Differentiation in $a,b$ makes all three Jacobians the same constant symmetric matrix at each $t$. Integrability forces this matrix to be negative definite. Therefore the $u_i$ are Gaussian with common covariance and means summing to zero. Dividing their characteristic functions by $\exp(-t|\xi|^2)$ gives Gaussian marginals for $\gamma$ with common positive semidefinite covariance $\Sigma$. A negative variance would violate the unit bound on characteristic functions.

## 4. Joint law and rank

The original pointwise inequality at every $y$ in §2 is equality by integration and continuity. After division by $C_k$, its left side is the convolution of $\gamma$ on $\mathcal P$ with an isotropic Gaussian of variance $3t$ per unit direction. Its right side is a Gaussian on $\mathcal P$ with mean the tuple of marginal means. Its covariance is the restriction to $\mathcal P$ of the common block matrix with each diagonal block $\tfrac32(\Sigma+2tI)$ and zero off-diagonal blocks, since the inverse block map preserves $\mathcal P$. Deconvolution leaves the restriction of the common blocks $\tfrac32\Sigma$ on $\mathcal P$. Projecting in ambient coordinates gives the stated covariance blocks. This step also excludes skew cross-covariances for $k>1$.

On the range of $\Sigma$, center and whiten. The two-coordinate Gaussian has block covariance with identity on the diagonal and $-I/2$ off it. Its determinant is $(3/4)^{\operatorname{rank}\Sigma}$. The relative entropy against the product is $-\tfrac12$ times the log determinant, as the expected quadratic terms in the log likelihood cancel by equal traces. This holds for each pair. The budget of [diffuse extremum §4](diffuse-extremum.md) proves (2). For $k=1$ and uniformly bounded labels all limit marginals must be constant, so their variances tend to zero.

## 5. Bounded labels in arbitrary Hilbert spaces

Suppose now that all vectors in (1) have norm at most one, in a real Hilbert space allowed to depend on the table. Then
$$
      \mathbb E_p\|A-\mathbb E_p A\|^2+
      \mathbb E_q\|B-\mathbb E_q B\|^2+
      \mathbb E_r\|C-\mathbb E_r C\|^2=o(1).                         \tag{6}
$$
In fact the scalar result applies to any varying unit directions. Thus the supremum of the directional variances on each part tends to zero, by choosing nearly maximizing directions. Center all three lists at their vertex means. The three means sum to $o(1)$ in norm by the marginal laws and (1). For independent vertices $x,y$ the inner product of their two centered vectors tends to zero in $L^2$, by conditioning on the first vector of norm at most two and using the second directional bound. It therefore tends to zero in probability under the **entry** law too. Indeed any set of pairs of independent mass $u$ has $\mu$-mass at most $u^{1/3}/D$ by (2) of diffuse extremum. Apply this to all three pairs. Expanding the vanishing mean square of the centered sum proves (6).

In particular for every fixed $\eta>0$ the lower limit of the mean square in (1) for unit-ball labels with variance sum at least $\eta$ is strictly positive, uniformly over the dimension and along all attaining sequences. Otherwise take a diagonal subsequence. This is a bounded test. A sequence normalized only by an $L^2$ condition could have unbounded labels.

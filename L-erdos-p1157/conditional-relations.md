# Conditioning on an additive Gaussian factor

[PROOF, provisional hand proof] We work with an ordinary limiting probability law. Section 1 applies to any law satisfying the displayed inequality, without a table assumption. Section 2 is the additional input for the triangular group argument.

## 1. Conditional inequality with the original marginals

Suppose three variables $(X_i,U_i)$ have a joint law such that
$$
          \mathbb E\prod_i f_i(X_i,U_i)
                  \le\prod_i(\mathbb E f_i(X_i,U_i)^{3/2})^{2/3}     \tag{1}
$$
for all bounded nonnegative continuous tests. Use Euclidean spaces of fixed dimensions. Suppose $X_1+X_2+X_3=0$ a.s., with centered common covariance identity on $\mathbb R^d$ and Gaussian joint law as in [Gaussian relations §1](gaussian-relations.md). A centered factor of lower rank can first be restricted to its common range and whitened. Dimension zero is allowed.

Let $\nu_{x_1,x_2,x_3}$ be the conditional law of the three $U$ variables given all the $X$ variables. Write $\pi_{i,x_i}$ for the conditional law of $U_i$ given just $X_i$. Almost everywhere on the sum-zero plane, for all bounded nonnegative Borel functions $g_i$,
$$
       \int\prod_i g_i\,d\nu_{x_1,x_2,x_3}
                     \le\prod_i\left(\int g_i^{3/2}\,d\pi_{i,x_i}\right)^{2/3}.
                                                                       \tag{2}
$$
In particular the individual marginals of $\nu_{x_1,x_2,x_3}$ are exactly the three $\pi_{i,x_i}$. The pair of coordinates $x_1,x_2$ here is equivalent in measure class to Lebesgue measure on the full product.

For the proof use $f_i(X_i,U_i)=\phi_t(x_i-X_i)^{2/3} g_i(U_i)$ with the heat densities of [Gaussian relations §2](gaussian-relations.md), first with continuous $g_i$. Divide by the common strictly positive value for all $g_i=1$. Equality in that case holds at every center and time by §4 there, or by direct Gaussian integration. On the left this gives a ratio of Gaussian averages on the plane, on the right three ratios of Gaussian averages on the individual axes inside the powers. The averaging kernels on the plane have covariance $3tI$ in orthonormal coordinates. As $t\downarrow0$, the numerator and denominator of each ratio approach the corresponding densities almost everywhere, since they are convolutions of integrable densities with Gaussian approximate identities. Equivalently use $L^1$ convergence and a common subsequence. Each null set from a single coordinate pulls back to a null set on the plane. The limiting denominators are positive. Take a countable dense family of compactly supported continuous tests together with constants, to justify a common full-measure set. On that set use uniform approximation for continuous compactly supported tests and bounded approximation in $L^1$ of the sum of the two relevant marginal measures for Borel tests. Finally vary one $g_i=1+t1_A$ with both signs of small $t$ as in [diffuse extremum §1](diffuse-extremum.md) to identify the marginals. If $d=0$ use (1) directly.

For the table application take any joint weak limit of finitely many tight vertex statistics on an attaining sequence. Inequality (1) holds by (3) there and convergence of the entry marginals. In particular the other two Gaussian inputs convey no extra information about any one observation once its own Gaussian input is given. This is a statement about one observation at a time.

## 2. Two obstruction tests

Write $x,y,z$ for the three Gaussian coordinates. Suppose $u,v,w$ are real observations on the respective vertices. No moment assumptions are made.

**Alternating term.** If
$$
                         u+v+w+B(x,y)=0                             \tag{3}
$$
almost surely for a fixed alternating bilinear form, then $B=0$. Indeed under (2) freeze a typical triple of inputs and add $B(x,y)$ to the third observation. The argument of [Gaussian relations §§2–4](gaussian-relations.md) uses only (1) and the zero sum. It gives Gaussian conditional marginals, in particular finite conditional first moments. Those of $u,v,w$ before the shift depend respectively on $x,y,z$ alone. Write them as $f(x),g(y),h(z)$. Taking their sum in the conditional law and exchanging $x,y$ yields
$$
              (f-g)(x)-(f-g)(y)=-2B(x,y)
$$
for Lebesgue almost every pair. Sum cyclically on three independent inputs. The resulting polynomial identity $B(x,y)+B(y,s)+B(s,x)=0$ holds everywhere, hence $B=0$ by setting $s=0$. The argument uses no integration of the conditional means over different triples.

**Nonconstant dilation.** Put $T(x)=\exp(\ell(x))$ for a nonzero real linear functional. If
$$
                           u+T(x)v+T(-z)w=0                          \tag{4}
$$
almost surely, then for three constants $a,b,c$ one has
$$
         u=a-T(x)b,\qquad v=b-T(y)c,\qquad w=c-T(z)a                 \tag{5}
$$
almost surely. Freeze a typical input triple and multiply the observations by the three displayed coefficients. By the same conditional argument they have equal finite conditional variances. Thus
$$
                  V_1(x)=T(x)^2 V_2(y)=T(-z)^2 V_3(z)
$$
almost everywhere, where $V_i$ are the respective one-input conditional variances. The first and last expressions give a constant since $x,z$ range over a full product up to null sets. The middle expression then forces zero since $T$ is nonconstant. All observations are measurable functions $f(x),g(y),h(z)$ of their own inputs. Swapping the first two gives $f(x)+T(x)g(y)=f(y)+T(y)g(x)$. Subtract the equations at two typical $y$ with different $T(y)$ and solve for $g(x)$. This gives $g(x)=b-cT(x)$ a.e. Substitution gives $f(x)=a-bT(x)$ and (4) gives the final formula in (5).

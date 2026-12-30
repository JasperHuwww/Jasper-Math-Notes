# All bounded-degree scalar polynomial offsets over growing fields of fixed odd characteristic

[PROOF mod LIT and the local analytic chain, provisional hand proof.] The spectral verification here is elementary. The passage to four actual marks uses [polynomial Latin tables](polynomial-latin.md) including its inverse-theorem dependencies. The criterion requires no tests on the coefficients in this setting.

## 1. Statement

Let $p$ be any fixed odd prime and $Q=p^h\to\infty$. Let $r\ge1$ be arbitrary, possibly growing with $Q$. Write $V=\mathbb F_Q^r$, $Z=\mathbb F_Q$. For any polynomial $C:V^2\to Z$ of total degree at most a fixed $d$, consider
$$
          (i,u)\star(k,v)=(i-k,u-v-C(i,k)).                         \tag{1}
$$
Let $n=Q^{r+1}$. On this full Latin table every mark of fixed positive density forces $\Omega_{p,d,\delta}(n^3)$ four-sets of actual triples on exactly seven points, with any one prescribed pivot. The constants for finite incidence rules also depend on the fixed type bound. The same assertion holds on the aligned part of partial tables under [polynomial Latin §5](polynomial-latin.md), with the corresponding order, density and diffuseness assumptions. The classification is applied at each pivot separately. Interchanging the axes of the equation takes an invertible linear change of the two vector inputs and signed permutations of the scalar readings, so it leaves the degree bound unchanged.

## 2. A separability identity

This part holds on arbitrary abelian $V,Z$. If for every $q$ the function
$$
              D_q(x,y)=C(y,q-x)-C(x,q-y)
$$
is a sum of a function of $x$ and a function of $y$, then the table is isotopic to an abelian group table. Set $c(x,y)=-C(x,-y)$, invert the input column and subtract the two axis functions and add back the constant so that $c(x,0)=c(0,y)=0$. These changes are relabellings of the scalar inputs, and the extra terms in $D_q$ are separated. The resulting operation is
$$
                (x,u)(y,v)=(x+y,u+v+c(x,y)).
$$
The separated skew difference $c(y,x+t)-c(x,y+t)$ is its value at $(0,y)$ minus its value at $(0,x)$, namely $c(y,t)-c(x,t)$. Taking $t=0$ gives symmetry. The same identity now says
$$
                c(x,t)+c(x+t,y)=c(t,y)+c(x,t+y).
$$
Hence the operation is commutative and associative with identity and inverses. This does not require the extension to split. Abelian counting gives the conclusion at this pivot, by [the four-form removal argument](ramsey/product-steps.md) §2 applied to a positive-density level set of a single type. For the finite rule each monochromatic type quadruple is allowed. The group has odd order, so no nontrivial intercalate occurs.

## 3. A character estimate in small characteristic

Suppose $P(x,y)$ over $\mathbb F_Q$ has total degree at most $d$ and at least one monomial using both vector arguments. We may assume $Q$ is sufficiently large in terms of $p,d$. For all but $O_{p,d}(1)$ scalars $\alpha$, the normalized operator with kernel
$$
                  e_p(\operatorname{Tr}(\alpha P(x,y)))
$$
has norm $o_{p,d}(1)$ as $Q\to\infty$, uniformly in both dimensions and all coefficients. Here $\operatorname{Tr}$ is the absolute field trace. We prove the assertion without a large-characteristic assumption.

Discard terms using just one argument by unitary multiplication. Write the exponent vector of a mixed monomial uniquely as $p^a E$ with some entry of $E$ not divisible by $p$. Set $b=\lfloor\log_p d\rfloor$. By trace invariance, the combined coefficient of the reduced monomial with exponent $E$ is
$$
                  A_E=\sum_{a=0}^b (\alpha c_{p^a E})^{p^{-a}},      \tag{2}
$$
using inverse Frobenius and zero for absent terms. For any one occupied class, $A_E^{p^b}$ is a nonzero polynomial in $\alpha$ of degree at most $p^b$. Except at at most $p^b$ scalars, some reduced mixed monomial thus survives. Denote the reduced polynomial for such a scalar by $P_0$.

For an exponent vector take its weight to be the sum of all base-$p$ digits. Choose a surviving term of maximum total weight $s$ and let $a_1,a_2>0$ be its weights on the two arguments, $a_1+a_2=s$. In an average against arbitrary bounded unaries of $x$ and $y$, take $a_1$ Cauchy–Schwarz differences in $x$ and $a_2$ in $y$. The first of each kind eliminates the factor depending only on the other argument. The $2^s$ power of the absolute average is bounded by the absolute bias of the resulting $s$-fold derivative. Since a power $X^{p^u}$ is additive, a monomial of weight $s$ is a product of $s$ additive factors. Only terms of the selected two weights survive, with their factors assigned bijectively to the increment slots in their respective arguments. The derivative is independent of the base point. The coefficient from each distinct assignment is the original coefficient times a product of digit factorials, nonzero in the field. Thus the derivative before trace is a sum of distinct monomials
$$
                   c\prod_{\nu=1}^s (h_{\nu,i_\nu})^{p^{b_\nu}},
                 \qquad 0\le b_\nu\le b,\quad \min_\nu b_\nu=0.    \tag{3}
$$
Here $h_\nu$ is the vector in the corresponding increment slot, and $i_\nu$ is its coordinate. There is at least one such term. The multiset of coordinate and digit pairs recovers the original reduced monomial since each digit was less than $p$.

Average over the last increment. Fix a coordinate $i_s$ occurring in (3). The coefficient in its trace-linear form, raised to $p^b$, is the polynomial in the preceding increments formed by the terms with this coordinate and with coefficients and individual powers changed to
$$
                  c^{p^{b-b_s}},\qquad p^{b+b_\nu-b_s}
                              \quad(1\le\nu<s).
$$
No two of these monomials coincide. Their remaining coordinate lists and the differences $b_\nu-b_s$ determine the entire exponent list by the minimum-zero condition, including the removed exponent. Thus this polynomial is nonzero and of degree at most $(s-1)p^{2b}$. By the elementary polynomial zero bound its vanishing probability is at most $(s-1)p^{2b}/Q$. Off its zero set the character average over the last input is zero by trace orthogonality. This proves an absolute correlation bound
$$
             \left((s-1)p^{2b}/Q\right)^{1/2^s}
$$
against unaries of modulus at most one. For operator norm $\sigma>0$ the two unit singular vectors have supremum norms at most $1/\sigma$, since the kernel is bounded by one and the norms use uniform probability. Scaling them by $\sigma$ gives correlation $\sigma^3$. This completes the proof of the operator estimate. The exponents in all degree bounds are independent of $r$.

## 4. Applying the dichotomy

Consider the formal polynomial $C(y,q-x)-C(x,q-y)$ in $x,y,q$. If there is no mixed $(x,y)$ monomial we are in §2. Otherwise one mixed coefficient is a nonzero polynomial in $q$ of degree at most $d$. It vanishes on at most fraction $d/Q$ of the $q$ vectors. At every remaining $q$ apply §3. Since the trace characters with the $Q$ scalar coefficients exhaust $\widehat Z$, this proves (3) of [polynomial Latin tables](polynomial-latin.md). Its difference-degree hypothesis holds since a total degree bound implies the same bound on additive difference degree. The scalar exponent is the fixed odd prime $p$. This proves §1, uniformly also when the two branches occur on alternating subsequences. In particular no asymptotic ordering of the coefficients or of the input dimension is required.

## 5. A family outside group isotopes

Take $r=1$ and $C(i,k)=i^2 k$. The normalized loop is
$$
                      (x,u)(y,v)=(x+y,u+v+x^2y).
$$
The second coordinate of the left bracketing minus the right bracketing at base values $x,y,z$ is $2xyz$. It is nonzero at $x=y=z=1$ in every odd characteristic. A loop isotopic to a group is associative: if $\gamma(xy)=\alpha(x)\beta(y)$ in that group, evaluation at the identity gives $\gamma(xy)=\gamma(x)\gamma(1)^{-1}\gamma(y)$. Thus this example cannot be reduced to a group table by permuting the entries on the three axes. The conclusion also holds for tables with an arbitrary bounded-degree pure row, column or label correction, which simply relabels the corresponding scalar coordinates.

Directly in (2) of polynomial Latin tables, the skew polynomial is $q(y^2-x^2)+x^2y-xy^2$. The dependence on $q$ is separable. The product of the normalized kernel with its adjoint has diagonal one in kernel notation and off-diagonal entries of modulus $Q^{-1/2}$ at every nonzero character. Indeed the latter are biases of a quadratic with nonzero leading term, whose squared modulus is $1/Q$ by taking a difference. Thus this example also meets the hypothesis by a direct bound.

## 6. Local checks and scope

[Finite checker](code/check_codex_polynomial_latin.py) passed 20,412 matching equations, 19,602 off-diagonal Gram tests and 12,960 trace reductions over fields of orders 9 and 27. There were 18,088 nonzero associators on the displayed example. Omitting inverse Frobenius failed 6,553 of the trace comparisons. Of 81 normalized cochains on the ternary line, 9 passed the separation and abelian extension tests, including 6 nonsplit examples. The checker also tested 1,680 periods used by the integer grid. These are finite sign, degree and boundary checks only. The estimates uniform in dimension and the earlier analytic transfers are hand arguments.

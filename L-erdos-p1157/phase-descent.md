# Descending a projected phase above the degree

[PROOF mod LIT, provisional hand proof. Independent review requested.] This supplies the ordinary $U^5$ input for the product argument on bounded primary groups at $p>4$. It is a deduction from a bounded-extension inverse theorem and the analytic-rank theorem over fields. No claim about priority, the case of small prime divisors, or a box inverse theorem.

## 1. Statement

Fix $k\ge1$ and $m>1$ all of whose prime divisors exceed $k$. On **all finite abelian groups of exponent dividing $m$**, $|f|\le1$ and $\|f\|_{U^{k+1}}\ge\delta>0$ imply
$$
       |\mathbb E f(x)e(P(x))|\ge c(k,m,\delta)>0                 \tag{1}
$$
for a circle polynomial of difference degree at most $k$ on the group itself. Here $e(t)=\exp(2\pi i t)$. The polynomial is a sum of primary polynomials. Up to constants their values have orders dividing the respective primary exponents.

We use [Candela, González-Sánchez and Szegedy, Theorem 1.12](https://arxiv.org/pdf/2311.13899#page=5). It gives a finite abelian group $E$ of exponent dividing $m^{\gamma(k)}$, a surjection $\pi:E\to X$ onto the input group, and a degree-at-most-$k$ circle polynomial on $E$ whose phase has correlation $\ge\epsilon(k,m,\delta)>0$ with $f\circ\pi$ in absolute value. This follows by the definition of the projected phase and averaging over uniform fibres. We need no rank preservation. We also use [Milićević, Theorem 3](https://arxiv.org/pdf/1902.09830#page=2) that for a multilinear form over $\mathbb F_p$ with a fixed number of inputs and bias bounded below, its partition rank is bounded independently of dimensions.

The descent statement by itself uses only the second input. It applies to any correlation given on an extension with the indicated prime and exponent restrictions.

## 2. A convenient cover

Write the $p$-primary component of $X$ as a sum of cyclic groups of orders $p^{l_i}$ with $1\le l_i\le L$, choosing $p^L$ to kill the $p$-primary component of $E$. Use a free module $Y_p=(\mathbb Z/p^L)^n$ with one coordinate per cyclic summand and lift each of the $n$ generators arbitrarily to the $p$-component of $E$. This defines a homomorphism. Use the product of these maps from $Y=\prod_p Y_p$ to $E$. Its composition with $\pi$ is the usual coordinate reduction $\rho:Y\to X$. A uniform image plus a uniform independent kernel element of $\pi$ is uniform on $E$. Freeze one such kernel element leaving at least the original absolute correlation. We have therefore reduced to a phase on $Y$ paired with $f\circ\rho$. Primary summands not present in $X$ can be omitted from $Y$.

A circle polynomial of degree at most $d\le k$ on $Y$ is, up to a constant, a sum of ordinary polynomial phases $P_p(x_p)/p^L$ where $P_p$ has total degree at most $d$ over $\mathbb Z/p^L$ (with $L$ chosen separately at each prime). Indeed its $d$th difference is symmetric multiadditive, zero on mixed primary tuples, and has values killed by $p^L$ on the $p$-component. Subtract the diagonal of each component times the inverse of $d!$ modulo $p^L$ and descend in degree. The argument also proves the value-order assertion for any resulting polynomial on $X$. In the following, any phase already defined on $X$ can be absorbed into the bounded function there, remembering it for (1).

## 3. A step at degree $d$ and precision $s$

Work at one prime $p$. All other variables can be left in the average, with their phases unchanged. At the current component suppose that the phase has the form
$$
                  P(x)/p^s + Q(x),                                \tag{2}
$$
where $P$ is homogeneous of degree $d\ge1$ over $\mathbb Z/p^s$, $s\le L$, and $Q$ is a circle polynomial on $Y_p$ of degree at most $d-1$, allowed the original precision $L$. Let $\epsilon>0$ be the current lower bound on absolute correlation. First move all monomials of $P$ using only coordinates with $l_i\ge s$ into a phase on $X$. This is legitimate since those coordinates are available modulo $p^s$. Keep the name $P$ for the remaining polynomial. Thus with $U$ the coordinate projection to $l_i\ge s$ and $S=1-U$, we have $P(Ux)=0$.

For $h=p^{s-1}S y$ with $y$ uniform on $Y_p$, translation by $h$ fixes the pulled-back function and all phases absorbed in it. The law of $h$ is Haar on a subgroup. Average the phase (2) along this subgroup before Cauchy–Schwarz. With $\phi=e(P/p^s+Q)$,
$$
            \epsilon^2\le\mathbb E_{h,x}\phi(x+h)\overline{\phi(x)}.
                                                                    \tag{3}
$$
The right hand side is the square of the norm in $L^2$ of the subgroup average. In degree one this forces all coefficients still present to vanish modulo $p$ by orthogonality. For $d\ge2$ apply $|\mathbb E g|\le\|g\|_{U^{d-1}}$ at each $h$, then power means. If $T$ is the $d$th additive derivative of the reduction $\bar P$ over $\mathbb F_p$, this gives
$$
 \begin{split}
 \epsilon^{2^d}
 &\le \mathbb E_h\|\phi(\cdot+h)\bar\phi\|_{U^{d-1}}^{2^{d-1}}\\
 &=\mathbb E_{y,x_2,\ldots,x_d\in\mathbb F_p^n}
                   e_p(T(Sy,x_2,\ldots,x_d)).                       \tag{4}
 \end{split}
$$
Indeed the $d$th derivative of $Q$ vanishes regardless of its precision. The other derivative is multilinear modulo $p^s$, so the single argument $p^{s-1}Sy$ reduces it to a field tensor modulo $p$. The sign convention on the cube does not matter since this bias is real and nonnegative. It is important that $h$ is chosen at the **current precision of the top degree**, not the finest precision still appearing in $Q$.

By the second external input the restricted tensor in (4) has partition rank at most $R=R(p,d,\epsilon)$. Symmetry, telescoping $x$ to $Ux$ in its slots and $P(Ux)=0$ give the polynomial identity over the field
$$
 \bar P(x)=\frac{1}{d!}\sum_{a=1}^d
             T(\underbrace{Ux,\ldots,Ux}_{a-1},Sx,
                           \underbrace{x,\ldots,x}_{d-a}).          \tag{5}
$$
Each summand uses the restricted tensor after a permutation, hence is a sum of at most $R$ products of two homogeneous polynomials of positive degrees strictly below $d$. This is an identity of coefficients by polarization, or by uniqueness of the reduced polynomial as $d<p$. Lift these products coefficientwise to $\mathbb Z/p^s$, keeping them products. Thus for $s>1$
$$
                 P=p P_1+\sum_{a=1}^{r} A_a B_a \pmod {p^s},
                     \qquad r\le dR,                               \tag{6}
$$
with $P_1$ homogeneous of degree $d$ modulo $p^{s-1}$. In degree one the sum is empty. At $s=1$ all coordinates have already been retained.

Expand the bounded function $e_{p^s}(\sum_a u_a v_a)$ on the $2r$ residue inputs in characters. Its total absolute Fourier weight is at most $p^{sr}$ by Parseval. Substitution of $A_a,B_a$ shows that one character term leaves absolute correlation at least $\epsilon p^{-sr}$. This term adds an ordinary phase of degree at most $d-1$ to $Q$, while the degree-$d$ part now has precision $s-1$. There is no assumption that the lifted lower-degree factors themselves descend.

## 4. Termination

At fixed $d$ iterate down to $s=1$, removing the retained monomials at every step. Then extract the homogeneous part of degree $d-1$ from the remaining $Q$ at the original precision $L$, and repeat. There are at most $kL$ steps at this component, with a positive lower bound at each step depending only on the fixed parameters and the previous bound. Perform this successively for all prime components. At each application of (3) the other variables and phases are invariant under the particular translations used, so no independence assumption on the original $f$ is required. Multiplying back the absorbed phases proves (1).

For the present application set $k=4$ and $m=p^l$ at any fixed $p\ge5$ and fixed $l$. Neither the bound nor the proof gives a constant uniform in $l$. When $p\le k$, the diagonal recovery in (5) may fail.

## 5. Arithmetic checks

The [checker](code/check_codex_phase_descent.py) ran 864 exact derivative comparisons for (4) including the degree-one case, 864 diagonal identities and 648 precision reductions, allowing heterogeneous cyclic lengths at primes 5, 7 and 11. Using the finest ambient precision on the first derivative instead of the current one missed 713 nonzero values. No rank theorem or uniform inverse estimate is certified by these tests.

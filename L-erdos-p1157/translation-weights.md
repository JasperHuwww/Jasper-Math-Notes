# Polynomial offsets of nonzero scaling weight

[PROOF, provisional] This extends [twisted translations](twisted-translations.md) in a different direction. In particular it treats every fixed polynomial degree below the first positive mixed monomial of weight zero. It uses the same fixed-exponent geometric input and the same uniform Lang–Weil input on one further family of curves.

## 1. Statement

Keep $F,q,p,P,Q,c,\sigma$ from that note. Take the lift
$$
          ((x,u),(y,v))\longmapsto(\sigma,v-u-b(x,y))
                                                                    \tag{1}
$$
where $u,v$ range over a finite $\mathbb F_p$-vector space $A$. In coordinates the components of $b$ are traces to $\mathbb F_p$ of polynomials over $F$ of bounded total degree $d$. This includes vector-valued polynomial offsets over $F$ itself by taking a dual basis. There is no bound on $\dim_{\mathbb F_p} A$.

Give the monomial $x^a y^b$ the signed integer weight
$$
                    l=(Q-1)a-(P-1)b .
$$
If no mixed monomial ($a,b>0$) of weight zero occurs, every fixed-density marked subset has $\Omega_{P,Q,d,\kappa}(n^3)$ ordered boxes on exactly seven vertices with $n=(q-1)|A|$ and density threshold $\kappa$. In particular this covers all offsets of total degree
$$
       d<\frac{P+Q-2}{\gcd(P-1,Q-1)} .
$$
Pure row and column terms and constants can be removed by translations of the internal input coordinates. We omit them henceforth. We give an explicit test for the stronger (H) statement, allowing also extra weight-zero terms in that test.

## 2. A homogeneous descent lemma

Over the algebraic closure, consider a polynomial $C(x,y)$ with only mixed monomials, homogeneous of one weight $l\ne0$. Let
$$
                   \Psi_C=\sum_e\epsilon_e C(x_{i(e)},y_{j(e)})
$$
on either of the ten-cycles with alternating signs, as in twisted translations. Suppose it takes the same value at all geometric lifts over a generic word, including deck translates. Then either $C=0$ or
$$
                     C=\lambda\sigma^E,\qquad
                   E=l/(Q-P)\text{ a positive integer}.            \tag{2}
$$
The converse is immediate.

First average over the deck action of order $D=Q/P-1$. The row and column vertices in the original one-cycle source are algebraically independent. Each mixed monomial at each edge is distinct as a monomial on this source, since its two endpoints occur with positive exponents. Thus invariance implies $D\mid a-b$ for every term. For our use of the lemma we take $P\mid l$, which gives $P\mid a-b$ too. In general replace $C$ by $C^P$ first. Since $P,D$ are coprime, $Q-P\mid a-b$. Each term can now be written up to a nonzero constant as
$$
        z^E w^u,\quad z=xy,\quad w=c x^{P-1}y^{Q-1},
        \quad u=(b-a)/(Q-P),\quad E=l/(Q-P).
$$
Allow Laurent powers. Thus $C=z^E g(w)$ with $E\ne0$ and $g$ a Laurent polynomial. Its alternating sum belongs to the projective function field of [single fold §1](single-fold.md), generically separable over the word field. Therefore the assumed equality on all generic lifts implies descent to the word field.

Differentiate as in [twisted translations §2](twisted-translations.md) along the critical kernel. This gives on every critical component
$$
          \sum_e\epsilon_e R(x_{i(e)},y_{j(e)})=0,\qquad
          R=z^E w\{E g(w)+(1-w)g'(w)\}.                            \tag{3}
$$
Despite the Laurent notation $R$ is a polynomial with only mixed monomials. Each input term contributes a linear combination of itself and itself times $w$. Crucially, one need not assume independence of the characters of the edge terms.

Indeed (3) holds on the entire affine locus
$$
                \sum_{i\bmod 5}
          (x_i^{P-1}-x_{i+1}^{P-1})\,y_i^{Q-1}=0 .                  \tag{4}
$$
The critical locus on the torus away from zero letters is the restriction of (4), and the passage to the projective coordinates is finite on the torus. No component of (4) is lost on deleting coordinates zero or $w_e=1$. No coordinate divides the polynomial. A factor from $w_e-1$ would involve only two variables, but a disjoint edge has a mixed monomial in its endpoints with constant nonzero coefficient when the equation is viewed over those two deleted variables. Thus no such factor divides it. The same argument applies after reversing orientations.

Take $x_0=x$, $x_2=x'$, $y_0=y$, $y_1=y'$ and all other coordinates zero. Equation (4) holds if $w(x,y)=w(x',y')$. Equation (3) then gives $R(x,y)=R(x',y')$. Scaling $x$ by $\lambda^{Q-1}$ and $y$ by $\lambda^{1-P}$ preserves $w$ but multiplies $R$ by $\lambda^l$. Since the algebraic closure is infinite and $l\ne0$, $R=0$.

Hence the derivative of $g(w)/(1-w)^E$ vanishes and $C=\sigma^E h(w)^p$ with $h$ rational. If $p\mid E$, $C$ has a $p$th root in the rational function field in $z,w$. This root is again a Laurent polynomial in $z,w$ and a mixed polynomial in $x,y$ by unique factorization, or by reading off the exponents. Its alternating sum is still constant on all lifts by injectivity of Frobenius. Repeat with $E/p$ until the exponent is prime to $p$, reapplying (3) on the projective model. Then the coefficient of $d\sigma_e$ in the descended differential is
$$
           \epsilon_e E \sigma_e^{E-1} h(w_e)^p.
$$
The independence of $w_e,w'_e$ on an unrelated generic pair proved in twisted translations §2 forces $h$ constant. Negative $E$ is impossible for a nonzero polynomial since $\sigma$ has zeros on the torus. Undoing $p$th roots gives (2). If an initial raising to the power $P$ was necessary, a nonzero $C^P=\lambda\sigma^b$ forces $P\mid b$ by the order at $x=0$, since $\sigma$ has order one there. This also yields (2) for the original polynomial.

## 3. Combining powers of Frobenius before testing a mode

Let $\xi$ be a linear functional on $A$ over $\mathbb F_p$. Combine the coordinate polynomials with its coefficients into $C_\xi$, and split by the weights of the monomials. For each nonzero signed integer $a$ prime to $p$ group the weights $a p^j$. Choose a common $J$ at least $i$ and at least every such $j$ in the finite allowed list for degree $d$, independently of $\xi$. Put
$$
             C_{\xi,a}=\sum_j (C_{\xi,\ {\rm weight}\ a p^j})^{p^{J-j}} .
                                                                    \tag{5}
$$
This operation is linear over $\mathbb F_p$ and does not change the trace of the sum on $F$-points. The new polynomials have bounded degree depending only on the fixed data and weight $a p^J$.

Call a mode invisible to scaling if all its nonzero-weight polynomials in (5) are zero or of form (2). Such modes are a linear subspace $N$ of the dual. If $N=0$, even allowing terms of weight zero, (1) has the gap in [twisted translations (2)](twisted-translations.md) with upper bound $O_{P,Q,d}(q^{-1/20})$. To see this take a nonzero surviving Fourier sector on four tracks. For some track and some $a$, (5) is not of the descended form. Its signed four-track sum $\Phi_a$ is nonzero on the top component. Otherwise, keeping the other tracks fixed and using a spare projective sheet as in twisted translations §3, all lifts on this one track have the same generic value. Here one may vary the deck translate as well. This contradicts §2. Thus $\Phi_a=0$ at only $O_{P,Q,d}(q^9)$ return tuples.

At each remaining return tuple, scale all vertices simultaneously as in twisted translations §4. The trace phase becomes the trace of a Laurent polynomial in $\lambda^{p^J}$ with exponents the signed $a$ and coefficients $\Phi_a$, plus a constant. Frobenius permutes $F^\times$. At least one nonzero power has nonzero coefficient, and each nonzero exponent is prime to $p$. The normalized additive character sum is $O_{P,Q,d}(q^{-1/2})$. For completeness, let $f$ be this Laurent polynomial. For each trace value $b\in\mathbb F_p$ take $b_0\in F$ with that trace. The curve
$$
                     v^p-v=f(t)-b_0,\qquad t\ne0,
$$
is geometrically irreducible. A pole at zero or infinity has order prime to $p$, excluding a rational solution even over the algebraic closure of the constant field. The splitting group acts by translations in $\mathbb F_p$, hence is transitive. The curve on the torus of $t$ is finite étale over it and has bounded degree after clearing denominators. The uniform Lang–Weil bound used in [fixed exponents §2](fixed-exponents.md) gives $q+O_{P,Q,d}(\sqrt q)$ points. Each trace occurrence has $p$ lifts, by the image of $v^p-v$ over $F$. This proves the character estimate. The constant term, even if it depends on the return tuple, does not affect the absolute bound. The trace and counting arguments of twisted translations §§4–5 now apply.

## 4. The remaining coordinates

In the absence of mixed weight-zero terms, every $\xi\in N$ gives an offset depending only on $\sigma$, exactly at the level of trace values by (5). Choose a basis of $N$, complete it to a dual basis, and use these coordinates on both inputs and the output. Translate the output in the $N$ coordinates as a function of $\sigma$. This splits off an ordinary additive direct factor. Apply §3 to the complement and [extension counting §6](extension-counting.md) to the direct product. Projection to the twisted base gives the exact seven-vertex qualification.

The argument also works with a bounded dimension of $N$ even if mixed weight-zero terms occur, by selecting one common triple of internal input and output values on those bounded coordinates that retains a positive fraction of the marks. More precisely, projecting those marks to the complementary table is injective on the selected row and column values, and all its boxes lift because the omitted output values are fixed as well. The same reasoning applies when the subspace of $N$ giving functions only of $\sigma$ has bounded codimension inside $N$, after first splitting off that subspace as a direct factor.

For unbounded exceptional dimension the unresolved weight-zero monomials have the form
$$
         \left(x^{(P-1)/g} y^{(Q-1)/g}\right)^j,
           \qquad g=\gcd(P-1,Q-1),\quad j>0.
$$
Their values are invariant under the scaling in §2. This only explains the limitation of the scaling estimate. It is not a counterexample to the counting statement.

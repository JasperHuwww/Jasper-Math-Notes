# Preserving small signed cube averages at primitive squares

[PROOF mod the earlier sampling lemmas, provisional hand proof.] The lists below may be prescribed at *squares*, not just at cells. This is used to transfer a product of the two crossed residuals in [high commutator rank](high-commutator.md). The powered norm is nonnegative, but its integrand need not be. Applying the old nonnegative-count estimate to that integrand would be invalid.

## 1. Statement

Use the formal integer chart of [ring product §§3–4](horizontal-product-rings.md) at any fixed odd modulus $m$. Use a fixed-width initial box of growing dimension. Require polynomial invariance only for lists of primary **cubic or lower** readings at active cells. Readings are ordinary coordinate polynomials modulo $p^l$ at $p^l\Vert m$, including restrictions that are well-defined through a free presentation. This includes the records for degree-three circle polynomials of [cubic descent §1](cubic-descent.md). In addition to the earlier cell mean protections and vanishing nonnegative counts, allow at each primitive square a bounded list of functions $|g|\le1$ on the whole current central group $W$ with $\|g\|_{U^3(W)}=o(1)$ uniformly on these squares.

In each restriction one can require that $\|g|_{W'}\|_{U^3(W')}=o(1)$ also on **every** new primitive square, using the corresponding old function on its actual image. This applies jointly over all primary components. Shifts in the argument by elements of $W'$ do not affect this assertion.

## 2. A feature of the generator law

At one prime $p^l\Vert m$ write the current central group as $W=W_p\times W_*$ and $R=\mathbb Z/p^l$. Apply [quartic sampling §§3–6](quartic-sampling.md) with the modifications of [ring sampling §3](ring-sampling.md). The same proof works here at $p=3$ for the ordinary cubic readings. Indeed these pull back to ordinary coordinate polynomials on free modules, the equations (3) of quartic sampling have degree at most two in the generators after the prescribed difference and degree at most six in the copying matrix. The digit support bound of ring sampling §2 applies at three by the same binomial proof. The strong regularity used on the sampling error in quartic sampling §2 needs only $U^3$ inversion. This is valid at three since two is a unit. The coarse tests are quadratics, including when the original readings are cubic. These observations cover all the prime restrictions in that proof. A mixed observable is integrated on $W_*$ as in [CRT §3](horizontal-product-crt.md).

For fixed desired dimension, width and tolerance, write $K\le W_p$ for the prescribed correction subgroup. The resulting space is
$$
          (K+\operatorname{span}_R(y_1,\ldots,y_s))\times W_* .
$$
Here $s$ is the generator count chosen in quartic sampling §3, and we may choose it larger than any prescribed fixed number before the later parameters. **Before** discarding generators failing the mean and small-count tests, the density of $y$ on $Y=W_p^s$ is a bounded function of boundedly many degree-at-most-two readings, independently of the old dimension. To verify this claim use the final sampling law in quartic sampling §§5–6, including (8) there. Write $T$ for its auxiliary sample map and $A$ for the fixed set of coefficient vectors there. For $t$ uniform on $\mathcal S$ choose $a$ uniformly on $A\cap D_t$ and put $y=t+Ta$. The density is
$$
        \frac{1}{\Pr(\mathcal S)}
         \sum_{a\in A}
          \frac{1_{\mathcal S}(y-Ta)1_{D_{y-Ta}}(a)}
               {|A\cap D_{y-Ta}|},                                 \tag{1}
$$
where terms off $\mathcal S$ are zero. The denominator on $\mathcal S$ is bounded below by the earlier root lemma. All its entries can be listed by testing each possible coefficient vector. Membership in $D_t$ uses the prescribed differences of the original **cubics**. Membership in $\mathcal S$ uses these same differences, coarse quadratic tests and the added polar conditions. Thus (1) is a bounded function of a finite list of quadratics, with bounds depending only on the chosen parameters. By finite Fourier expansion it has an expression in quadratic phases of bounded total absolute weight $C$. The value of $C$ may be enormous and depends on $s$.

## 3. Testing a signed cube

Fix one required $g$. Take four independent uniform coefficient vectors in $R^s$, four independent uniform translations in $K$ and four independent uniform $W_*$ inputs. The products of the coefficients with the generator list plus these translations and inputs give the base and three increments in the new group. Conditional on $y$ this samples exactly the eighth power of the restricted $U^3$ norm.

The probability the four vectors are dependent modulo $p$ is bounded by $\sum_{i=0}^3p^{i-s}$. On this part use the original probability law and the bound one. In particular this cost has **no factor $C$**. On the other part fix the four vectors, extend them to an invertible matrix over $R$ by a unit minor, and fix the four translations. Change coordinates on $Y$ by that matrix. For the unweighted uniform law the first four new inputs with translations and the independent $W_*$ inputs give four independent uniform elements $x,h_1,h_2,h_3$ of $W$. Freeze the remaining coordinates of $Y$. The density (1) is a sum of phases of degree at most two in these four inputs with the same bound on absolute weight, since all coordinate changes are affine. This includes the case of nonfree $W_p$.

Against any one such phase the average of
$$
       \prod_{\omega\in\{0,1\}^3}
             \mathcal C^{|\omega|}g(x+\omega\cdot h)
$$
is at most $\|g\|_{U^3(W)}$ in absolute value, with $\mathcal C$ complex conjugation. Distinguish the zero vertex. For each $i=1,2,3$ change $x$ by a fresh increment and $h_i$ by its negative. Every other vertex is fixed in at least one of the three directions. Cauchy–Schwarz differences drop its factors and remove the phase, leaving precisely the ordinary cube bound. We have proved
$$
 \mathbb E_y\|g|_{W'}\|_{U^3(W')}^8
           \ \le\ \sum_{i=0}^3 p^{i-s}+C\|g\|_{U^3(W)}.             \tag{2}
$$
The second term tends to zero at fixed parameters. For fixed output dimension the number of new primitive squares and tests is bounded in advance. Choose $s$ so that the first term suffices for Markov and a union bound, also meeting the old requirements on $s$. After all parameters are fixed the second term is small enough. Intersect with the positive-probability successes of the original sampler, using the slack in quartic sampling §6. Let dimension grow and tolerance decrease sufficiently slowly. Repeating for the finitely many primes and a bounded number of passes proves §1.

## 4. A single square of structured hits

We record precisely the compactness consequence needed below. On active projected cells of positive fraction take indicators $H$ using bounded colours on each of the three ordinary axes and bounded primary **cubic** lists, of central means at least $d>0$. Suppose there are fixed lists of nonnegative true square counts and of additional central functions at each projected square. Assume their averaged counts and averaged $U^3$ eighth powers respectively tend to zero in the full projected law. Then there is a restriction as above and a square of projected positions with all four positions active, conditional probability at least $\beta(m,d)>0$ of all four $H$ events on its new central law, true counts $o(1)$ and the additional restricted norms $o(1)$. Any fixed lists of cell means, including powers of plus and minus norms, can be protected through the procedure.

Indeed first sample the projected integer box as in [integer charts §3](ramsey/integer-charts.md), requiring the maximum of the additional eighth powers on primitive squares to be small by nonnegativity and the finite union bound at each fixed dimension. In [horizontal product §3](horizontal-product.md) take the two-vertex one-edge graph, with $r_1=0,r_2=1$ over the relevant ring and both bivectors zero. Use §§1–3 above for each restriction. Its original unary comparisons use **four** differences, repeating one of the three unit directions of [horizontal squares §4](horizontal-squares.md). Ordinary $U^4$ inversion and phase recording are as in [cubic descent](cubic-descent.md). In the common-atom smoothing and in the private energy increment each detecting phase is recorded by the indicated bounded list of polynomial values, so the invariance requirements above suffice. There is no pair of different extra directions to compare in this graph lemma. All direction multipliers on distinguished unaries are units at three, and the CRT interpolation for partner freezing is unchanged. The ideal lower bound is independent of test complexity and active fraction, as it uses abelian counting on the full common accepted set. Some primitive projected pattern attains at least half the final graph average, since the nonprimitive fraction tends to zero. This proves the assertion. For this single edge all four positions and the two matched labels are actual.

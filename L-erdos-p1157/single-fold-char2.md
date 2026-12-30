# One projective double point in characteristic two

[PROOF, local draft, unrefereed] This is a separate argument for the ten-cycle. Use the notation of [single-fold.md](single-fold.md) with $p=2$, $4\le P<Q$, $m=5$. The claim of §1 there still holds with a unique point of geometric fibre length two. The ramification is **not** a tame fold. In fact there is an inseparable residual extension. The assumption $P\ge4$ costs nothing for a Latin table of this form in characteristic two, as $P=2$ would give $P-1=1$ and no admissible coefficient.

## 1. Critical geometry

The coordinates, the full rank of the map to $w$, the critical equation and the irreducibility argument for $V$ are valid without changes. Now the critical equation is $\sum w_e=0$. On $V$ put
$$
E=e_2(w_+)+e_2(w_-),\quad F_3=\sum_e w_e^3,\quad f=F_3/E .
$$
Here $e_2$ is the elementary symmetric function. Both $E$ and $F_3$ are generically nonzero. The two monic quintics with roots $w_\pm$ may have arbitrary coefficients subject to equal first and last elementary symmetric functions and nonzero constant terms. Newton's identity gives $F_3=e_1 E+e_3(w_+)+e_3(w_-)$. Common scaling of the entries scales $f$ by the same factor. In particular $f$ is nonconstant.

Moreover $f$ is transcendental over the field of any two specified entries. If it were algebraic, parity-preserving permutations would make it algebraic over another disjoint pair of the same type. The four entries are independent by the parametrization of $V$ (up to four from each list may be freely prescribed). If $f$ is transcendental over $k$ but algebraic over both pairs, their combined transcendence degree is at most $1+1+1=3$, a contradiction.

Work generically on any critical component, so $w$ is generic on $V$. Since $d\sigma$ has corank one, the fixed-word fibre has embedding dimension one at this point. It has length exactly two. To see this let a nonzero kernel tangent lift to order two and use $T(t)=T(1+t)$ as parameter. Constancy of $\sigma$ modulo $t^3$ forces $z_e(t)=z_e(1+w_e t)$ modulo $t^3$, as $\psi_e$ is a $P$-th power. The equal-product equation at order two then forces $E=0$, a contradiction. A complete local algebra of embedding dimension one over the geometric residue field is a quotient of the single-variable power series ring, so this test proves the length assertion. In particular the map is quasi-finite at the general critical point and the critical image is a divisor $B$.

## 2. The conormal of the reduced image

The critical locus is generically smooth, and the kernel tangent now belongs to its tangent space. The image of the restricted differential has dimension eight. Its annihilator is spanned by $(1/z_e)$ and $(w_e/z_e)$. Indeed $d\sigma_e/z_e=dz_e/z_e+w_e\,dT/T$, and the two linear forms vanish by the product constraint, the critical equation and its differential, using $\sum w_e^2=0$.

Take a formal arc on this smooth critical locus with kernel tangent, parametrized by $T(t)=T(1+t)$, and write
$$
z_e(t)=z_e(1+w_e t+h_e t^2)+O(t^3).
$$
Such an arc exists by smoothness and $dT\ne0$ on the kernel. The product constraint gives $\sum h_e=E$. Expanding $w_e(t)=w_e(1+t)/(1+w_e t+h_e t^2)$ modulo $t^3$ and summing gives $\sum w_e h_e=F_3$. The image arc has zero first derivative and second coefficient $(z_e h_e)$, so that coefficient belongs to the tangent hyperplane at the smooth generic image point (expand a reduced local equation). The reduced image conormal and logarithmic conormal are therefore respectively
$$
[(f+w_e)/z_e]_e,\qquad [l_e]_e=[(1+w_e)(f+w_e)]_e .
$$
All entries are generically nonzero. The first is not constant since $z_e/z_{e'}$ for consecutive edges is algebraic over their two $w$ entries whereas $f$ is transcendental over them. The second varies under common rescaling of $w$: the ratio of two $f+w_e$ factors stays fixed, the ratio of the two $1+w_e$ factors does not. Thus $B$ is neither a linear hyperplane nor a translated subtorus divisor. Section 3 of [single-fold.md](single-fold.md) applies verbatim to both orientations. Both maps are finite near the generic point of $B$.

## 3. Comparing two preimages without assuming separability

Suppose two critical geometric points, possibly of opposite orientations, lie over the generic point of $B$. Write primed letters for the second point's **parameters**, keeping the same word $\sigma$. They are generic on critical components. Let $K$ be the compositum of their two residue fields over $k(B)$ inside an algebraic closure. Each residue extension has inseparable degree at most two: the base change of the residue field itself to the geometric generic point is a quotient of the finite fibre algebra there, and its length at that point is the inseparable degree. The length bound was proved in §1. Thus over a finite separable extension of $k(B)$ at most two successive square-root adjunctions suffice for $K$ (take the compositum of the separable parts first).

In $\Omega^1_{K/k}$ the $d\log\sigma_e$ consequently span a space of dimension at least seven. They start with rank nine over the function field of the reduced divisor over the perfect ground field. A separable extension preserves the rank, and adjoining a square root of $a$ introduces at most the single relation $da=0$ on old differentials, by the presentation $Z^2-a=0$.

The two logarithmic conormals agree projectively, say $l'_e=b\,l_e$ for all edges. In $K$ compute
$$
dw_e=w_e(1+w_e)(d\log T+d\log\sigma_e),\qquad
d\log l_e=r_e(d\log T+d\log\sigma_e)+df/(f+w_e),
\quad r_e=\frac{(1+f)w_e}{f+w_e}.
$$
Hence every $(r_e+r'_e)d\log\sigma_e$ belongs to the span of the five forms $d\log b,d\log T,d\log T',df,df'$. Deleting one nonzero scalar multiple of a generator reduces the rank by at most one. Since the original rank is at least seven there are **at least two** edges with $r_e=r'_e$. Their $r$ values are distinct since the $w$ values are distinct and the fractional-linear transformation is invertible.

We have
$$
w_e=\frac{f r_e}{1+f+r_e},\qquad
l_e=\frac{f(1+f)^2(1+r_e)}{(1+f+r_e)^2}.
$$
Comparing the ratio of the two matched $l$ values and using injectivity of squaring gives $f=f'$ by cross multiplication. Thus $b=1$. At every edge $w'_e=w_e$ or $w'_e=w_e+1+f$.

Let $J$ be the flipped set. It is not the whole cycle by the matched edges. The parity product identity for $w'$ now gives a rational identity in the **unprimed** generic $w$ alone, with this fixed $J$. Substitute $a w$ with an indeterminate $a$, which replaces $f$ by $a f$. The flipped factors become $1+a(w_e+f)$ and unflipped factors become $a w_e$. At $a=0$ equality of orders requires the same number of unflipped factors on the two sides. Equality of leading coefficients requires equal products of those unflipped factors. If $J$ were nonempty there would be between one and four unflipped factors on each side, contradicting their independence on $V$. Hence $J$ is empty.

It follows that $z'=z$ since the letters are fixed. In the same orientation this determines $T$ and the point. In opposite orientations consecutive $z$ ratios would have the same $(P-1)$-st and $(Q-1)$-st powers, impossible for a generic adjacent ratio. This proves uniqueness and separation.

## 4. Inertia with inseparable residue

Localize at the generic point of $B$ and strictly henselize the target DVR. The finite source is flat there (torsion-free over a DVR) and stays normal under this ind-étale base change. To see the local assertion, before base change its local rings over the divisor are DVRs by smoothness, and a pointed étale neighbourhood preserves the uniformizer and regularity. Their local filtered limit is again a DVR. See also [Stacks, extensions of DVRs](https://stacks.math.columbia.edu/tag/0EXQ).

The finite algebra over the henselian ring is a product of local factors. The residue field of the base is separably closed, so extending it further to the algebraic closure does not split a point. Ranks of the factors are the lengths in the geometric special fibre. Thus all factors have rank one except one local normal factor of rank two in R. Its fraction field is a **field**, separable of degree two over the strictly henselian fraction field by generic separability. Its nontrivial automorphism exchanges exactly two geometric generic sheets. The cyclic lift is finite étale and splits over each local factor, whose residue field is still separably closed. This gives the same matched swap as in odd characteristic and trivial action on the opposite orientation. No tame local normal form or separability of the critical component over its image was used.

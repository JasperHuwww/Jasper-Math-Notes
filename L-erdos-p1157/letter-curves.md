# Separating opposite chains over a curve of letter pairs

[PROOF, local draft, unrefereed] 2026-12-29. This extends the ten-letter argument of [fixed exponents](fixed-exponents.md). In [algebraic lifts](algebraic-lifts.md) it allows independent output relabellings on different blocks. All function fields in this note have algebraically closed constant field $k$ of characteristic $p>0$.

## 1. Statement

On a ten-cycle with alternating edge signs $\epsilon_e$ use the R word
$$
 \sigma_e=x_i y_j-c x_i^P y_j^Q=z_e(1-w_e),\qquad
 w_e=c x_i^{P-1}y_j^{Q-1},\qquad e=ij .
$$
Here $P<Q$ are powers of $p$, $P\ge3$, $c\ne0$. Use also the C word $\sigma'_e$ with parameters $P'<Q'$, $P'\ge3$, $c'\ne0$ of the same kind. Its small exponent is at the original $y$ vertices. Write $z',w'$ for its own parameters, with independent vertex variables. A projective sheet identifies the cyclic deck translates of a lifted sheet as in [single fold §1](single-fold.md).

For each edge take an irreducible curve with two nonconstant generically separable functions $\sigma_e,\sigma'_e$. Work over the product of the ten curves. We may restrict each curve to a smooth open on which both functions are étale and nonzero. The functions can differ from edge to edge.

**Theorem.** Each generic R branch divisor from the local double point argument, pulled back to this product, is disjoint at its generic points from the C boundary and C branch loci. At each such point there is exactly the original matched transposition of two R projective blocks and no C action from inertia. The reverse statement holds as well. Joint geometric monodromy is transitive on the product of the two unrelated ordered lifted-pair sets.

This is a statement on every component of the pulled-back divisor. The conclusion about pairs needs an additional base-change argument in §6.

## 2. Independence at the critical point

Use [single fold §§1–3](single-fold.md) and [the characteristic-two calculation §§1–2](single-fold-char2.md). At an R critical point the equation is $\sum \epsilon_e w_e=0$. Each critical component is generic in any nine of the ten **vertex variables**. Indeed the finite power map to $x_i^{P-1},y_j^{Q-1}$ takes each component onto a dense subset of the bilinear hypersurface on the torus. The coefficient matrix of the latter is a cyclic difference of rank four. The form is irreducible by bidegree and rank. Any one coordinate can be solved for over the others with generically nonzero coefficient and numerator. Removing the zero letters preserves genericity. The original vertex model suffices for assertions of algebraic independence, including in characteristic two.

In particular each letter is nonconstant, and every proper subset of the ten letters is independent at the generic branch image. For the latter use the nonzero entries of the reduced conormal recalled below. A smooth projection omitting any one coordinate has full rank there. Thus the restrictions to the curve opens keep every generic point under consideration. Pulling back at these points adds only separable algebraic elements. The primed word also has transcendence degree nine, since both projections are generically finite coordinatewise.

Write $\ell$ for the logarithmic conormal to the reduced R branch image. We have
$$
 \ell_e=\epsilon_e(1-w_e)\quad(p\ne2),\qquad
 \ell_e=(1+w_e)(f+w_e)\quad(p=2).
 \tag{1}
$$
In characteristic two $f=(\sum w_e^3)/(e_2(w_+)+e_2(w_-))$ is transcendental over any two $w$ entries. It remains so over the field of the three vertex variables on two consecutive edges. Indeed adjoining the common vertex to the two $w$ entries determines those three variables algebraically, and the common vertex is transcendental even over all ten $w$ entries. The latter follows from the one-dimensional scaling preserving the $w$'s, or by recovering all vertices algebraically after adjoining one to the eight-dimensional $w$ field.

Put
$$
 t_e=\frac{d\log\sigma'_e}{d\log\sigma_e}\ne0
$$
on the individual curve. A pulled-back logarithmic conormal from the primed side has entries $t_e\ell'_e$ in the unprimed coordinate basis. The ratio of any two adjacent entries of (1) is **not** algebraic over the two corresponding letters. In odd characteristic the two $w$'s and the first $z$ are independent, with $z_2/z_1$ algebraic over the $w$'s. More explicitly, on adjacent edges with common $x$, put $a=y_2/y_1$. Then
$$
 \frac{\sigma_2}{\sigma_1}=a\frac{1-a^{Q-1}w_1}{1-w_1},\qquad
 \frac{\ell_2}{\ell_1}=-\frac{\sigma_2}{a\sigma_1}.
$$
Given $a,\sigma_1,\sigma_2$ one recovers $w_1,z_1$ rationally, so the three given quantities are independent. At a common $y$ use $P$ instead. For characteristic two use the transcendence of $f$ just proved and $w_1\ne w_2$.

By [single fold §3](single-fold.md) all possible boundary images on the primed side are contained in finitely many hyperplanes or binomial divisors. Their reduced logarithmic conormals, pulled back, either have a zero entry or have each adjacent ratio algebraic over the two letters. They cannot coincide with the divisor under consideration. Thus C is finite there. If there is a critical C point, it is generic on a critical component, and for some scalar $b\ne0$ we have
$$
 \ell_e=b\,t_e\ell'_e\qquad\text{for all ten edges}.
 \tag{2}
$$
The arguments below exclude (2).

## 3. A one-edge fact

For independent $x,y$ put $z=xy$, $\sigma=z-c x^P y^Q$. If a nonzero element $h$ algebraic over $k(\sigma)$ factors as $A(x)B(y)$ with factors algebraic over the indicated one-variable fields, then $h$ is constant.

At every place of the function field of $(\sigma,h)$ above a finite value of $\sigma$, extend the valuation by taking $z$ a free residue indeterminate and
$$
 x^{Q-P}=c z^Q/(z-\sigma),\qquad y=z/x .
 \tag{3}
$$
The binomial is irreducible even over $\overline{k(\sigma)}(z)$ by the simple pole at $z=\sigma$. Hence this construction applies in the given compositum. The residues of $x,y$ are nonzero and transcendental, including when $\bar\sigma=0$, since $Q>P>1$. Both factors are units. Thus $h$ has neither zeros nor poles above finite values.

Conversely, at any fixed $x=x_0\in k^\times$ and any place of $A$ above it, adjoin a free $y$ with transcendental residue. The residue of $\sigma$ is transcendental, so $h$ and $B$ are units and $A$ is a unit. The same holds for $B$ over $k^\times$. At a place above $x=0$ take $y$ free again, so $\sigma$ has residue zero. By the preceding paragraph $h$ is a unit, whence $A$ is a unit. Similarly $B$ is a unit over zero.

Finally at any place of $A$ over $x=\infty$ adjoin $\sigma$ with transcendental residue. In the extension to the given field $y$ necessarily has positive valuation. Otherwise the term $c x^P y^Q$ would have strictly smaller valuation than both $xy$ and $\sigma$. Thus $h,B$ are units and so is $A$. Exchanging the variables gives the same conclusion for $B$. Each of $A,B$ is a unit everywhere on its complete curve, so both are constant. All free-residue extensions here use algebraic independence followed by extension of the valuation to a finite algebraic extension. The elementary irreducibility observation in (3) is optional.

## 4. Odd characteristic

Equation (2) in ordinary conormals gives
$$
 z'_e=\lambda a_e z_e,\qquad
 a_e=d\sigma'_e/d\sigma_e\ne0
$$
with common $\lambda$. At two edges sharing $x$, the ratio $(z'_e-\sigma'_e)/(z'_e)^{P'}$ is the same. Therefore with $Z_e=a_e z_e$,
$$
 \lambda(Z_1^{1-P'}-Z_2^{1-P'})
   =\sigma'_1 Z_1^{-P'}-\sigma'_2 Z_2^{-P'} .
$$
The coefficient on the left cannot vanish since $w'_1\ne w'_2$ and $w'_1/w'_2=(Z_1/Z_2)^{P'-1}$. Hence $\lambda$ is algebraic over the three corresponding vertex variables. Using a vertex-disjoint such pair and §2 shows $\lambda\in k$. Here and below we use the elementary field intersection fact that the relative algebraic closures of $K(u)$ and $K(v)$ for independent tuples $u,v$ over $K$ intersect in elements algebraic over $K$. This follows by adding transcendence degrees over any putative common transcendental element.

Now the common ratio $(z'_e-\sigma'_e)/(z'_e)^{P'}$ is algebraic over $k(x)$ by the same intersection argument at the two edges. It is $c'$ times the $(Q'-P')$-th power of the primed variable at that vertex. Likewise the primed variable at $y$ is algebraic over $k(y)$ using the ratio with denominator exponent $Q'$. Thus $a_e$ factors as in §3 and is constant. These constants may depend on $e$.

At one edge the two primed vertex variables are consequently constant multiples of $x,y$ respectively, by independence and the equation for $z'_e$. Hence $\sigma'$ has the form $a xy-b_0 x^{Q'}y^{P'}$ with nonzero constants. This cannot be algebraic over $k(\sigma)$. Take $x$ at a pole with $\sigma$ a residue indeterminate. Then
$$
 0<v(y)\le -v(x)
$$
by the original equation. The valuation of $x^{Q'}y^{P'}$ is strictly less than that of $xy$ and strictly negative. This contradicts the unit property of $\sigma'$.

## 5. Characteristic two

Use the separable models of [single fold](single-fold.md), retaining the inseparable **residue** extensions of [the characteristic-two note §3](single-fold-char2.md). In the compositum of the two critical residue fields and the fields of the curve coordinates, before adjoining original vertex roots, the span of $d\log\sigma_e$ has dimension at least seven. Indeed the common pulled-back divisor maps generically étale to each reduced branch image. Its differentials start with rank nine and each critical residue extension has inseparable degree at most two. We can adjoin the separable parts first, then at most two square roots. The latter each cost at most one rank. All assertions involving the original vertex variables in §2 and below are field identities or independence statements, so can be checked in a larger algebraic closure.

Write
$$
 r_e=(1+f)w_e/(f+w_e),\qquad
 d\log\ell_e=r_e(d\log T+d\log\sigma_e)+df/(f+w_e),
$$
and similarly on C. The ordinary derivative $d\sigma'_e/d\sigma_e$ is a square on its curve. Indeed $1,\sigma_e$ form a basis over squares by separability. Consequently $d\log t_e=(1+t_e)d\log\sigma_e$. Differentiating (2) shows
$$
 \big(1+r_e+t_e(1+r'_e)\big)d\log\sigma_e
  \in \operatorname{span}(d\log b,d\log T,d\log T',df,df').
$$
There are at least two matches $1+r_e=t_e(1+r'_e)$. On any match, divide (2) by this equality to obtain
$$
 (f+w_e)^2/f=b(f'+w'_e)^2/f'.
$$
In particular $d\log b$ is already in the span of $df,df'$, so there are at least **three** matches. On them $f'+w'_e=h(f+w_e)$ with the same nonzero $h$. Using $1+r_e=f(1+w_e)/(f+w_e)$ gives
$$
 \frac1{t_e}=A+\frac{B}{1+w_e},\qquad
 A=f'/f,\qquad B=\frac{f'}{fh}\big(1+f'+h(1+f)\big).
 \tag{4}
$$
Two matched edges determine $A,B$ from their own vertices and curve data. Of three matched edges pick a leaf edge of the forest, leaving the other two to determine $A,B$. Let $x_0$ be the vertex of the leaf edge we hold fixed, $y_0$ the free leaf vertex. Work over the algebraic closure of the field generated by $x_0$ and all vertices of the determining pair. This constant extension contains $A,B$, while $y_0$ is transcendental over it by §2. On this edge drop subscripts and write
$$
 \sigma=z+C z^q,\qquad C=c x_0^{q'-q},
$$
where $(q,q')$ is either $(Q,P)$ or $(P,Q)$. In particular $C$ is transcendental over $k$.

Differentiate (4) on this one-variable field, using $\sigma$ as separating variable. Only the leaf, its letter and its individual separable curve data are needed, since $A,B$ are now constants. We have $dz=d\sigma$ and $1/(1+w)=z/\sigma$. Thus
$$
 1+1/t=B(1+z/\sigma),\qquad A+B=1 .
$$
If $B\ne0$ put $Z=\sigma(1+1/t)=B(z+\sigma)$. This nonzero element is algebraic over $k(\sigma)$, and
$$
 \sigma^q=Z/(B C)+Z^q/B^q .
$$
The element $Z$ is nonconstant over the enlarged constants. The coefficients in this last relation must belong to $k$. Indeed the curve function field over $k$ remains integral over any constant extension, and the two functions $Z,Z^q$ are linearly independent. This would give $B,C\in k$, impossible. Thus $B=0$ and $A=1$.

It follows that $f'=f$, $h=1$ since $1+f\ne0$, and $b=1$. On every match $t_e=1$ and $w'_e=w_e$. We do not need the ten curves to be the same.

At one match the differentiated identity now gives $d\log T=d\log T'$ because $r_e=r'_e\ne0$. At each unmatched position $d\log\sigma_e$ consequently belongs to the span of $d\log T,df$. There are at most three such positions. In fact on the first critical residue field any four letter differentials are independent. The annihilator of the rank-eight restricted differential in ordinary coordinates is spanned by $(1/z_e)$ and $(w_e/z_e)$ by [the characteristic-two note §2](single-fold-char2.md). No nonzero combination vanishes at two distinct positions. The separable curve pullbacks preserve this independence, and the second critical residue field costs at most one more rank. Four unmatched letters would still give at least three independent forms in a span of dimension at most two.

Among at least seven matches there are two incident to a common $x$. On them $z'_e=\alpha_e z_e$ with $\alpha_e=\sigma'_e/\sigma_e$. Comparing adjacent ratios of $w$ and $w'$ gives
$$
 \alpha_1^{P'-1} y_1^{P'-Q}
 =\alpha_2^{P'-1} y_2^{P'-Q}.
$$
The common value is algebraic over $k(x)$ by independence of the three vertex variables. Apply §3 to $\alpha_1^{P'-1}$ to see it is constant. This is impossible by independence unless $P'=Q$. Likewise a matched pair incident to a common $y$ forces $Q'=P$. These equalities are incompatible with $P<Q$ and $P'<Q'$. This finishes the separation, including when one of the exponent equalities holds individually.

## 6. Inertia and base change

For one side, let $K$ be the rational word field, $E/K$ the splitting field of its lifted model, and $F/K$ the field of the product of the curves using that side's coordinates. The normal closure $\widehat F/K$ is unramified at the chosen branch divisor. Indeed it is contained in the compositum of the ten coordinate normal closures. Their branch values may be removed from the individual lines since every coordinate is nonconstant at the generic point of the divisor. Equivalently one works over a product of opens supporting all these finite étale covers.

It follows that the normal subgroup $\operatorname{Gal}(E/(E\cap\widehat F))$ contains the inertia swap and all its conjugates by $\operatorname{Gal}(E/K)$. By [twisted pairs §§3–4](twisted-pairs.md), before base change the group acts transitively on ordered pairs of lifts in different projective blocks. Thus the conjugates include every matched swap with every possible shift. These already act transitively on such pairs by the spare-block argument there. In particular the individual action over $F$ is still transitive on unrelated pairs. This argument applies separately to the two orientations.

At a chosen pullback of the R divisor, unramified base change preserves the local swap, and C is finite étale there by §§2–5. The local arguments [in odd characteristic](single-fold.md) and [in characteristic two](single-fold-char2.md) therefore give an element of the joint group acting only on R by one matched swap. Conjugate it using the just-proved individual pair transitivity over $F$. This yields a subgroup transitive on unrelated R pairs fixing all C sheets. The individual action on C pairs now gives the asserted joint transitivity. No independence of the two full splitting fields is required.

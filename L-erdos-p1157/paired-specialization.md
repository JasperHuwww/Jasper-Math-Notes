# All bounded-degree polynomial translations on a twisted base

[PROOF, provisional, independent audit needed] This includes the weight-zero case left by [translation weights](translation-weights.md). The argument for nonzero weights can also be replaced by the one here. The separate [twisted translations](twisted-translations.md) estimate still has the advantage of allowing degrees up to $o(q)$ in that family. The hypotheses on the twisted base and the local geometric inputs remain in force.

## 1. Statement

Let $q=p^k\to\infty$ at fixed $p$, $P=p^i<Q=p^j$, $1\le i<j$, and $c$ admissible as in [fixed exponents](fixed-exponents.md). Put $F=\mathbb F_q$, $\sigma=xy-cx^P y^Q$. On $F^\times\times A$ with $A$ any finite $\mathbb F_p$-vector space, use
$$
          ((x,u),(y,v))\mapsto (\sigma,v-u-b(x,y)).                \tag{1}
$$
In a basis of $A$ each component of $b$ is the trace to $\mathbb F_p$ of a polynomial over $F$ of total degree at most $d$, fixed independently of $q$. There is **no** restriction on the weights of its monomials or on the number of coordinates. This includes arbitrary polynomial maps to $F^h$ of bounded degree per coordinate, by taking a dual basis. Then every subset of density at least $\kappa>0$ has
$$
                 \Omega_{P,Q,d,\kappa}(n^3)
$$
ordered boxes on exactly seven vertices, $n=(q-1)|A|$. The bounds are uniform over admissible $c$.

More precisely, after translations of internal rows, columns and letters depending only on the corresponding base vertex, and one common linear coordinate change on $A$, this is a direct product of an additive table and a lift having (H) with rectangle norm $O_{P,Q,d}(q^{-1/20})$ off constants on the preimage of the base good set. A positive-dimensional additive factor is allowed to be absent.

We give the descent step in detail. It is important to use both orientations of the isolated transposition of the ten-letter proof, even when working with just one pair of tracks. The specialization itself uses **zero** letters on a smooth enlargement of the pair locus. It does not specialize rational identities on an arbitrary singular closure.

## 2. Passing from a four-track Artin–Schreier equation to one pair

In §§2–5 let $k$ denote an algebraic closure of $F$, and $\wp(h)=h^p-h$. The generic word field is $K=k(\sigma_0,\ldots,\sigma_9)$. Use the separable lifted tracks of [single fold §1](single-fold.md), with $D=Q/P-1$ deck translates for each projective sheet. Let $L$ be their joint splitting field over $K$ for R and C. Original vertex coordinates lie in its purely inseparable closure and their $P$th powers belong to $L$. For a polynomial $C(x,y)$ write
$$
                \Psi_C(U)=\sum_{e=0}^9(-1)^e C(x_e,y_e)
$$
on the edges of a track $U$, using the actual base row and column at each step. Fix a signed sum $\Phi$ of four such expressions, with separate polynomials, as in the trace calculation of twisted translations §5. Suppose that on the geometric top component of the original four-track variety
$$
                           \Phi=\wp(h).                            \tag{2}
$$
The following implication is needed for **each** polynomial $C$ in that sum. For two unrelated generic lifts $U,U'$ in its orientation,
$$
            \Psi_C(U)-\Psi_C(U')\ \in\ \wp(k(\text{original pair})).
                                                                    \tag{3}
$$

To see this, take $P$th powers in (2). The right-hand equation for $\Phi^P$ has a root in $L$, since a separable equation cannot acquire a first root in a purely inseparable extension. The same holds for every ordered quadruple of unrelated pairs by [twisted pairs §4](twisted-pairs.md). Hold the other three tracks fixed and compare two choices $U,U'$ in the chosen slot. The same-orientation partner can be taken from a third projective sheet since the projective degree is at least $Q$. Subtraction gives a root $h_0\in L$ of
$$
                  \wp(h_0)=(\Psi_C(U)-\Psi_C(U'))^P .
$$

Let $H$ be the subgroup of $\operatorname{Gal}(L/K)$ fixing the two indicated **lifts**. Then $\gamma\mapsto\gamma h_0-h_0$ is a homomorphism on $H$ with values in $\mathbb F_p$. It vanishes on the kernel of the action on all projective sheets, since this kernel embeds into a product of cyclic deck groups of order prime to $p$. Indeed the deck translations are defined over the constant field and commute with Galois.

On the projective sheets the image of $H$ is contained in the product of the symmetric group on unused sheets of this orientation and the full symmetric group in the other orientation. Each separate transposition in that product has a representative in $H$ which is a conjugate of one of the two isolated inertia elements. This follows from [twisted pairs §§3–4](twisted-pairs.md) and the isolated double points in [odd characteristic](single-fold.md) and [characteristic two](single-fold-char2.md). Such a representative fixes all lifts in the two chosen blocks. At the corresponding place above the generic branch image **all** the original vertex coordinates are integral in the purely inseparable extension. This uses the boundary exclusion in the double-point argument for both orientations. Hence the right side of the equation for $h_0$ is integral there. So is $h_0$, by monicity or by valuation. An inertia element acts trivially on residues, and a nonzero constant in $\mathbb F_p$ cannot have zero residue. Therefore this representative has zero image under the homomorphism, also when $p=2$. This uses inertia, not just membership in the decomposition group.

These representatives generate modulo the projective kernel. Thus $h_0$ is fixed by $H$ and lies in the field of the chosen pair of separable lifts. Passing to the original pair and using $a^P-a=\wp(a+a^p+\cdots+a^{p^{i-1}})$ proves (3). The field of that pair is the one generic unrelated-pair field by twisted pairs §3.

## 3. A specialization with one free letter

We remove pure row terms, pure column terms and constants from $C$. They do not affect (3), by alternating cancellation. In particular $C(x,0)=C(0,y)=0$.

Use the five ordered row pairs $(x_i,x'_i)$ and the five column pairs $(y_i,y'_i)$, with the $i$th column incident to rows $i,i+1$ cyclically. The equations use the same letter in the two walks at every incidence. An overall sign or change of numbering accommodates either orientation. On the open row base where every adjacent pair of row vectors is linearly independent the equations in each column are
$$
 A_i V_i=c A_i^{(P)} V_i^{(Q)},\qquad
 A_i=\begin{pmatrix}x_i&-x'_i\\x_{i+1}&-x'_{i+1}\end{pmatrix},
 \qquad V_i=(y_i,y'_i)^t.
$$
Keep $V_i\ne(0,0)$, allowing **individual zero coordinates** and zero letters. This variety is smooth and integral by finite étaleness and the separate $\mathrm{SL}_2(Q)$ actions in [twisted pairs §§1–3](twisted-pairs.md). Removing the zero section in each finite étale factor preserves finite étaleness since that section is open and closed. The generic pair of (3) is dense in this model. Thus a root in (3) is regular on the whole model, by normality and the monic equation with polynomial right side. This justifies evaluating that root at the following points over extension fields.

Take a generic single edge on each sheet with $\sigma(x,y)=\sigma(x',y')\ne0$. Let $b,b'$ be nonzero solutions of
$$
                    \sigma(b,y)=\sigma(b',y')=0 .
$$
Choose extra independent nonzero parameters $u,v$. For $a=b,u,x$ let $t_a$ solve $\sigma(a,t_a)=0$ with $t_a\ne0$. In order take the following five rows and five columns,
$$
\begin{array}{c|c|c}
 i & (x_i,x'_i)&(y_i,y'_i)\\ \hline
 0 &(x,x')&(y,y')\\
 1 &(b,b')&(t_b,0)\\
 2 &(b,u)&(0,t_u)\\
 3 &(x,u)&(t_x,0)\\
 4 &(x,v)&(t_x,0).
\end{array}                                                       \tag{4}
$$
Only the first edge at row zero has a nonzero letter. We require $b\ne x$ and $xb'-x'b\ne0$. The first holds by the word choice, and the second holds whenever $w=c x^{P-1}y^{Q-1}$ differs from $w'=c(x')^{P-1}(y')^{Q-1}$, since $(b/x)^{P-1}=1/w$. The four remaining determinants are nonzero up to sign by $b(u-b')$, $u(b-x)$, $x(v-u)$ and $x(x'-v)$. All columns are nonzero vectors. For columns 1 through 4 the alternating differences vanish in each coordinate, since the incident rows agree on the active coordinate and $C$ vanishes on the axes. Thus
$$
                 C(x,y)-C(b,y)-C(x',y')+C(b',y')
                         \ \in\ \wp(\text{field of (4)}).          \tag{5}
$$
Here and below the field in (5) means a specified field containing the displayed coordinates, not its algebraic closure. The root is obtained by evaluation of a regular function defined over $k$.

## 4. A single-edge parameter and the zero-weight terms

Let $g=\gcd(P-1,Q-1)$, $a_0=(P-1)/g$, $b_0=(Q-1)/g$. Split $C$ into weights $l=(Q-1)a-(P-1)b$ for the monomials $x^a y^b$. The zero-weight part is a polynomial $G(t)$ for $t=x^{a_0}y^{b_0}$. Its constant term may be omitted. For the other weights perform (5) of [translation weights](translation-weights.md), replacing $C$ modulo $\wp$ by
$$
                       G(t)+\sum_{\alpha} C_\alpha(x,y),
$$
where the signed integers $\alpha\ne0$ are distinct and prime to $p$, and $C_\alpha$ has weight $\alpha p^J$ for a common fixed $J\ge i$. Powers of Frobenius change neither (5) nor the finite-field traces.

In (4) first take the common nonzero letter equal to one. Let $t,t'$ be independent transcendental variables over $k$ and put
$$
       z=(1-ct^g)^{-1},\qquad x^{b_0-a_0}=z^{b_0}/t,\qquad
       y=z/x .
$$
Do the same for $t'$. These choices give precisely the required parameters and letter, with $w\ne w'$. Adjoin the nonzero roots in (4). The resulting field $K_0$ is obtained from $k(t,t',u,v)$ by a tower of radical extensions of degrees prime to $p$ and purely inseparable extensions. Indeed take out the $p$-parts of the exponents and use that the constant field contains the roots of unity. The map on classes modulo $\wp$ is injective through each adjunction. A nontrivial Artin–Schreier class would generate a separable extension of degree $p$, impossible in a prime-to-$p$ extension or a purely inseparable one.

Evaluate (5) on the same board with all row entries multiplied by $\lambda^{Q-1}$ and all column entries by $\lambda^{1-P}$ for a new indeterminate $\lambda$. The equations still hold, and we work in $K_0(\lambda)$. We may take the perfection of $K_0$ as coefficient field for now. The zero terms at $(b,y),(b',y')$ have arguments with $g$th power $1/c$ and hence contribute constants in $k$. The other terms give a Laurent polynomial
$$
    G(t)-G(t')+\text{constant}
      +\sum_\alpha \lambda^{\alpha p^J}
        [C_\alpha(x,y)-C_\alpha(b,y)-C_\alpha(x',y')+C_\alpha(b',y')].
                                                                    \tag{6}
$$
Reduce the powers of $\lambda$ by $p^J$ modulo $\wp$, taking coefficient roots. Any surviving nonconstant term would give a pole at zero or infinity of order prime to $p$, impossible for a $\wp$-image. Therefore all brackets vanish. The constant term must itself be a $\wp$-image over the perfected coefficient field, since adjoining an indeterminate introduces no algebraic elements. Injectivity back to $k(t,t',u,v)$ now gives $G(t)-G(t')\in\wp(k(t,t',u,v))$. Removing multiples of $p$ from the positive exponents of $G$ by taking coefficient roots gives the zero polynomial. Otherwise the surviving highest power in $t$ gives the same pole contradiction. When the original coefficients lie in $F$, the reductions use roots in $F$ itself. Thus the original zero-weight part contributes zero trace on $F$-points, up to a possible constant.

## 5. The other weights from the same specialization

For each $\alpha$ the bracket in (6) vanishes for **every** choice of the roots over the independent parameters. Thus $C_\alpha(x,y)-C_\alpha(b,y)$ is a constant $\delta_\alpha\in k$ at a generic point of $\sigma=1$, for every permitted root choice. Indeed one side is algebraic over $k(t)$ and the other over $k(t')$, whose relative algebraic closures in a common overfield intersect in $k$ by algebraic independence. Fixing the primed choices also gives the same constant for all unprimed choices. These choices cover the generic points of all components with $\sigma=1$ since $t$ determines $z$ and leaves finitely many choices of $x$. No claim on isomorphism of the two lift fields is used.

Scaling within $\sigma=1$ by $\lambda^{Q-P}=1$ shows $\delta_\alpha=0$ unless $D\mid\alpha p^J$, with $D=(Q-P)/P$. Since $J\ge i$, for a nonzero constant this makes $E=\alpha p^J/(Q-P)$ an integer. Scaling to arbitrary nonzero letters over $k$ then gives
$$
         C_\alpha(x,y)-C_\alpha(b,y)
                   = \delta_\alpha\,\sigma(x,y)^E                 \tag{7}
$$
for generic $x,y$ and any $b$ as in (4), with right side interpreted as zero if $\delta_\alpha=0$. Indeed the multiplication on the word is by $\lambda^{Q-P}$, surjective on the algebraic closure. For fixed generic $y$ and $b$ the left side is a polynomial in $x$. This rules out a nonzero constant with negative $E$. Substitution $x=0$ now gives $C_\alpha(b,y)=0$ since $C_\alpha$ is mixed. Thus $C_\alpha$ is zero or a scalar multiple of a positive power of $\sigma$. Its scalar lies in $F$ when its coefficients do, by comparing a nonzero coefficient. This proves both polynomial tests using only the pair specialization.

## 6. The operator and the count

Remove pure terms of all coordinate polynomials by translations of the internal row and column coordinates. For a functional $\xi\in A^*$ let $C$ be the corresponding $\mathbb F_p$-linear combination of the remaining polynomials. Let $N$ be the subspace for which the reduced zero-weight part in §4 is zero and each combined nonzero-weight part in §5 is zero or of form (7) with no subtracted term. These are linear tests over $\mathbb F_p$ with the weight list and $J$ fixed in advance. The trace value of every such combination is a function only of $\sigma$. As in [translation weights §4](translation-weights.md) split off the corresponding additive direct factor. It suffices to prove the gap on the remaining lift.

In a nonzero Fourier sector surviving the internal-letter average, at least one of the four functionals is outside $N$. The signed four-track phase $\Phi$ for this sector cannot satisfy (2), by §§2–5. On the geometrically irreducible ten-dimensional top component, the equation
$$
                   h^p-h=\Phi-b_0
$$
is irreducible over the function field after extending the **constants** to their algebraic closure. Indeed a root would differ by a constant from a root for $\Phi$, and the splitting group of the polynomial acts by translations in $\mathbb F_p$. The total cover is geometrically irreducible over $F$ on the affine open in use, by finite étaleness and the generic field calculation. Here $b_0\in F$ is any fixed representative of a prescribed trace value. This does not claim that a finite étale fibre over an algebraically closed point is irreducible.

The defining degrees are bounded in terms of $P,Q,d$, since the phase is just a sum of four scalar walk functions and the field trace is implemented by this one equation, independent of $\dim A$. Uniform Lang–Weil as in [fixed exponents §2](fixed-exponents.md) gives $q^{10}+O_{P,Q,d}(q^{19/2})$ rational points on the cover for each of the $p$ trace values. Each occurrence of the specified trace has $p$ preimages. The lower-dimensional and exceptional contributions in the original return count are $O_{P,Q}(q^9)$. Thus each nonzero surviving Fourier sector has normalized tenth trace $O_{P,Q,d}(q^{-1/2})$. Use positivity and orthogonality exactly as in [twisted translations §§5–6](twisted-translations.md) to prove §1.

All descent and specialization assertions above are local hand proofs. The classifications concern bounded-degree translations over these particular twisted bases. The argument does not force any such representation or a dense overlap with one in a general partial Latin table.

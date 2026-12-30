# A two-update criterion for the unrestricted middle-slot inverse

[PROOF modulo LIT, provisional, priority independent audit] This continues [zeroed middles](zeroed-middles.md). The implication from a correlation to the tests below uses the three-direction inverse theorem through [common bilinear](common-bilinear.md) and [common unaries](common-unaries.md). The reverse implication uses the explicit identity and an elementary sampling argument alone.

## 1. Statement

Use either the actual binary projective law with growing minimum order and $\sum 1/b_i\le C$, or the actual one-diagonal finite test with $L,a\to\infty$ and $L/a\to0$. Write $A=(x,y),D=(u,v),B'=(u,y),C'=(x,v)$ and let $f$ be a complex field bounded by one on the middle slot $B'$. Tests in all suprema are complex and bounded by one in absolute value. Real cancellation is equivalent for real fields by expansion.

Choose a full bilinear form $M$, put $Q(z)=M(z,z)$, and choose common unary functions $a,b,c$ on the actual words. For the own mask $J$ and defect word $j$ supported there define
$$
 b_f(J,j)=\mathbb E\left[
         f(u,y)a(u)b(y)c(s)(-1)^{M(u+j,y+j)}
                               \mid J,j\right],                  \tag{1}
$$
where $s=B(u,y)$ is the actual symbol. Given the data in (1), the off-mask pairs are independent uniform distinct nonzero pairs. No free scalar is included in (1).

Run the following experiment, on nonzero spaces except for the indicated zero padding.

1. Draw $I,J,K$ as the three masks conditional on no common site, in order $A,B',C'$. Thus $I$ also belongs to $D$. They are disjoint. In the first regime this conditioning costs $o(1)$ by $\sum 1/b_i^2=o(1)$.
2. Draw $j,k$ independently uniform nonzero on $J,K$ respectively and zero elsewhere.
3. Draw $p=0$ on $I$, independently uniform nonzero elsewhere, excluding $j_i$ on $J$ and $k_i$ on $K$. Write $p'=p+j+k$.

Choose arbitrary unary functions $G_I,H_I$ on the punctured product off $I$ and $d(K,k)$ on the singleton data. Let
$$
\begin{split}
 \mathcal T(f)=\sup\big|\mathbb E\ & b_f(J,j)d(K,k)G_I(p)H_I(p')\\
                    &\cdot (-1)^{Q(j)+M(j,p)+M(p,k)+M(j,k)}\big| . \tag{2}
\end{split}
$$
The supremum includes $M,a,b,c$. For the other middle slot interchange the roles by swapping both rows and columns. Then
$$
     \boxed{\quad\sup_{g,h,w}|\mathbb E f(B')g(A)h(D)w(C')|\to0
                       \quad\Longleftrightarrow\quad
                                  \mathcal T(f)\to0 .\quad}        \tag{3}
$$
The quantity in (2) retains two possibly nontrivial translation operators. It is not a supremum over unrestricted private scalars on the first middle.

## 2. Interpreting the two updates

For fixed $I$ and eligible $J$, define on the product off $I$
$$
 (L_J h)(p)=\mathbb E_{j\mid p} b_f(J,j)(-1)^{Q(j)+M(j,p)}h(p+j),
$$
where each $j_i$ on $J$ is uniform nonzero except $p_i$. Similarly set
$$
 (R_K h)(p)=\mathbb E_{k\mid p} d(K,k)(-1)^{M(p,k)}h(p+k).
$$
They are contractions for both sup and probability $L^2$ norms, by the doubly stochastic unequal-letter updates. For disjoint sets the operators commute, since the two orders give the same additional $M(j,k)$. Under (2) the equivalent sampling is uniform $p$ off $I$ followed by the two updates. Thus (2) uses the pairing of $G_I$ with $L_J R_K H_I$, without conjugation. Conditional on $I$, the mask coupling in [outer squares §4](outer-squares.md) permits replacing the mean composition in the pairing by the composition of the two means at cost $o(1)$. Indeed pair the adjoint first image of $\overline{G_I}$ with the second image of $H_I$ and use the Hilbert-valued comparison. This last reformulation is optional.

## 3. Direct realization

For any choices in (2), put full signs $(-1)^{M(x,y)},(-1)^{M(u,v)}$ on the outers and $(-1)^{M(x+k,v+k)}$ on $C'$. In addition assign the following factors.
$$
\begin{array}{c|l}
 A & b(y) G_I(p)(-1)^{Q(x)+Q(y)+Q(p)}\\
 D & a(u) H_I(p')(-1)^{Q(u)+Q(v)}\\
 C'& c(s)d(K,k)(-1)^{Q(s)+Q(k)}
\end{array}
$$
Each uses only that actual cell. In particular $p=x+y$ is a binary sum zero on $I$, and $p'=u+v$ has the same convention. Keep $f$ unchanged. By [zeroed middles (2)](zeroed-middles.md), the product is the integrand in (2) with the conditional average (1) replaced by its actual integrand. This equality is pointwise away from common sites.

Here is the sampling justification to pass to (1). We give a slightly stronger version allowing $G_I,H_I$ to depend also on their own outer letters $t,t'$ on $I$. Fix the masks in the actual experiment without common sites. At ordinary positions the pair $u,y$ is uniform distinct nonzero, and given this pair $p$ is uniform nonzero excluding $u,y$. This follows by writing $x=p+y,v=p+u$ and imposing the four off-diagonal conditions. Replace $p$ there by an independent uniform nonzero word at a cost at most $\sqrt{2/(b_*-2)}$ in the pairing. Indeed the local centered norm is at most the square root of the squared-density deviation $2/(b_i-2)$, and tensorization applies to the two bounded functions after all special sites are fixed. Here $b_*=a$ in the one-diagonal case.

The remaining sites are sampled by the table in outer squares §2. On $J$ the input to $f$ is the known diagonal letter $j$ and $p_J$ has exactly the law in (2). On $I$ the ordered pair $u,y$ is $(t',t)$ uniform distinct nonzero. On $K$ we have $p_K=u_K$ and $k=u_K+y_K$, also giving precisely the correct off-diagonal marginal of $u,y$ there. Thus conditional on $J,j$, the integrand of (1) is tested only through a projection of its remaining inputs onto $I\cup K$. Those input pairs have their ordinary product marginal for every choice of $I,K$. The maximum conditional inclusion probability of an extra site is at most $2/b_*$ in the first regime and $2/(L-1)$ in the second. The centered projection has mean absolute size $o(1)$ by the tensor support bound, even against all the other bounded factors, as in outer squares §3. Hence we may replace by (1). With letter-dependent outer weights, average over the two distinct words on $I$. Their product can be replaced by the product of the two separate means at cost at most $1/(b_*-1)$ by tensorization. The letters have no remaining occurrence elsewhere.

This proves that the original supremum is at least $\mathcal T(f)-o(1)$. The direct comparison and realization work also for $L,a\to\infty$ with no condition on $L/a$ in the one-diagonal test. No inverse theorem is needed for this direction.


## 4. Actual generators when proving the converse

Suppose the left supremum in (3) does not vanish. Work at a nonzero limiting integral as in common unaries §3. We explain why the projections from those notes may be used on **actual slot domains**.

In the full-section model the allowed domain of a slot is precisely that the row, column and own-mask symbol words have no zero entry. Its indicator belongs to the middle algebra $\mathcal D$ of zeroed middles and to the outer algebra $\mathcal C$ of common unaries. For the latter, on the outer mask the symbol test is redundant given the row, and off it use the mask-dependent function of the sum. Orthogonal projection to either algebra commutes with multiplication by this indicator since multiplication by it and by its adjoint preserve the subspace. Thus projections of zero extensions stay supported on the allowed domain. In approximating them one may multiply every term by the indicator without increasing the error. The marginal comparison of common unaries §2 then gives the same $L^2$ approximation on the actual law up to bounded factors. Restricting a generator to the actual law does not change its formula. This addresses in particular the possible nonvanishing proportion lost by a zero extension at bounded total cost.

Keep $f$ fixed and project the other three fields as there. By approximation one slot at a time there are actual generators giving nonzero limiting integral. The other middle uses (1) of zeroed middles. The two outer generators have full bilinear signs, common unary factors on each row and column, one function of the zero-padded sum depending on $I$, two private characters and a private scalar. We will also use the following uniform approximation observation. Against **any** three unit-bounded partner fields the actual $f$ may be replaced to arbitrary fixed accuracy in the limiting integral by a finite linear combination of middle generators. Indeed the projection residual pairs to zero against all choices, and finite approximation to the projection costs at most its marginal $L^2$ error. This also applies when the partners are subsequently changed, provided their bounds are controlled.

The three partner forms must have pairwise bounded alternating rank distances. If not, replace $f$ as just described and use the surviving minor and common bilinear (6) on every term. The restrictions to the allowed domain are unary factors in the model. Standardize the three forms to a single $M$, keeping full outer signs and the zeroed middle sign. The bounded expansions are exactly as in zeroed middles §4. Retain one nonzero term. In further approximations of $f$ each of its fixed generator terms at unbounded alternating distance contributes zero. The remaining terms may be written with this same $M$ and no new private linear character on that middle, by the symmetric correction in zeroed middles §4.

## 5. Removing the outer characters in the row direction

For $A$, combine its two private characters by $y=x+p$ into
$$
          \chi_{\alpha(I,t)}(x)\chi_{\beta(I,t)}(p).
$$
Allow the second factor and other private scalars to be incorporated in $G_{I,t}(p)$. Similarly obtain $\chi_{\alpha'(I,t')}(u)H_{I,t'}(p')$ on $D$.

Only the part of $\alpha$ agreeing off $I$ with a fixed global character is needed, and likewise for $\alpha'$. To see this, split the first private frequency on its own labels by successively taking a most frequent restriction of a global frequency, as in zeroed middles §5. On the diffuse remainder the limit vanishes. Indeed approximate $f$ by its middle generators as in §4 and standardize the forms. Apply (2) of zeroed middles and replace the common factors on $x,y,u,v,s$ by finite character sums as in §4 there. This is a calculation on the free additive space after zero extension, where each extra domain restriction is an individual unary factor. Given $p$ on the free sites, $x=p+y$ and $v=p+u$. The coefficient of $y$ involves $\alpha(I,t)$ and fixed frequencies only, while $\alpha'(I,t')$ contributes to $u$ only. The extra masks $J,K$ erase at most a diffuse independent set in the test under the independent model law. By zeroed middles (4), now with one frequency, agreement off the three masks has vanishing probability. Letting all approximation errors go to zero proves the claim. The proof for the other outer frequency uses the coefficient of $u$.

For clarity, greedy removal here does not require the enlarged class with $G_{I,t}$ to be a projection space. One can retain a single positive-contribution piece since the diffuse remainder is negligible and the successive pieces converge in marginal $L^2$ by disjointness. Each piece still restricts the original generator by a scalar on its own data. A character agreeing off $I$ is absorbed into a common row function up to a private scalar. The result is a nonzero integral with just the indicated $G_{I,t},H_{I,t'}$ and common unary factors, besides the three signs and a scalar on $K,k$.

## 6. Removing the opposite row and column functions

In the product combine all functions on $x$ into one, and similarly on $v$, including the two quadratic corrections $(-1)^{Q(x)},(-1)^{Q(v)}$ from (2) of zeroed middles. We show that both resulting common functions can be taken to be single characters without losing nonvanishing. The point here is that $f$ remains the **original** field.

For the first function on the punctured word space take conditional expectation onto character bits so the residual has correlation at most $\theta$ with every character under the uniform punctured law. At most $\lceil\theta^{-2}\rceil$ bits suffice by squared-norm increment. The approximant is bounded by one and is a finite sum of full characters on that domain. Do the same for the second function. The replacements cost arbitrarily little in the limiting integral for sufficiently small fixed $\theta$.

Indeed approximate $f$ first for the error estimate as in §4, with fixed small error. This is legitimate uniformly since the replaced unary functions are bounded by one and their residuals by two. They can be allocated to the corresponding outer row or column, removing the other copies. For each of the finitely many remaining generator terms standardize as in §4. The residual, **extended by zero** to the full binary word, has Fourier maximum at most $\theta$. In the full model the nonzero restrictions on that word are already included in this zero extension. There are no additional restrictions coupling it to another edge. Any extra fixed common function from the change of form of the $f$ term is on $u,y,s$, not $x,v$. By zeroed middles §3 the mean Fourier maximum after the special freezes is at most $\sqrt{2\theta}+o(1)$ since the residual has sup bound two. Fix the two other potentials as in zeroed middles §4. This controls the error term, independently of the already replaced function on the other edge. Choose $\theta$ after the finite approximation to $f$, and then expand the two bounded approximants in the **actual** integral with $f$ unchanged. One term has nonzero limiting integral.

Finally the two fixed characters on $x,v$ can be absorbed using $x=p+y$, $v=p'+u$ everywhere. Applying (2) of zeroed middles leaves precisely the form in §3 before the conditional averaging, with some unary functions on $u,y,s$, some $G_{I,t}(p),H_{I,t'}(p')$ and a scalar on $K,k$. The $Q(p)$ sign goes in $G$ and $Q(k)$ in the scalar. Section 3 now yields a nonzero value in (2), a contradiction if $\mathcal T(f)\to0$. This proves (3).

## 7. Scope

This replaces the arbitrary partner fields by two explicit weighted updates of the outer binary sum. The two independent mean operators in §2 still have to act on a common space. We have no deduction from a positive value of the simpler private-scalar test alone. In particular these results do not give unrestricted supersaturation at every density, nor a characterization at unbounded total reciprocal cost for a general product.


## 8. Bounded alternating rank on the active sites

There is a useful extra restriction on the witnesses for nonvanishing. For each fixed $J$ off $I$ put $r_J=\operatorname{rank}\operatorname{alt}(M|_{V_J\times V_J})$. Then
$$
     \|L_J\|_{2\to2}\le
            \prod_{i\in J}\frac{b_i+1}{b_i-1}\ 2^{-r_J/4}.       \tag{4}
$$
Indeed, condition on $p$ outside $J$. In the local kernel use the new word $z=p_J+j_J$ as the second variable. The weight depends on $p_J+z$ and the fixed exterior. The phase $M(j,p+j)$ equals $M(p_J,z)$ up to a function of $z$ and a function of the sum, using zero padding in the first term. Extend by zero to the full binary space on $J$, including zeroing the sum weight if any sum component is zero. The two endpoint restrictions are orthogonal compression. The displayed product corrects the transition denominator from $\prod(b_i+1)$ to $\prod(b_i-1)$. Now use the unit-vector form of box slices (2). The bound for $R_K$ is identical with the corresponding sites.

Both mask sizes are tight in the two regimes of (3). For any fixed nonvanishing threshold first discard the two size tails, then discard the terms of (2) with $r_J$ or $r_K$ above a sufficiently large constant by (4). These events are determined by the masks. In particular a positive mean of $|b_f(J,j)|$ on masks with **bounded** $r_J$ is necessary for a substantial original pairing, for at least one choice of $M,a,b,c$. For the one-diagonal test this concerns the alternating rank on the indicated single coordinate. The ambient alternating rank can still diverge. At arbitrary multiplicities [hidden update](hidden-update.md) gives a different direct cancellation theorem without any inverse input.


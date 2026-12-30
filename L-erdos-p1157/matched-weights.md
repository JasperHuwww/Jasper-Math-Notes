# Small representations control products of matched-slot tests

[PROOF, provisional hand proof for priority review] This strengthens [orbit extensions](orbit-extensions.md) on groups satisfying the bounded-index condition. It dispenses with the orbit and central lifting arguments in that setting. We first isolate the matched slot and then prove the mixed product estimate needed for [transitive lifts §§2–5](transitive-lifts.md).

## 1. Statement

Let $G=G_n$ be any sequence of finite groups satisfying
$$
             \sup_{n,\,[G:H]\le j} |H/[H,H]|<\infty
                      \qquad\text{for every fixed }j.              \tag{1}
$$
Let $K=K_n\lhd G$ be such that for each fixed $L$ every irreducible of $G$ through degree $L$ is trivial on $K$ eventually. Suppose $Q=G/K$ has the uniform square bound
$$
     \inf_n\ \inf_{0\le A\le1,\ \mathbb E A\ge\delta}
        \mathbb E_{a,a',c\in Q}
          A(a,a^{-1}c) A(a',a'^{-1}c)
          A(a,a'^{-1}c) A(a',a^{-1}c)>0
                       \qquad\text{for every fixed }\delta>0.     \tag{2}
$$
All expectations use normalized measures. Then $G$ also has (2). In the case $|G|\to\infty$ this gives cubic supersaturation on at most seven vertices. There is **no** condition on conjugation orbits of kernel characters.

The shape of a test at a matched cell $(a,b)$ of the quotient, $c=ab$, is
$$
        D(a,b)=\mathbb E_{t\in Q}
               h(a,t^{-1}c)\,k(t,b)\,l(t,t^{-1}c),                \tag{3}
$$
with all three factors arbitrary real functions bounded in absolute value by one. It comes from freezing that matched cell in (2). The other matched cell admits the identical class by exchange. For the simpler estimate in §3 all tests have this form. Sections 4–5 handle both types of slot simultaneously.

## 2. A low-degree test inside a large correlation

Write $P_L$ for the orthogonal projection to the coefficient spaces of irreducibles of $G$ of degree at most $L$. A function of $(x,z)\in G^2$ of the form
$$
    r(x) J(x,z),\qquad |r|\le B,\qquad
    P_L J(\cdot,z)=J(\cdot,z),\qquad
    \sup_z\|J(\cdot,z)\|_2\le B                                   \tag{4}
$$
has bounded $L^p$ norm for every fixed finite $p$, in terms of $B,L,p$ and (1), by [small images §3](small-images.md). All functions can be real since the cutoffs respect conjugation.

We use the following extraction. Let $\phi$ on $G^2$ have $\|\phi\|_{16}\le M$. Set
$$
        h_\phi(x,x',z,z')=\phi(x,z)\phi(x,z')\phi(x',z)\phi(x',z').
$$
If $\|W h_\phi\|_2\ge\eta>0$ for the common motion on repeated rectangles, then $\phi$ pairs to a positive constant with some (4) at bounded $B,L$. All bounds here are uniform at fixed $M,\eta$ and fixed data in (1).

Indeed let $v_{z,z'}(x)=\phi(x,z)\phi(x,z')$. Without a boundedness assumption the proof of [small images (7)–(8)](small-images.md) gives
$$
 \|W h_\phi\|_2^2
  \le D^{-2}\|h_\phi\|_2^2+
   C_D^{1/2}L^{-1/2}\mathbb E_{z,z'}\|v_{z,z'}\|_2^4
            +\mathbb E_{z,z'}\|P_L v_{z,z'}\|_2^4 .              \tag{5}
$$
The rank-one estimate on each high block is homogeneous. Both norms multiplying the first two coefficients are bounded by $M^8$, by Hölder or Jensen. Fix $D$ and then $L$ so the last expectation is at least $\eta^2/2$. To control the upper tail use $\mathbb E\|v_{z,z'}\|_2^8\le M^{16}$. Consequently, for some fixed $0<\alpha<B_0$ a positive fraction of $(z,z')$ satisfy
$$
          \alpha\le\|P_L v_{z,z'}\|_2\le B_0,\qquad
                   \|\phi(\cdot,z')\|_8\le B_0 .
$$
For example discard the upper tail by the eighth moment and Cauchy, then the lower tail. Fix $z'$ with a positive fraction of good $z$. Set $J(\cdot,z)=P_L v_{z,z'}$ on those $z$ and zero otherwise. Pairing $\phi(x,z)$ with $\phi(x,z')J(x,z)$ gives the average of the retained squares, bounded below. Truncating $\phi(x,z')$ at a sufficiently large constant preserves half that lower bound by Hölder, using the fibre bound, the global norm of $\phi$ and the $L^2$ bound on $J$. This proves the extraction.

## 3. Vanishing against products at a matched slot

Let $u,v,w$ be arbitrary real unit-bounded functions of $x,y,s$ respectively on $G$, with $v$ of mean zero on every coset of $K$. With $a=\bar x,b=\bar y$ we claim for every fixed $m$
$$
           \mathbb E_{x,y\in G} u(x)v(y)w(xy)
                         \prod_{i=1}^m D_i(a,b)=o(1)              \tag{6}
$$
uniformly, allowing each $D_i$ its own tests in (3). Extra quotient vertex factors are absorbed in $u,v,w$. In particular multiplication of $v$ by a quotient function preserves the centering.

Suppose the absolute correlation stays positive on a subsequence. Use independent uniform $t_i\in G$ projecting to the sampling variables of (3). Write $s=xy$. We have an integral of
$$
      u(x)v(y)w(s)\prod_i
          h_i(x,t_i^{-1}s)\, k_i(t_i,y)\, l_i(t_i,t_i^{-1}s),     \tag{7}
$$
using pullbacks. Replace each $h_i$ in turn by a function of type (4), keeping a positive absolute correlation. We may lose constants depending on the previous steps. Replacement functions on the full group need not descend to the quotient. The $k_i,l_i$ are left unchanged.

To justify a step at $i$, take $\phi$ to be the conditional mean of all factors except $h_i$ given $(x,z)=(x,t_i^{-1}s)$. These coordinates are uniform independent. Its $L^{16}$ norm is bounded by conditional Jensen and Hölder, since all previously inserted functions have bounded norms through every fixed exponent, and each individual pair at which they are evaluated has uniform product law. The old $h_i$ was still unit-bounded, so $\|\phi\|_2$ is bounded below. Inserting $\phi$ at that position gives $\|\phi\|_2^2$.

Now truncate **only for this last test** the previously inserted factors at a sufficiently large constant. The change is small by Hölder with the same marginal bounds, using $L^{16}$ for $\phi$ and e.g. $L^{4m+4}$ for the others. Freeze all $t_j$ for $j\ne i$. All factors involving those indices, and $u,v,w$, form a single bounded function at $(x,y)$, since $s=xy$. The other two bounded functions are at $(t_i,y)$ and $(t_i,t_i^{-1}s)$. Hence [Theorem Q, Lemmas 0 and 2](theorem-Q.md) bound this last truncated integral by a constant times $\|W h_\phi\|_2^{1/4}$. This use of the diagonal estimate allows an unbounded function at the distinguished slot. It follows that $\|W h_\phi\|_2$ is bounded below. Apply §2 to get a function (4) pairing with $\phi$. By definition of $\phi$ this keeps a positive integral with the **original untruncated** earlier functions, as required.

After all steps, freeze every $t_i$. The integrand in $(x,s)$ has the form
$$
     U(x) V(x^{-1}s) W_0(s)\ J_0(x,s).
$$
Here $U=u\prod r_i$ is bounded, $V(y)=v(y)\prod k_i(t_i,y)$ has coset mean zero, $W_0$ is bounded by one, and $J_0=\prod_i J_i(x,t_i^{-1}s)$ has row frequency degree at most $D=\prod_i L_i$ with uniformly bounded $L^2_x$ norm for **each** $s$. These statements follow by tensoring coefficient spaces and by Hölder and §2. Empty products are allowed, with $D=1$. Thus it suffices to show
$$
              \mathbb E_s
                 \|P_D^x(U(x)V(x^{-1}s))\|_2^2=o(1).               \tag{8}
$$

The map $(x,y)\mapsto(x,s=xy)$ identifies the simultaneous action $(x,y)\mapsto(xg,g^{-1}y)$ with right translation of $x$ at fixed $s$. In function spaces one takes the pullback by this displayed substitution, which is a representation. Left and right degree cutoffs on scalar functions are identical. Therefore (8) is the low projection of a decomposable tensor under the right and left regular actions. Decompose into pairs of irreducible copies as in [small images §5](small-images.md). The second factor has zero projection through each fixed $L$ eventually by the coset mean condition. Estimate (6) there, allowing duals, bounds the squared projection by $C_D^{1/2}\|U\|_2^2/\sqrt L$. Let $L$ tend to infinity after the sequence limit. This proves (8), contradicts the correlation and proves (6).

## 4. A variable-vector matrix coefficient

Here is the extra observation needed for different slots. Suppose $\pi$ is an irreducible representation of $G$ of degree $d$, and $A(x),B(x)$ are functions into its space with each scalar entry in the range of $P_D$. Then
$$
 \mathbb E_x |\langle\pi(x)A(x),B(x)\rangle|^2
       \le \frac{C(D)}{\sqrt d}\,
                     \|A\|_{L^2(\mathcal H)}^2\|B\|_{L^2(\mathcal H)}^2.
                                                                    \tag{9}
$$
This works for any multiplicity by applying the estimate to each copy, taking the $L^2$ triangle inequality and then Cauchy over the copies. It is important that the norm constant be independent of the number of degree-$\le D$ types.

For a single copy, the integrand is the matrix coefficient of $\pi\otimes\bar\pi$ between $A(x)\otimes\overline{A(x)}$ and $B(x)\otimes\overline{B(x)}$. On expanding in fixed bases, the product of the four scalar entries of $A,B$ with the indicated conjugations belongs to degrees at most $D^4$. Thus in the integral we may **exactly** project the representation $\pi\otimes\bar\pi$ onto the sum of its components through degree $D^4$. Indeed every coefficient of each discarded component is orthogonal to the scalar product test, including after conjugation. This is projection onto a fixed invariant subspace of the representation, independent of $x$. Move that projection to both vector arguments. By [small images (6)](small-images.md) their projected norms are bounded pointwise by $C_D' d^{-1/4}\|A(x)\|^2$ and $C_D' d^{-1/4}\|B(x)\|^2$. The remaining integral is controlled by Cauchy and the fourth moment inequality on the low degrees. Its vector-valued version follows by expanding the sum of squares in an orthonormal basis and applying the scalar inequality to each entry. This proves (9).

In particular for the left regular action $\mathcal L_x$ and functions $A(x),B(x)$ into $L^2(G)$ of the same low degree in $x$, if $A(x)$ has no components through degree $L$ in its **value space** for every $x$, then
$$
 \|\langle\mathcal L_x A(x),B(x)\rangle\|_{L^2_x}
      \le C(D)^{1/2} L^{-1/4}\|A\|_{L^2_x(L^2)}\|B\|_{L^2_x(L^2)}.
                                                                   \tag{10}
$$
Use the preceding sum over copies and discard the components of $B$ through degree $L$. There is no uniform bound required on the pointwise dimensions of the vectors.

## 5. All products, including the two crossed slots

Adjoin to (3) the functions
$$
          D'(a,b)=\mathbb E_t h(t,b)\, k(a,a^{-1}t b)\,
                                             l(t,a^{-1}t b).       \tag{11}
$$
This freezes a crossed position, the other crossed position being $(t,a^{-1}t b)$. Both crossed positions give this class by symmetry. Then (6) holds for every fixed product of (3) and (11), again with arbitrary additional quotient vertex factors. Here we give a proof covering both types at once.

Do the extractions on $Q$ itself. The quotient satisfies (1) with the same bounds by pulling subgroups back. Begin by averaging $u(x)v(y)w(xy)$ above each quotient cell $(a,b)$ to obtain a scalar multiplier $\nu(a,b)$ of absolute value at most one. Suppose the integral against the product stays bounded away from zero.

First replace each entire factor (11) in turn by a function (4) on $Q$, retaining a positive absolute correlation. In fact the product $\phi(a,b)$ of all remaining factors including $\nu$ has bounded $L^{16}$ norm by Hölder, with constants allowed to depend on earlier replacements. If its integral against (11) is large, the diagonal estimate of [Theorem Q, Lemmas 0,2](theorem-Q.md) gives a lower bound on $\|W h_\phi\|_2$ on the quotient. Use §2 on $\phi$.

Now expand the factors (3). Replace the $h_i$ in those factors as in §3, still on $Q$. The previously inserted diagonal functions are bounded in every fixed $L^p$ and involve only $(a,b)$, so the same truncation in the auxiliary test works. The extra multiplier $\nu$ remains unchanged. This gives a positive absolute correlation after finitely many replacements with all cutoffs and norms bounded along the chosen subsequence.

Lift this integral back to $G$, undoing the conditional average defining $\nu$. Freeze the other row parameters $t_i$. The integrand has the form
$$
         U(x)V(y)W_0(xy)\,J_1(x,\bar y)\,J_2(x,\overline{xy}),      \tag{12}
$$
where $U,V,W_0$ have fixed sup bounds and $V$ is still centred above every quotient column. The multipliers $r_i(x)$ were absorbed into $U$, the unchanged $k_i(t_i,\bar y)$ into $V$, and $l_i(t_i,t_i^{-1}\overline{xy})$ into $W_0$. Here $t_i$ are in $Q$. Both $J$ functions have bounded degree in $x$ and bounded second norms there uniformly at each fixed second argument, by (4), tensoring and Hölder. Crucially, a factor from (11) uses $\bar y$ and a factor from (3) uses $\overline{xy}$.

Apply (10) with
$$
       A(x)(y)=V(y)J_1(x,\bar y),\qquad
       B(x)(s)=W_0(s)J_2(x,\bar s).
$$
The average in $y$ of (12) is $U(x)$ times the displayed coefficient of $\mathcal L_x$, since $s=xy$. The low-degree assertion concerns their argument $x$ only. The first vector has coset mean zero in $y$ for every $x$ and hence zero projection through each fixed degree there eventually. Their integrated squared norms are bounded independently of the frozen parameters. Take the sequence limit and then $L\to\infty$ in (10). This contradicts the correlation and proves the full product estimate.

## 6. Counting with the same model at all four positions

We give details of the transfer to keep track of the order of the cutoffs. If $|Q|$ is bounded, all low representation counts are bounded at each fixed cutoff, so [trilinear compactness §7](trilinear-compactness.md) and [one-part counting](one-part-counting.md) apply. We may suppose $|Q|\to\infty$ along any remaining putative counterexample.

Mark the actual table with $0\le F\le1$ of density at least $\delta$. Two consequences have been proved.

* At cost $\epsilon$ per diagonal position one can replace $F$ there by the average $P$ over a row colour and column colour inside their respective cosets at each quotient cell. This uses exactly [orbit extensions §2](orbit-extensions.md) from (3) onwards, since (1) and the triviality on $K$ through fixed cutoffs are assumed here. The other three functions can be arbitrary unit-bounded tests. The number of colours $k$ is bounded at fixed accuracy.
* For any three global indicators of vertex sets, the error between their joint frequency on an actual block and the product of their three separate frequencies is $o(1)$ in pairing with any fixed product of the quotient tests (3),(11) and vertex factors. Indeed the error equals the average of the product of the **three centred indicators** above the block. Each pair of vertices is uniform independent there. Apply §5. This is uniform in the three sets.

Here is a direct single-orientation version of [transitive lifts §§3–5](transitive-lifts.md). For $c=ab$, $s$ above $c$, let $f_{ab}^{ij}(s)$ be the mean over $x$ above $a$ of $F(x,x^{-1}s)$ times the indicator of row and column colours $i,j$ there. For $b'=a'^{-1}c$, the count after the diagonal replacements is
$$
 \mathbb E_{a,a',c}
     \sum_{i,j,i',j'} P_{ab'}^{ij'}P_{a'b}^{i'j}
           \langle f_{ab}^{ij}, f_{a'b'}^{i'j'}\rangle_{s:c}.       \tag{13}
$$
At each $c$ partition the actual labels above it into boundedly many colours so replacing both functions by their averages there costs at most $\lambda$ in average absolute inner-product error on the list indexed by $(a,i,j)$, with uniform probability on the list. Indeed the inner-product errors are inner products of residuals. If their average absolute value exceeds $\lambda$, one residual correlates with the others above $\lambda$ in absolute mean. Split by bins of that residual of width $\lambda/2$. Mean squared projection of the residuals rises from zero by at least $\lambda^2/4$, by Cauchy. Since mean energy is bounded, this terminates with $j_0$ colours bounded in terms of $\lambda$. The loss in (13) is at most $k^4\lambda$.

Write $p_i(a),q_j(b),r_l(c)$ for the colour frequencies at each quotient vertex. At $e=(a,b)$ let $m_e^{ijl}$ be actual marked mass in this triple of colours in units of the full block. For each triple there are numbers
$$
                0\le M_e^{ijl}\le p_i(a)q_j(b)r_l(c)               \tag{14}
$$
approximating $m_e^{ijl}$ against each individual test (3) or (11) times arbitrary unit-bounded vertex factors, and against vertex factors alone, within any fixed $\eta$ for large orders. Indeed the marked mass is dominated by the unmarked joint frequency. If the box (14) misses the required inequalities, separate it from the candidate by a convex combination $g$ of signed tests, using compactness and finite-dimensional separation, as in [transitive lifts §3](transitive-lifts.md). This gives a discrepancy greater than $\eta$ of the actual unmarked frequency minus the cap against $g_+$. A polynomial of fixed degree approximates positive part uniformly on $[-1,1]$ within $\eta/3$. Its powers of $g$ use only convex combinations of the fixed products already controlled above, a contradiction.

In (13), after label averaging, a diagonal factor is $\sum_l m^{ijl}/(p_i q_j)$ and each matched factor at label colour $l$ is $m^{ijl}/r_l$, with the two matched factors multiplied and averaged with weights $r_l$. Zero denominators give zero factors. These rules also give factors bounded by one from $M$. Discard each term requiring any endpoint colour of frequency below $\theta$ or a label colour of frequency below $\theta$. In either formula the loss is at most $(4k+j_0)\theta$, by the uniform endpoint marginals conditional on the label colour in the unmarked distribution. Telescope the remaining four factors to their versions using $M$. Each difference costs at most $\theta^{-2}$ times the error of the corresponding numerator on an individual allowed test. Indeed the other three factors are functions at their own cells. The label weight can go on a remaining matched cell. All denominator cutoffs and frequency cutoffs for the changed cell are vertex factors. Thus the loss is at most $4 k^4 j_0^2\theta^{-2}\eta$. This uses the **same** model $M$ in the two kinds of positions.

Finally sample one colour per quotient vertex independently from the frequencies. Use $Z(e)=M_e^{ijl}/(p_i q_j r_l)$ at the sampled colours, with mean density at least $\delta-k^2 j_0\eta$. In the model count lower each diagonal factor to $\delta/4$ times its threshold indicator at $\delta/4$. Also restrict the matched factors to cells where this same indicator holds. This trims at most $\delta/4$ of the expected density of $Z$. The expected square count of the trimmed weights is bounded below by a constant depending only on $\delta$ and (2) if $k^2j_0\eta\le\delta/4$. Replace the sampled crossed weights by the threshold indicators, increasing that count. Except for trivial quotient boxes, of mass $1/|Q|$, the resulting expectation is precisely the trimmed model expression with those indicators on the diagonals. The two arms use the **same** sampled label colour. The two row colours and two column colours are independent and the indicators ignore the other labels. This proves a model lower bound independent of all approximation accuracies. Choose $\epsilon$ first, then $\lambda$ after $k$, $\theta$ after $j_0$, and finally $\eta$. This proves §1.

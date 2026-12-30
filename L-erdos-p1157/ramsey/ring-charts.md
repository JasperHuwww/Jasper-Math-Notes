# Arbitrary fixed odd commutator exponent

[JOINT PROOF mod LIT, provisional hand deduction.] We use [power box](power-box.md) and its inputs and the graph comparison from [integer charts](integer-charts.md). The multi-pivot deduction additionally uses the BES notes [phase descent](../phase-descent.md), [ring sampling](../ring-sampling.md) and [horizontal product](../horizontal-product.md). The key statements require independent review. There is no claim of formal certification, priority or effectiveness.

## 1. Thresholds

Fix an odd integer $D>1$, possibly divisible by prime squares. Write $p^{l_p}\parallel D$ for its primary factors. For $R_p=\mathbb Z/p^{l_p}$ put $V_p=R_p^k$, $Z_p=\bigwedge^2_{R_p}V_p$. Use the walk
$$
          (r,z)\longmapsto (r+h,z+r\wedge h)
$$
with independent uniform $h\in V_p$ on $V_p\times Z_p$. Define $\chi_{p,l_p}$ to be the supremum of limiting indicator densities over sequences $k\to\infty$ with probability of both endpoints marked tending to zero. Set
$$
                         \Lambda_D=\max_{p\mid D}\chi_{p,l_p}.
$$
At $l_p=1$ the parameter is $\lambda_p^\infty$ by [squarefree charts §2](squarefree-charts.md). Reduction of a free higher-power model to a lower one preserves the walk, so the parameters are nondecreasing in precision. They are at most the unrestricted $\chi_p$ of [horizontal rings](horizontal-rings.md). Equality at different precisions has not been shown.

Use finite groups $G$ of class at most two with $\exp G'\mid D$. No exponent bound is imposed on $G$. On the table $ABC=1$ use pivot $C$ with $x=A,y=B^{-1}$ and slots
$$
                         (x,y),(xg,yg),(xg,y),(x,yg)
$$
for independent uniform $x,y,g$, and rotate cyclically. For $j$ specified pivots let $\Delta_j,\Gamma_j$ be the suprema of limiting means of one common mark $0\le f\le1$ with vanishing four-mark averages, respectively vanishing averages on the two crossed positions, at **each** specified pivot. We obtain
$$
           \Delta_1=\Gamma_1=\Lambda_D,\qquad
           \Delta_j=\Gamma_j=\Lambda_D^j\quad(3\nmid D,\ 1\le j\le3).       \tag{1}
$$
The upper bound on the four-mark problem holds as well for the finite type rules of [horizontal incidences (1)](../horizontal-incidences.md), and relatively to the central tests below. In general $\Gamma_j\le\Delta_j$. The lower bound $\Lambda_D^j$ follows by taking a maximizing primary model along a near-extremal sequence. Use its group law $(r,z)(s,w)=(r+s,z+w+r\wedge s)$, with the walk mark read at $(i-k',2(u+v))$ on inputs $(i,u),(k',v)$. This realizes its exact two-position count by horizontal rings §2. Intersect the $j$ copies after independent uniform left translations of each pair of inputs in its own chart, as in [horizontal pivots §2](../horizontal-pivots.md). Their expected intersection density is the $j$th power and the crossed counts can only decrease.

At $3\mid D$, $j\ge2$ the general bounds from this argument are
$$
          \max\{\lambda_3^\infty,\Lambda_D^j\}
                        \le \Gamma_j\le\Delta_j\le\Lambda_D.
$$
The extra lower example is the exponent-three coincidence. Coincidence need not hold on the higher ternary powers. At $D=3$ these bounds agree.

## 2. Eligible graphs at the full precision

Put $R=\mathbb Z/D$. A finite simple graph $J$ is eligible if for some $k$ its vertices are labelled by
$(r_i,b_i)\in R^k\times\bigwedge^2_R R^k$ with
$$
        b_j-b_i=r_i\wedge r_j\quad\text{over }R\text{ at each edge},
$$
and for each vertex the differences to its neighbours are linearly independent after reduction modulo **each prime** dividing $D$. Then
$$
                  \inf_{J\ \mathrm{eligible}}\alpha(J)/|J|=\Lambda_D.  \tag{2}
$$

For the upper bound in (2), include the zero step in each primary family over all dimensions. It precludes positive density with vanishing count in bounded dimensions. The walks are transitive and symmetric. By [soft products (3)](soft-products.md) their product has vanishing-count threshold $\Lambda_D$, also for fractional marks. This gives a positive uniform lower bound on occupied edge probability at any fixed excess, in particular on the equal-dimension products identified by CRT with the free $R$ model. Conditioning each increment to be nonzero modulo every $p\mid D$ changes the probability by at most $\sum_{p\mid D}p^{-k}$. Sample $Cn$ independent such edges (rounded up), $n$ the order of the model. The same union bound as in squarefree charts §2 excludes large independent sets for fixed large $C$. At each vertex and fixed incidence count, the increments reduced at $p$ are independent uniform nonzero vectors in $\mathbb F_p^k$, by translation, symmetry and conditioning. Expected degree stays bounded, so the expected proportion of vertices failing any independence condition tends to zero. Isolate those vertices and suppress repeated edges. This proves the upper bound.

For the reverse inequality one must permit **vanishing** probabilities on the increasing primary models. Given a fixed eligible $J$, project its labels to the maximizing primary factor. Map the free module there to a much larger one by independent uniform basis images, using the induced exterior square on the centre. Apply an independent uniform left translate. Every fixed vertex is uniform and every edge has the original walk law since some increment coefficient is a unit. Thus a near-extremal indicator pulls back in expectation to its own density with $o(1)$ occupied edges on $J$. Delete one endpoint for each such edge and take expectations. This proves the reverse inequality, including when a labelling is noninjective.

## 3. The quadratic restriction and the one-pivot comparison

Use the cover $V\times Z$ with $V$ supported on the primes of $D$, $DZ=0$ and $B:V\times V\to Z$ biadditive alternating. Repeat integer charts §§3–7 with [squarefree charts §3](squarefree-charts.md) and the graph in (2). Here are all changes of modulus.

1. For the lifted positions take representatives modulo $D$, rather than just modulo its radical. The primitivity test still uses the primes only. The integer sampler maps any such primitive step onto $V$ by surjectivity on each primary factor separately. Its random stencil is injective modulo every $p\mid D$ with probability $1-o(1)$. The gcd of the integer maximal minors in the partner interpolation is a unit modulo $D$ because the matrix has full row rank at every residue field. The integer Bézout right inverse and the label interpolation of squarefree charts §3 follow unchanged. In the cocycle use the actual ring labels $b_i$, since $B$ factors through $V/DV$ in each variable and induces the required map on the exterior square over $R$. This gives the matched identity in integer charts (6) at full precision.
2. On any current central subgroup $W$, a quadratic reading is, up to a constant, an $R$-valued linear form plus half a symmetric biadditive form on the diagonal, by oddness. For $k_0=2l+l^2$ generators of $K$ on a desired new dimension $l$, cut by all polar characters in integer charts §4. With $b_0$ readings per cell and width $M$ the restricted subgroup has index at most $D^c$, $c=4(2M+1)^{2l}b_0 k_0$. Each of the at most $c$ equations is the kernel condition for a homomorphism to $R$. Testing the resulting invariance at zero and the prescribed protecting samples uses all $R$-combinations of the generators. These equations in a copying matrix over $R$ have fifth differences zero by biadditivity and quadratic expansion. At fixed new cell, the same joint alphabet and four auxiliary matrices in integer charts §4 give all equations at the copied identity blocks. This requires only differences, including at the prime three. The polar cut then contains $K$ and the samples, and the zero and polar conditions give the desired invariance throughout the restricted subgroup.
3. For each observable on $W^a$, at most $D^{ca}$ Fourier coefficients enter its mean on any such subgroup. By Parseval there are boundedly many large coefficients. A nontrivial character of $W$ annihilates each independent uniform sample with probability at most $1/\min_{p\mid D}p$. Thus the finite sample protects all means on every subgroup of the stated index containing it, with any prescribed positive accuracy, by taking a sufficiently large fixed sample before DHJ. The cost in the nonnegative conditional count is at most $D^{3c}$. The final dimension may grow sufficiently slowly. The group $W$ and its restrictions need not be free modules.
4. Use [Candela, González-Sánchez and Szegedy, Theorem 1.9](https://arxiv.org/pdf/2311.13899#page=4) for ordinary $U^3$ regularization on all current subgroups. The three-direction inverse for the initial partitions is [power box (1)](power-box.md), including reflection. All phases have bounded value groups after subtracting constants. Their individual value tests have absolute Fourier cost one. The three directions for each unary in the graph comparison change its argument only by units $\pm1,\pm2$ and kill all other distinct forms. Thus integer charts §7, including the fixed positive energy gain on a failed replacement, works without alteration. The ideal lower bound uses abelian counting on the full subgroup. It is independent of test complexity and active fraction, as required for the error order in §8 there.

Consequently integer charts §8 gives the relative threshold (2) against arbitrary boundedly many finite colours of each of the three central axes and boundedly many quadratics on the two central inputs, separately at each projected cell. The cover and step comparison of integer charts §9 apply to the product of the relevant Sylow groups with the abelian remainder. This concludes (1) at one pivot for unrefined marks and equal matched types.

For the general finite rule at one pivot use [horizontal incidences §2](../horizontal-incidences.md) with $j=1$ and quadratics throughout. In the single-cell smoothing of the extra sum the other forms are $u,v,u-v$. Take the directions $(0,1),(1,0),(1,1)$, changing the target $u+v$ by units. In the vertex comparison for $2w$ take $w$ alone and the two changes with unit $w$ and all $z_i$ changed by $+1$ or all by $-1$. Three differences suffice. The graph count is the quadratic one above. Each allowed true count on a primitive square is nonnegative, so a fixed number of types causes no change to the maximum argument. This proves the claimed finite rule even when $3\mid D$ at one pivot.

## 4. Review of the multiple-pivot extension

The BES session independently identified the same constants with the limiting maximum independent fractions of the **primitive** graphs in [horizontal product rings §§1–2](../horizontal-product-rings.md). For fixed precision the identification follows by using the random linear map in §2 from any fixed primitive graph of smaller dimension. All its edges have the exact target walk law. Conversely nonprimitive steps have probability $p^{-k}$. This establishes the equality with $\chi_{p,l}$ at fixed $l$ and gives no interchange of the two limits.

For $3\nmid D$ we use [horizontal product rings §§3–4](../horizontal-product-rings.md) for the simultaneous upper bound in (1). Here are my independent checks of its extra inputs and the transfer.

* In [phase descent](../phase-descent.md) the extension in [Candela, González-Sánchez and Szegedy, Theorem 1.12](https://arxiv.org/pdf/2311.13899#page=5) suffices since the lift of the coordinate generators plus an independent uniform kernel element gives a uniform point over a uniform base. Freeze the latter by the triangle inequality. At precision $p^s$, translation by $p^{s-1}Sy$ fixes the quotient and all absorbed terms. Cauchy applied to the subgroup average gives the mean of one derivative bounded below by the squared correlation. Raising to $2^{d-1}$ after the $U^{d-1}$ bound gives $\epsilon^{2^d}$, exactly the bias of the order-$d$ form with one short-coordinate input. Applying [Milićević, Theorem 3](https://arxiv.org/pdf/1902.09830#page=2) and telescoping as in (5) there are valid since $d!$ is a unit. The lift of each product need only agree coefficientwise modulo $p$. Fourier expansion of the lifted products costs at most $p^{sr}$ for $2r$ residue coordinates. Thus the precision drops for the current degree, even though lower degrees may keep full precision.
* In [quartic sampling](../quartic-sampling.md) the high moment of order $2s$ at rank defect $j$ uses $j$ free frequencies and at most $j$ additional independent frequency forms. Pushing forward the first product before taking absolute values costs $(3/e)^j$ by Fourier inversion. Of the $2s$ factors at least $2s-2j$ can then be estimated by $e=p^{-r/4}$. Including the defect probability $O_{s,p}(p^{-rj})$ gives $O_{s,p}(p^{-rs/2-rj/4})$ or better. The offset constraints on polarizations are essential for invariance under the prescribed correction group. The coefficient failure probability is paid before conditioning for extra nonnegative counts.
* In [ring sampling](../ring-sampling.md) using the restricted first block for the subgroup $p^{a-1}Y$ gives uniform field columns regardless of short cyclic summands. The second block is independent after the first is frozen, so it can sample the set of bad cosets as well as the quotient mean. The bound for exceptional points of good cosets uses an independent uniform starting point. Averaging the smaller subgroup estimate over translates gives the full sampler. In the digit-degree bound, a monomial of degree at most $d$ uses at most $d$ digits, so its binomial coefficient of order $h\ge p$ has degree at most $d(p-1)\le dh$ as a field function. For $h<p$ the polynomial formula is valid. Hence a digit at position $j$ costs at most $dp^j$ by the binomial sum rule. Pairwise independent images in the isolation proof use representatives with distinct reductions, avoiding the nonprimitive differences of the full module. The root condition is for the original systems over the ring. It remains meaningful after affine translation.
* After restricting one primary group, average every observable and every required nonnegative count over the **current** subgroups on the other components before the next restriction. The tested central means are joint means. The inclusion of subsequent correction subgroups follows from biadditivity. Five differences suffice both for the three ordinary forms and three extra forms in a cell, and at a graph vertex by repeating the $w$ direction twice. The single-cell determinant $3$ is the only additional unit requirement. In the finite type argument a common list on all matched positions is fixed before making an edge-specific choice of two types. The edge count drops the graph indicator only after this choice.

These checks support the hand deduction under the stated inputs. They do not audit the literature proofs. In particular at one pivot §3 avoids every extra quartic input of this section.

## 5. Partial-colouring and design transfer

Let $p_0$ be the least prime divisor of $D$. By [horizontal rings §§3–5](horizontal-rings.md) and the separate strict scalar checks of [horizontal match §§12–13](horizontal-match.md), put
$$
 \theta=\begin{cases}
 0.19818 &p_0=3,\\
 0.11101 &p_0=5,\\
 (2p_0-1)^{-1}-(80p_0^3)^{-1}&p_0\ge7 .
 \end{cases}
$$
Under those inputs $\Lambda_D<\theta$. Take $j$ in the equality range (1). In a partially coloured group table covered on at least fraction $c\theta^j$ by $c$ colours, with $c\theta^j\le1$, some one colour has $\Omega_{D,c}(|G|^3)$ four-sets using **one of** the tested pivots. Indeed the largest colour has density at least $\theta^j$. The sum of its normalized true counts over these pivots cannot tend to zero. Discard the identity step and divide by bounded multiplicity. For $p_0=5$ and $j=3$ this gives
$$
       \theta^3=0.001368000663301,\quad
       730\theta^3=0.998640484209730,\quad 731\theta^3>1 .
$$
For example 100 colours need coverage at least $0.1368000663301$ at these parameters. These are sufficient coverage bounds. The number 730 is only the largest integer fitting this numerical trial. Full-table results for fixed palettes have a different scope.

The actual-area statement [horizontal incidences (4)](../horizontal-incidences.md) applies with $\Lambda_D^j$. In a partial Latin table with parts of size at most $n$, the aligned triples have group coordinates of product one with $|G|=O(n)$. Require bounded fibre multiplicities or the diffuse incidence condition (5) of that note. On any two chosen parts the representatives can be chosen independently, using a fixed enumeration in the remaining fibre as the type. The finite rule ensures the two uses of a repeated coordinate agree as actual vertices. Weight by the two fibre sizes before averaging, after truncation, to compare to the area of that actual rectangle. This yields the same coverage criterion when the area is $\Omega(n^2)$ and only aligned coloured triples count in the numerator.

In a partial $S(t,r,n)$, $2\le t<r$, impose these hypotheses uniformly on a positive proportion of $(t-2)$-set links, taking one triple per selected block on three disjoint parts in each link as in [integer charts §10](integer-charts.md). One colour then has $\Omega(n^{t+1})$ distinct four-block sets with union size at most $4(r-t)+t+1$. The colour can be fixed by pigeonholing the links and the pivot can vary. The union bound is $(t-2)+7+4(r-t-1)$ and each output has at most $\binom r{t-2}$ possible bases. No chart extraction is provided. Neither unrestricted Steiner systems nor general BES supersaturation follow.


# A strict gap on mixed products of bounded Steiner and binary projective systems

[PROOF, provisional, high priority for independent audit] We propose to remove the approximation hypothesis in [plane profiles](plane-profiles.md). The argument uses [switch algebra](switch-algebra.md), [pinned comparison §§1–3](pinned-comparison.md) and the finite sign calculation and palette argument of plane profiles. It does **not** use the three-position preprint input of that note. The limiting argument below is new and should be checked independently.

## 1. Statements

Fix $b\ge3$. Let $L$ be a product of Steiner triple system tables of individual orders at most $b$, including their idempotent diagonal. There is a constant $\xi_b>0$ such that for any nine indicators on $L$ in the notation of [plane profiles (1)](plane-profiles.md),
$$
               \max_{ij} e_{ij}\le \xi_b
                \quad\Longrightarrow\quad
                           \bar p\le 1/2-\xi_b .                    \tag{1}
$$
This is for three separate axes and all 27 tests.

Consequently there exist $\epsilon_b,c_b>0$ such that the following hold for sufficiently large order $n$ on arbitrary coordinate products of these factors and **any number of binary projective systems of arbitrary dimensions**, with unrestricted repetitions.

* With three separate parts, density at least $1/2-\epsilon_b$ among the $n^2$ cells forces at least $c_b n^3$ four-sets on at most seven vertices.
* As one Steiner system, retaining a fraction at least $1/3-\epsilon_b$ of its unordered blocks forces at least $c_b n^3$ four-block sets on at most seven points.

For the first consequence use [ternary gap §§2–3](ternary-gap.md) on just the binary factors. As in [plane profiles §5](plane-profiles.md), failure would give a sequence of nine indicators on the remaining bounded products with $\bar p\ge1/2-o(1)$ and all 27 errors tending to zero. This uses the half cap and the three rounds of comparison in their **four-test** form. For the second consequence use [ternary quotient §§1–5](ternary-quotient.md). Its exact section after the quotient extraction would give a contrary sequence for the first consequence on a product smaller by a bounded factor. These are threshold results. There is no uniformity in $b$, no arbitrary positive density conclusion and no result for unrestricted Steiner systems claimed here.

## 2. Selecting countable labels on a contrary sequence

Assume $\bar p\ge1/2-o(1)$ and all $e_{ij}\to0$. Use the same vertex alphabet on the three copies, keeping them separate. We construct a countable system of vertex labels $X$ and of cell labels, taking subsequences throughout. Letters $X(x),X(y)$ etc. denote evaluations of the **same list** on a vertex. The labels include a deterministic sublist $D$ of raw coordinates and normalized ternary forms, organized below. The entire list $X$ will be taken to contain $D$. Cell labels include the vertex lists at all three vertices, the nine-bit pattern $m$ and the auxiliary variables specified below. All label spaces may be taken to be countable products of finite sets and compact intervals. Distributions are limits of joint distributions on any finite lists in each of the three rectangle experiments. We explain the simultaneous requirements in detail.

**(i) Cut tests.** For each $F_i$ let $p_i$ in the limit be its conditional expectation given the three vertex labels. The following replacement is valid in a specified pivot orientation at the matched position $B'$ or $C$:
$$
                   F_i(B')\ \rightsquigarrow\ p_i(B').             \tag{2}
$$
It is valid in expectations against any product of bounded tests of the cell labels of $A$ and $D_{\rm cell}$ and a bounded test of the vertex label of the common pivot $s$. We use $D_{\rm cell}$ for the second cross to distinguish it from the deterministic tags $D$. The rectangle has
$$
      A=(x,y),\quad D_{\rm cell}=(u,v),\quad
      B'=(u,y),\quad C=(x,v),\quad
      s=L(u,y)=L(x,v).
$$
We order the three arguments of $p_i$ in their original axes, even when changing pivots.

To enforce (2), on the finite systems take the conditional mean of $F_i$ given the three current finite vertex lists. Require its residual multiplied by each fixed earlier pivot cylinder test $h(s)$ to have cut norm tending to zero on the transverse pair, for each of the three pivots. For accuracy $\eta$ a failure is witnessed by adding two vertex sets to the lists, gaining at least $\eta^2$ in squared norm of the conditional mean by projection against the product with the already named $h$. Use indicator cylinders. At the end of a stage check all requirements again. The estimate [pinned comparison (2),(8)](pinned-comparison.md) applied to this multiplied residual gives (2) against arbitrary bounded tests of the two crosses. The same holds at $C$ by interchanging the matched cells. First pass to the sequence limit for finite labels, with continuous tests for any interval variables, then send the stage to infinity using $L^2$ convergence of the conditional means and the uniform cell marginals. Finite conditional means converge in the required integrals since vanishing-mass atoms cost at most their mass. A monotone class argument extends the resulting measure identities to bounded measurable tests.

**(ii) Deterministic tags.** For each fixed earlier vertex cylinder indicator $a$ require the residual
$$
                   U=a-\mathbb E[a\mid D_j]
$$
at the end of stage $j$ to have $\max_{|\lambda|_W\le j}\|U_\lambda\|_2\le1/j$ in [switch algebra (1)](switch-algebra.md) and $\|T_U\|_{\rm op}\le1/j$, where $T_U(x,y)=U(L(x,y))$ in probability units. Here $D_j$ comprises the current finite raw and form tags. A failure of the first test is corrected by adjoining the raw coordinates at the $W$ positions and the product character on the other positions, since the entire indicated summand is then measurable. A failure of the second admits the same correction with a possibly larger bounded list, by [ternary quotient §3](ternary-quotient.md) using only bounded factors. Indeed the operator splits with orthogonal inputs and outputs on the character and $W$ lists, each contributing at most the $L^2$ norm of the corresponding block of $U$ (up to conjugating the characters). Many $W$ positions force small norm by (2)–(3) there. Each correction gains at least $1/j^2$ in the squared norm for the corresponding conditional mean on deterministic tags.

**(iii) Switch tests.** In each pivot convention include a list $H_0$ of cell labels containing the two raw vertex lists, the invariant differences $\psi(x)-\psi(y)$ for every selected form, and $K f$ for a countable determining family of earlier cell tests $f$. Here $K$ is the unweighted switch of [switch algebra §1](switch-algebra.md) in this convention, so $K f(A)$ is the conditional mean at the other cross. For example take all monomials in finite labels and bounded interval coordinates, rescaled to modulus at most one, in a diagonal enumeration. Take tests on the **whole** growing cell list. Put $H=(H_0,D(x),D(y))$ in each convention.

All requirements can be met together. At each stage first append the scheduled variables in (iii), and then run (i) and (ii) on the fixed earlier tests until simultaneous success. Both families of energies are nondecreasing under the additions, since a deterministic tag is also a vertex label. There are finitely many tests at any stage and the number and alphabet sizes of additions have stage-dependent bounds. The row or column sets found in (i) are added as bits. Take subsequences to stabilize finite combinatorial data and distributions. In particular for **every** finite linear combination of selected forms, stabilize whether its support size stays bounded or tends to infinity. In the bounded case name every position in that support as a raw coordinate as soon as the choice has been stabilized. These additions are included in subsequent stages. As in [ternary quotient §4](ternary-quotient.md), select basis representatives of the form span modulo combinations supported on finite named raw lists. The representatives are finite combinations of selected forms. Every nonzero combination of a fixed finite collection of representatives now uses a number of positions tending to infinity. All earlier tags are functions of finitely many named raw tags and representatives in the limit, after stabilizing the forms on the named positions. Conversely the representatives are measured by the original tags. No form of bounded but moving support is treated as a long form.

We therefore write $D$ as the independent raw coordinates and these independent ternary digits, with product uniform law. Every finite projection is eventually a uniform table quotient by [ternary quotient §2](ternary-quotient.md), since the digits are independent off any fixed raw list by the character criterion. In particular $D(L(x,y))=D(x)*D(y)$ for the coordinatewise Steiner operation on tags. These identifications apply to all three conventions.

## 3. The law at the two crosses

Fix one pivot. Use $Z_A,Z_D$ for the complete cell labels of the two crosses, $H_A,H_D$ for their respective $H$ labels. The single-cell law is the same at each slot. Write $\mu_p$ for the conditional distribution of $X$ given $D=p$. We use ordinary regular conditional laws on countably generated standard Borel spaces. The following properties are in the limiting experiment.

1. Given $H_A,H_D$, the complete cell labels of the two crosses are independent, with their respective **single-cell** conditional laws given $H_A,H_D$ individually. Indeed the expectation of any determining test at the other endpoint conditional on $Z_A$ is its $K$ label at $A$, hence is $H_A$ measurable. This follows by testing the defining finite identity against continuous cylinders and passing to the limit. The same holds with the ends reversed by symmetry. Thus one may first condition any first-end test on $H_A$ in the joint expectation against a second-end test, and then do the same at the second end. This gives the asserted disintegration, including when further testing both $H$ labels.
2. Given $H_A$ with deterministic tags $(p,q)$, the row and column vertex labels $X(x),X(y)$ are independent of laws $\mu_p,\mu_q$. To see this, test one row residual of (ii) against a bounded column function and a product of the $K$ labels of (iii). It gives zero in the limit by [switch algebra (2)](switch-algebra.md), with the residual converging in the stated iterated sense. Raw labels and form differences in $H$ can be tested using finite products of separate deterministic tags. For a fixed extra row tag test $d$, take the residual of $ad$ instead of $a$, since for all late stages the conditional mean is multiplied by $d$. Finite linear combinations suffice. Thus one may replace the row test by its conditional mean on the deterministic tags and then do the same for the column test. This proves the assertion by approximation. The same applies to the second endpoint.
3. Given the two complete cross labels, the label $X(s)$ of the common pivot has law $\mu_{D(u)*D(y)}$. Indeed for the residual $U$ of any earlier pivot test, $U(L(u,y))$ has cut norm at most $\|T_U\|_{\rm op}$. Apply [pinned comparison (2),(8)](pinned-comparison.md) with arbitrary cross tests as in (i). The deterministic conditional mean passes to the limit on the known pivot tag. This proves the asserted conditional law. For a single cell, its three vertex labels are conditionally independent given their three deterministic tags, with the corresponding laws $\mu$. This last assertion also follows directly by applying the same operator bound to two vertex tests and using the independence of the first two vertices.

In particular the residual pivot label can be sampled **after** the two cross labels. This concerns the common pivot of the matched positions, not the two pivot vertices of the crosses.

## 4. Synchronizing the deterministic tags

Write $d(H)=(p,q)$ for the two deterministic tags of an endpoint. Let $\lambda$ be the joint law of $(H_A,H_D)$. We require a new coupling with $d(H_A)=d(H_D)$, both original marginals, and a positive probability of two hits on **every** common positive-measure set of $H$ labels. We must also preserve any almost-sure inequality in the rectangle experiment that is specified by the four slot labels. We give the construction and specify the sense of preservation below.

For increasing finite lists of raw tags and basis digits exhausting $D$, condition the limiting rectangle law on agreement of the two deterministic tag pairs on these lists. These are positive-probability events for each fixed list. For a finite projection of order $t$, the event is exactly that $x,u$ have the same projected value, and has probability $1/t$. All four slot marginals remain unchanged, since the free row at the other matched position, or at the other cross, is uniform given each fixed slot. To check for $B'$, fix $u,y$ and draw $x$ uniformly. For $C$ use the interchanged ordering, and for $A,D_{\rm cell}$ use their uniform switch transitions. These facts hold on each sufficiently late finite product and hence in the limit. The event is measurable in the two $H$ labels, so the three disintegrations in §3 continue to apply with only the coupling of $H$ changed.

There is a useful exact description for each fixed conditioning list. Write $a$ for the long row digits of $x$ and $a'$ for those of $u$ (the **whole** countable lists). All long column digits can be recovered by subtracting invariant differences in $H_0$. These differences agree across the transition, since $\psi(R_s y)-\psi(R_s x)=\psi(x)-\psi(y)$. By [switch algebra §7](switch-algebra.md), $(a,a')$ are independent product-uniform lists independent of $(H_{0,A},H_{0,D})$. This is an assertion on each finite sublist, hence on the countable lists. Raw coordinates in $H_0$ cause no difficulty since each test there uses finitely many of them before approximation. Thus the conditioning is just raw agreement in the $H_0$ pair law, and, independently, agreement of the indicated digits of $a,a'$.

Let $\lambda_j$ be the conditioned $H$ coupling. For every measurable $S$ in the single-end $H$ space of mass $\alpha$ we have
$$
                          \lambda_j(S\times S)\ge\alpha^{2b}.       \tag{3}
$$
First the raw-agreement coupling of $H_0$ has this property by [switch algebra (7)](switch-algebra.md). For continuous tests $0\le h\le1$ of finite labels, the corresponding functional bound $\mathbb E h(A)h(D_{\rm cell})\ge(\mathbb E h)^{2b}$ follows in the finite models from the bit inequality there, since $h^{1/b}\ge h$. Pass to the limit at fixed raw agreement and approximate indicators in $L^1$ using the unchanged marginals. Now fix the common long digits in the conditioning list and integrate the remaining independent digits at each end. This gives the same $[0,1]$ function of $H_0$ at the two ends. Apply the functional bound and then Jensen over the common digits. This proves (3) without any dependence on the number of long digits imposed.

Pass to a subsequence of couplings on the compact countable product spaces. The limiting coupling $\lambda_*$ has the same marginals, is supported on equal deterministic tag pairs, and still satisfies (3). Indeed for every bounded measurable single-end test, approximation by continuous tests in the common marginal $L^1$ is uniform over all these couplings for integrals of products. This gives convergence on measurable rectangles.

Use the same conditional laws from §3 to extend $\lambda_*$ to the pair of complete endpoint labels and the common pivot label. This extension is the distributional limit of those labels under the finite conditionings. For products of two endpoint tests, integrate their conditional means as just explained. With an additional pivot test, its conditional mean is a measurable function of $D(u)*D(y)$. Approximate that function in the **unchanged uniform pivot tag marginal** by a function on finitely many digits. The latter is a finite sum of separated tests of the endpoint tags, so convergence follows. The tag in the new coupling is uniform as well, by finite projections or because the common $(p,q)$ is a uniform independent pair. This proves the claimed convergence.

In particular, for each matched position the triple of vertex labels still has its original single-cell law. This follows by cylinder tests, since the matched label triples are assembled from the two endpoint lists and the common pivot. An expression which is a bounded measurable function of one such triple can thus be approximated in $L^1$ by cylinder tests uniformly throughout. The same holds for finitely many such expressions and the two endpoint patterns, including the positive part of their bounded sums by the Lipschitz bound. These are the only almost-sure inequalities transported below. Arbitrary joint null sets need not be preserved by weak convergence.

## 5. The diagonal implication for actual patterns

Use one oriented plane pair $i,j$ and crosses $k,l$ as in plane profiles (1). Before the synchronizations, almost surely
$$
      m_k(A)=m_l(D_{\rm cell})
               \quad\Longrightarrow\quad p_i(B')+p_j(C)\le1 .     \tag{4}
$$
Indeed $F_i(B')+F_j(C)-1\le F_i(B')F_j(C)$. On the equality event the right side has vanishing expectation by $e_{ij}\to0$. Multiply by nonnegative tests of the two complete endpoint labels and the pivot label and use (2) separately on the linear terms. Products of such tests give the measure inequality on their joint space. All terms left are measurable there, proving (4). It persists under each conditioning of §4, and in the extension of $\lambda_*$ by the positive-part argument at the end of that section.

We deduce a **single-cell** implication in the original limit:
$$
         p_i+p_j>1
                 \quad\Longrightarrow\quad m_k\ne m_l
                                     \quad\text{almost surely}.    \tag{5}
$$
Here both probabilities are evaluated at the same vertex triple, and both bits at that same cell. The next argument explains why merely taking a limit of matching finite classes would not suffice.

Write $h=H_A$ and $d(h)=(p,q)$. For a fixed nine-bit pattern $m^0$ with $m^0_k=m^0_l$, let
$$
     r_h(\alpha,\beta)
        =\Pr(m=m^0\mid H=h,\,X(x)=\alpha,\,X(y)=\beta).
$$
By §3 its domain for almost every $h$ has measure $\mu_p\otimes\mu_q$. Let $B(\alpha,\beta,\gamma)$ indicate $p_i+p_j>1$, using the ordered vertex triple at this pivot. If (5) fails for this pattern, then
$$
     \int r_h(\alpha,\beta) B(\alpha,\beta,\gamma)\,
                  d\mu_p(\alpha)d\mu_q(\beta)d\mu_{p*q}(\gamma)>0    \tag{6}
$$
on a set of $h$ of positive measure. To justify this point, the original cell's own pivot may be correlated with its pattern and with $h$. However, the conditional probability of $B$ given just its first two labels is the integral over $\mu_{p*q}$ by the single-cell assertion in §3. Almost every original occurrence of $B$ has this conditional probability strictly positive. Weight this positive function of the two labels by the original pattern indicator and then condition on $h$ and the two labels. This proves (6) without asserting conditional independence of the pattern and its own pivot.

Use independent $\alpha,\alpha'$ of law $\mu_p$, independent $\beta,\beta'$ of law $\mu_q$ and an independent $\gamma$ of law $\mu_{p*q}$. For two $H$ values $h,h'$ with the same $d$, put
$$
  J(h,h')=\mathbb E\big[
      r_h(\alpha,\beta)r_{h'}(\alpha',\beta')
               B(\alpha',\beta,\gamma) B(\alpha,\beta',\gamma)\big].
$$
For each $h$ satisfying (6), $J(h,h)>0$. For a positive measure of $\gamma$ there is positive mass of pairs with $r_h>0$ and $B=1$. At fixed such $\gamma$ the four-corner product of the function $r_h B$ has positive mean by two applications of Cauchy, and is bounded above by the integrand for $J(h,h)$.

One detail matters for (4). Having $p_i+p_j>1$ at **each** of two different crossed label triples need not imply $p_i(B')+p_j(C)>1$ in the specified order. We may and do refine $B$ in this argument to
$$
                    B=1_{\{p_i>t,\ p_j>1-t\}}
$$
for a single rational $0<t<1$ witnessing a positive failure set. These countably many sets cover the original event. Equations (6) and the four-corner argument use this refined $B$ throughout.

Take a positive measure set of $h$ with $J(h,h)>c>0$. There is a further positive measure subset $S$ on which the functions $r_h$ are within $c/4$ in their respective $L^1(\mu_p\otimes\mu_q)$ of **one common** simple function of the two vertex labels. This follows by a countable dense family of rational cylinder functions, dense for every such measure. When $h,h'\in S$ have equal $d$, it follows that $J(h,h')>c/2$. By (3) the new coupling assigns positive mass to such pairs. Given them, the endpoint patterns are sampled independently with the conditional laws in §3 and the new pivot label is independent with the stated law. Thus with positive probability both patterns equal $m^0$ and the two matched label triples satisfy the refined $B$. This contradicts (4) and proves (5).

## 6. Completion

Apply (5) separately in the three conventions for all 27 pairs. The single-cell vertex labels and pattern are identical objects in these statements. Conditional on the three vertex labels, if $p_i+p_j>1$ then $p_k+p_l=1$, and the two crossed bits differ for every pattern of positive conditional probability. Take any one such pattern simultaneously for all implications. With $a_i=2p_i-1$ this gives
$$
       \sum_i a_i\le-\max_i |a_i|
$$
by [plane profiles (7)–(9)](plane-profiles.md), taking the tolerance to zero. In fact for the nonpositive sum and its equality case there is a direct argument. For two of the unused-direction classes, pick a point in the third class whose two companions have equal bits. Collinear completion at the chosen point pairs the first two classes bijectively and all three paired sums must be nonpositive. Add over the three choices of classes. In equality all three lists of values must be negatives of each other as multisets, hence each is $\{-t,0,t\}$ for one $t\ge0$. If $t>0$, the positive point of one class paired with either nonnegative point of the second forces two distinct crossed pairs of sum zero in the third, impossible. Since the expected sum is nonnegative, every $p_i=1/2$ almost surely.

Now all complementary errors also tend to zero in the **original** experiments. Their differences from the initial errors are the means of $(F_i(B')+F_j(C)-1)$ times the equality event in (4), up to a common sign. Apply (2), obtaining zero. The ten-slot palette argument of [plane profiles §4](plane-profiles.md) contradicts simultaneous vanishing of the original and complementary errors. Its product law samples one matched cell and its three partners, one in each convention, together with the six crosses. The common pattern event has uniformly positive probability by [dense fillings §§1–4](dense-fillings.md). Such a pattern and its complement cannot both have at most three marks by [ternary gap §4](ternary-gap.md). This proves (1) by contradiction.

**Audit priorities.** Check the conditional collision estimate and the ball restriction of switch algebra §§4–5, simultaneous label selection and both iterated limits in §2 here, independence of the long row characters from both ends of $H_0$ in §4, and the difference between the fresh pivot and the original pivot in (6). None of these steps follows just from ordinary weak regularity. The sign test in plane profiles §3 now has a direct proof, with enumeration only as a check. The separate binary comparison, quotient and palette inputs retain their original dependencies.


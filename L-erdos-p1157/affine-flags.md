# Four edges on affine pieces without a slope rate

[PROOF, provisional, for independent audit] This uses the earlier tagged-phase argument with a variable group of visible characters. The intermediate power-scale result [polynomial slopes](polynomial-slopes.md) is used twice. The dependence in the opposite direction is absent.

## 1. Statement

Let $n=q^d\to\infty$ with $q$ a prime power and $d\ge1$. Suppose that in one common pair of input coordinates on $V=\mathbb F_q^d$ at least $\delta n$ letters of a partial Latin table each agree with respective scalar affine maps
$$
                         x\mapsto a_s x+b_s,\qquad a_s\ne0
$$
on at least $\delta n$ actual rows, for fixed $\delta>0$. Then on these pieces alone there are $\Omega_\delta(n^3)$ ordered nontrivial boxes on at most seven vertices. If the largest slope probability on these letters is $o(1)$ there are $\Omega_\delta(n^3)$ on exactly seven vertices.

Thin to distinct maps, at cost at most $1/\delta$ in the number of letters since their actual cells are disjoint. If a slope has positive mass on a subsequence, its marks alone give the at-most assertion by [abelian steps §1](abelian-steps.md) after scaling. Otherwise $q\to\infty$. For distinct rows the diagonal letters can coincide only at opposite slopes, so only $o(n^3)$ intercalates can occur by the ordered-pair count of [affine lines §2](affine-lines.md). Thus it suffices to contradict a sequence of diffuse largest atoms with $o(n^3)$ boxes. All subsequent notation refers to the thinned pieces. The difference between the two conclusions matters in characteristic two.

## 2. A diagonal test with all biadditive forms

Write $F$ for the occupancy of the thinned pieces, $H_s$ for the full affine maps, and $m\gg n$ for their number. Sample a uniform letter among these $m$, and two independent uniform rows $x,X$, setting $y=H_s X$, $Y=H_s x$. Give the pair weight one if both $(x,Y,s),(X,y,s)$ are marked, zero otherwise. Call this subprobability $\nu_2$. Each position marginal on the cell grid is dominated by $n/m$ times uniform by the Latin property. We use $1,2,3,4$ for $(x,y),(x,Y),(X,y),(X,Y)$ respectively.

For real unit-bounded arrays $f,g$ put
$$
   \Delta_*(f)=\sup_{B,U,V_0}
       |\mathbb E_{x,y} f(x,y)e(B(x,y))U(x)V_0(y)| ,
$$
using independent uniform $x,y$, all biadditive forms to the circle and all complex unit-bounded one-variable tests. Along the contrary sequence and all subsequences,
$$
            \Delta_*(f)\to0\quad\Longrightarrow\quad
                      \int f_1 g_4\,d\nu_2=o(1).                   \tag{1}
$$

Indeed by [frequency rectangles](frequency-rectangles.md), the rectangle operator $W$ has vanishing norm off the starting-point constants, since otherwise the power-scale count applies on a further subsequence. On constants it acts on the two differences by $W_0$ as in [scalar extensions §5](scalar-extensions.md). A failure of $\|W_0 K_f\|_2=o(1)$ gives (4) of [two dilates](two-dilates.md) with the independent slope ratio law, whose maximum atom tends to zero. Sections 1–4 there give an **additive** graph $L$ with $\mathbb E_u c_f(u,Lu)\gg1$. The identity
$$
           \mathbb E_u c_f(u,Lu)= b\big(f(x,y)\chi((Lx)^{\mathsf T}y)\big)
                                      \le \Delta_*(f)
$$
uses only additivity. Here $b$ is the normalized box fourth power with alternating conjugations, $\chi$ is the additive character used to identify the dual, and for real $f$ the coefficients are even. This is a contradiction. Consequently the pairing of the rectangle products of $f,g$ against $W$ tends to zero. It is the average box fourth power of $f(x,y)g(H_s^{-1}y,H_s x)$. The two marks are a row mask and a column mask at fixed $s$, so two Cauchy inequalities and Hölder give (1).

## 3. Recording phases

Pass to a further subsequence of fixed characteristic or characteristic tending to infinity. As in [tagged phases §2](tagged-phases.md), record countably many row and column bits and a countable list of biadditive forms. We specify the modifications.

In fixed characteristic $p$, in each finite extension keep an independent basis modulo forms of bounded rank parameter, where the parameter is the image size of [matching ranks](matching-ranks.md). Stabilize all finite combinations by subsequence so each has bounded parameter or parameter tending to infinity. An old independent list can be extended to a basis. For every omitted combination of bounded parameter, its phase is determined by boundedly many new vertex bits by factoring its matrix over the prime field. Thus no predictor energy is lost. For characteristic tending to infinity stabilize all integral combinations, either zero eventually or nonzero eventually, by a diagonal subsequence. Every nonzero form has rank parameter at least the characteristic in that case. No basis choice is needed then.

For precision, starting at each finite stage choose along further subsequences finite extensions approaching within $1/l$ of the supremum of the limiting squared conditional predictor norm over further finite extensions, where $l$ is the stage. Preserve old joint limits. These suprema are nonincreasing and the chosen energies increase to the same limit. At the diagonal limit no finite additional bits or forms can raise the conditional energy, also along subsequences, since they could have been added to any sufficiently late finite stage. The reductions in the preceding paragraph preserve the full finite information by adding the necessary bits.

Let $\Gamma$ be the countable character group of the recorded phases, using the vector space of finite combinations in fixed characteristic and the quotient by eventual zero relations in growing characteristic. Use one fixed representative $B_\gamma$ for each $\gamma$, giving eventual compatibility with any fixed finite addition. Every nonzero member has diverging rank parameter. Denote the compact dual by $K_0$, the limiting row and column data by $x_*,y_*$ with laws $\alpha,\beta$, and the phase point by $t$. Under independent uniform inputs their joint law is $\alpha\times\beta\times\sigma$, $\sigma$ Haar on $K_0$, by the rank cut estimate for every nonzero character. Put
$$
                    p(x_*,y_*,t)=\mathbb E[F\mid x_*,y_*,t]
$$
in the limit. Take continuous $[0,1]$ cylinder approximations to $p$, realized as tests on the ambient product of bits and circles, and use them sufficiently slowly on the finite boards to obtain $P_n$. Then $\Delta_*(F-P_n)=o(1)$. Otherwise append a witnessing form and finitely many bits discretizing the two witnessing test functions. In a further joint limit this gives positive correlation of $F-p$ with the enlarged data, contradicting maximality. For slow realizations choose them to converge in mean distance to each fixed approximant up to its limiting distance to $p$, so this step remains valid for any further data.

By (1) on both sides and the assumed $o(n^3)$ count,
$$
                       \int P_{n,1}P_{n,4}\,d\nu_2=o(1).            \tag{2}
$$
In a weak limit retaining all four vertex and phase records, the integral is therefore zero with both predictors replaced by $p$. This follows by first using fixed continuous approximations and the bounded marginal densities. Row coincidences cost $O(1/n)$.

## 4. The visible quotient of each letter type

Use the type $\omega$ in [matching ranks §3](matching-ranks.md), recording on the letter all ratios there and the rank parameters for all ordered pairs of forms in the crossed comparison. The type is taken in a countable product of compact spaces. For each type write $L=L_\omega$, $H=H_\omega$ and let $J:H\to H$ be the involutive automorphism specified by
$$
                      (-J\eta,\eta)\in\Lambda_\omega .
$$
The groups and this map are defined almost surely. Record on a single edge its row and column data and phase point. With one uniform row on a uniform letter, let $\mu$ be the limiting law before the mark, and $\nu$ after imposing the mark. Then $\nu\le\mu$ and on dropping the type its $(x_*,y_*,t)$ marginal is
$$
                 \lim(n/m)\,p(x_*,y_*,t)\,d\alpha\,d\beta\,d\sigma.
$$
This uses distinct actual cells. Take a subsequence where $m/n$ converges. By the two rank estimates in that note, $\mu$ has the conditional Haar law above $L$ and $H\cap L=0$ almost surely. Apply [rank flags (1)](rank-flags.md) with $z=(x_*,y_*)$, rescaling $\nu$ by $\lim(m/n)$. Thus for almost every marked record
$$
                           p_H(x_*,y_*,t_H)>0.                   \tag{3}
$$
Also the marked marginal on $(x_*,y_*,\omega,t_H)$ is dominated by its unmarked counterpart, under which $t_H$ is Haar given $x_*,y_*,\omega$, because $H\cap L=0$.

## 5. Conditional distribution at the two crossed positions

For each pair $\gamma,\eta$ the sum of the crossed phases is
$$
 B_\gamma(x,a_s X)+B_\eta(X,a_s x)+B_\gamma(x,b_s)+B_\eta(X,b_s).    \tag{4}
$$
Add to the single-edge record the two linear tags for each pair, evaluated on that row. When the rank parameter of the mixed term is bounded, record factors of a decomposition into boundedly many products of one-coordinate functions over the prime field. Concretely, in fixed characteristic store both lists of coordinates of the two linear factors on each row, padding by zeros after the matrix rank. The limiting finite rank is read from the type. In growing characteristic a bounded parameter forces a zero mixed term. One may always store the linear tags in the circle. These data are countable, and on every fixed finite-rank stratum the right side is a continuous function of finitely many tags of the two records. In the limit it defines the character value at every pair in $\Lambda_\omega$.

Conditional on the letter type and the two marked records, the law of $(t_1,t_4)$ is Haar on the coset specified by (4) for all members of $\Lambda_\omega$. To verify this retain also the empirical marked subprobability $\eta_s^0$ of records of a uniform row on each letter. In the paired law, conditional on this measure and the type the two records are sampled with product mass $\eta_s^0\otimes\eta_s^0$, in the sense of a mixture of these unnormalized products. This passes to the limit by continuity. For a character pair of infinite limiting rank parameter, test (4) in exponential form against any two bounded continuous functions of the individual records. At fixed letter the tests, marks and linear tags separate in $x,X$. The mixed rank bound gives error at most $D^{-1/2}$ on the letter set with parameter exceeding $D$, uniformly against bounded letter tests, including tests of the empirical measure. Pass to the limit then let $D$ grow. Thus the conditional coefficient is zero there. At finite limiting parameter it is the deterministic value above, by working on each finite stratum. Products of such tests determine the conditional law. The countable Fourier identities give the claimed coset description.

On the quotient dual to $H$ the resulting transformation is
$$
                   t_{4,H}=S t_{1,H}+d(e,e'),                    \tag{5}
$$
where $S$ is dual to $J$ and $d(e,e')$ is the tag value from (4) for $(-J\eta,\eta)$, with $e,e'$ the two records. The first visible argument is Haar, and conditional on that argument both remaining fibres are independent Haar. Indeed these statements have precisely the Fourier coefficients just computed. For almost every single marked record $e$ of phase $z$ on the quotient,
$$
                            S z+d(e,e)=z.                         \tag{6}
$$
This follows by testing (4) on the same row twice on each finite-rank stratum, an exact identity prior to the limit. It does not use a positive mass of equal rows in the paired law. The coordinates $d(e,e)$ belong to the quotient by (6), and $d(e,e')$ does so for paired records by (5).

## 6. Positive contribution

Disintegrate the empirical-measure mixture by type. Fix almost any type with positive conditional marked mass. In what follows the quotient and $S$ are fixed. The row and column marginals of almost every limiting empirical subprobability are dominated by $\alpha,\beta$ separately, by the matching property before passing to the limit. On each matched record the phase positivity (3) and the fibre absolute continuity in §4 hold. The conditional integral from (2) is the paired-record average of
$$
       \int p_H(x_*,y'_*,u)\,
              p_H(x'_*,y_*,S u+d(e,e'))\,du,                      \tag{7}
$$
with normalized Haar measure on the quotient. Use the actual coset integrals as versions of $p_H$.

We detail the localization, following [tagged phases §5](tagged-phases.md). Enumerate the quotient characters in finite increasing $J$-stable lists exhausting $H$. Centred open cylinders of equal circle radius in such a list are invariant under the linear involution when centred at zero. Averaging over the translates of shrinking such cylinders converges to the identity in $L^1$ on Haar measure, by continuity on continuous functions and contraction. For the indicators of $p_H>\epsilon$ at rational $\epsilon>0$, choose a subsequence converging almost everywhere for the vertex-pair law of these marked records times Haar. Thus by (3) and the conditional absolute continuity, almost every marked record has a cylinder at its phase centre where the corresponding section exceeds some $\epsilon>0$ on more than $9/10$ of the cylinder. Radii can be taken to avoid boundary mass by countable exclusion before taking the subsequence. The trivial quotient is allowed.

Choose one fixed outer cylinder $D$ and smaller concentric cylinder $D^-$ of mass $>4|D|/5$, where $|\cdot|$ denotes Haar measure. Require the vertex pair to belong to
$$
        A=\{(x_*,y_*):|\{u\in D:p_H(x_*,y_*,u)>\epsilon\}|>4|D|/5\}.
$$
Require also the phase centre of the matched record to be within one eighth of the radius gap of the fixed centre on the chosen coordinates. These requirements retain positive conditional mass for some choice. Indeed approximate the previous good centres by a countable dense set and perturb the radii using the boundary condition. By (6), after restricting the finite tags of the records to one sufficiently small common cell of positive mass, (5) sends $D^-$ inside $D$ whenever both records are retained, up to paired null sets. This uses continuity of (4) at the fixed type. No common choice across types is necessary.

For the last localization we use domination of the conditional matched vertex-pair subprobability by $\alpha\times\beta$ at almost every type. Domination of the two separate vertex marginals alone would not justify this step. The required joint domination follows from the next unmarked estimate. For any bounded row and column tests, the unmarked average of their product with any bounded letter weights differs from the product of the uniform vertex means times the mean weight by $o(1)$. To see this on mean-zero tests take the single-action Fourier block with indices $w,z\ne0$ and frequencies on a single dual line. Up to inversion of indices its entries are (1) of [frequency rectangles](frequency-rectangles.md) with one frequency zero and with the weights inside the letter sum. Equivalently this is the single-move operator on functions of one vertex, since the averaging sends a function of $y$ to one of $H_s x$. Its nonconstant norm is $o(1)$ by that proof. All estimates (1)–(3) there hold in modulus with weights at most one. For the fourth moment of §3 there, multiply the aligned intercept sum by the letter weights before applying Hölder, still valid since the intercepts are distinct. A failure again gives a forbidden polynomial piece. Thus conditional on the type the unmarked vertex law is $\alpha\times\beta$, by testing a countable generating class. The conditional matched law is dominated by it.

For clarity let the retained single-edge event just constructed have conditional mass $b>0$. Partition rows into finitely many parts so the conditional expectation of $1_A$ given the part and the column has $L^1(\alpha\times\beta)$ error below $\epsilon' b/4$, with $\epsilon'=b/32$. Retain only edges where the relative measure of $A$ in this row part at this column exceeds $1-\epsilon'$. At most $b/4$ is lost. Some part of measure $v>0$ retains mass $g\ge bv/2$. Its paired mass is at least $g^2$ by Jensen over empirical measures. The cost of failing either crossed test of $A$ is at most $2\epsilon'vg$ by domination of each empirical row marginal. On the remaining positive mass the integrand in (7) exceeds $\epsilon^2$ on a set of measure at least $|D^-|-2|D|/5>0$, since the map in (5) preserves Haar measure. Everywhere else (7) is nonnegative.

The types with positive conditional marked mass have positive probability. Hence the full integral is positive, contrary to (2). This proves §1. The proof does not give an effective value for the supersaturation constant.

## 7. A chart test and its limitation

In the notation of [slope histograms §1](slope-histograms.md), positive total triple mass alone now suffices for $\Omega(n^3)$ boxes on at most seven vertices. In fact this is equivalent to positive normalized best scalar affine agreement in the chart. The forward selection is the greedy matching of that note. Conversely if a choice of one map per letter has $\gg n^2$ total agreement then $\gg n$ of them have $\gg n$ agreeing rows, giving the triple mass. No atom hypothesis is needed here. Positive weighted triple mass with largest weighted atom tending to zero gives the exact-seven conclusion. These deductions also apply after any permutation of the three parts.

Thus a subcubic sequence including intercalates has vanishing best total scalar affine agreement divided by $n^2$, even optimizing charts and orientations. The example of [slope histograms §§4–5](slope-histograms.md) shows that the chart hypothesis does not follow from density. The general four-edge problem remains open in these notes.

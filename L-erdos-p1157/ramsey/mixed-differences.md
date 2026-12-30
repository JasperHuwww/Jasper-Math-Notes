# Full and restricted differences at coprime exponents

[PROOF mod LIT, provisional hand proof. Independent review requested.] This addresses the mixed directions left in [mixed pivots §7](mixed-pivots.md). Use [phase descent](../phase-descent.md) for ordinary inversion on a bounded group above the degree, [Milićević, Theorem 3](https://arxiv.org/pdf/1902.09830#page=2) for the partition rank theorem, and the abelian counting consequence of removal in [central sampling (3)](../central-sampling.md). The projected phase input for the first is [Candela, González-Sánchez and Szegedy, Theorem 1.12](https://arxiv.org/pdf/2311.13899#page=5).

## 1. Statement

Let $T,P$ be finite abelian groups killed by fixed coprime integers $N,M$, respectively. Take $a,b\ge1$ fixed and $k=a+b-1$. Suppose every prime of $M$ exceeds $k$. On $T\times P$ take the box norm with $a$ independent full increments and $b$ independent increments restricted to $\{0\}\times P$, with the usual conjugations and $2^{a+b}$-th root. If a complex unit-bounded $f$ has this norm at least $\delta>0$, then
$$
     \left|\mathbb E_{t,z} f(t,z)e(Q(z)+R_t(z))\right|
                           \ge c(N,M,a,b,\delta)>0 .                 \tag{1}
$$
Here $Q$ is a circle polynomial on $P$ of difference degree at most $k$. The $R_t$ are arbitrary polynomials on $P$ of degree at most $b-1$, with **no** condition on their dependence on $t$. All such phases have alternating product one and form a translation-invariant multiplicative group. The result gives bounded-complexity approximation in this mixed norm by sums of the same phases, uniformly in the orders of the groups. There is no restriction on the prime divisors of $N$ besides coprimality.

For $a=3,b=1$ the only private factor is a unary of $t$, and the common phase is cubic. At $a=3,b=2$ one needs private characters as well as a common quartic. In particular with distinct characters $\gamma_t$ of $P$ the function $\gamma_t(z)$ has norm one for $b=2$ but correlation at most $|T|^{-1/2}$ with any product of bounded separate functions by Parseval. This is the obstruction of mixed pivots §7.

## 2. A metric form of the coprime argument

Let $E$ be an $\mathbb F_p$-space with a translation-invariant metric given by a subadditive size $|x|$, unchanged under nonzero scalar multiplication. Assume $p\nmid N$. Suppose $\alpha:S\to E$ on a subset of $T$ has
$$
                 |\Delta_{h_1}\cdots\Delta_{h_q}\alpha(t)|\le R      \tag{2}
$$
on a positive fraction of all uniform $q$-cubes in $T$, requiring all vertices in $S$. For fixed $q$ the image of a positive fraction of $T$ in $S$ lies in one ball of bounded radius. The bounds depend only on $N,q,R$ and the fraction, with no bound on the ball's cardinality. The case $q=1$ follows by fixing one endpoint.

For $q=2$ fix a root $t_0$ retaining a positive fraction of pairs of increments. Put $x=h_1$, $y=-h_2$. We have
$$
                      |P_x+Q_y-H_{x-y}|\le R
$$
on a dense subset of $T^2$, with $P_x=\alpha(t_0+x)$, $Q_y=\alpha(t_0-y)-\alpha(t_0)$ and $H_d=\alpha(t_0+d)$. Apply abelian counting to all $(x+iu,y+ju)$ for $0\le i,j<N$. On any resulting grid, comparison at $(x+(i+1)u,y+u)$ and $(x+iu,y)$ shows the row increment is within $2R$ of $Q_y-Q_{y+u}$ for every $i$. Summing gives $|N(Q_y-Q_{y+u})|\le 2NR$, hence $|Q_y-Q_{y+u}|\le2NR$. Thus $|H_{x-y+u}-H_{x-y}|\le(2N+4)R$. Both indices are supported and are independent uniform before selection. Freeze one of them.

For $q>2$ a positive fraction of steps $h$ give the induction hypothesis for $\Delta_h\alpha$ on $S\cap(S-h)$, with uniform positive bounds. Two independent starts in the resulting ball give a bounded second difference of $\alpha$ with all four vertices supported. Use the case $q=2$. In particular this applies to partition rank for order $d\ge2$ tensors and to the discrete size $1_{\{x\ne0\}}$ at order one with $R=0$.

## 3. Slice approximation on a free cover

First take each primary part of $P$ free over $\mathbb Z/p^l$, where $p^l\parallel M$. Norms, products and errors below use the original mixed directions. As in [coprime box §2](coprime-box.md), approximation with bounded total absolute coefficient in the norm implies (1) by expansion at all corners except the root and freezing the increments. The mixed Cauchy–Schwarz argument applies to arbitrary subgroups by averaging the two opposite faces along independent translates within the given subgroup. Conditional on the $T$ cube, the inner $P$ cube is an ordinary $(k+1)$-cube. Thus the maximum slice error in $U^{k+1}(P)$ bounds the global error in the mixed norm.

Apply the ordinary inverse in phase descent separately to each $P$ slice, obtaining approximations in $U^{k+1}$ by boundedly many polynomial phases of degree at most $k$. For example refine by the value of one detecting polynomial at each failed residual check and take conditional means. Constants can be normalized out, leaving phases with value order dividing $M$ by polarization since $k!$ is a unit. Exact value tests have absolute Fourier cost one. Pad the lists and keep scalar coefficients as arbitrary weights of modulus at most one depending on $t$. We must approximate individual terms
$$
                         d(t)e\Big(\sum_p Q_{p,t}(z_p)\Big)           \tag{3}
$$
with all polynomials private. On each primary group they are ordinary polynomials modulo $p^l$ divided by $p^l$ up to constants. Constants and scalar weights are allowed since any unit-disc function of $t$ is an average of two unimodular functions. Only degrees $d\ge b$ require synchronization.

## 4. Synchronizing the highest remaining degree

Work at one prime at a time. Previously extracted global phases can be removed by isometry. Write the current degree-$d$ part at this prime as $P_t/p^s$, with $P_t$ homogeneous modulo $p^s$, $s\le l$. The lower degrees can retain precision $p^l$. Suppose (3) on the current support has mixed norm above a fixed error tolerance. For a positive fraction of outer $T$ cubes all their vertices are supported and the alternating phase at this prime in the inner variables has bias bounded below in modulus. Indeed condition on the outer cube, use independence across primary groups and bound every other factor by one. The inner variables at this prime are the start $z$ and the $a+b$ increments $h_i$, all uniform and independent.

Let $T_t$ be the $d$th derivative of the reduction of $P_t$ modulo $p$, an order-$d$ multilinear form over the field. The reduced order-$d$ tensor of the alternating polynomial on all inner variables has bounded partition rank. Here are the details. Average the phase over translations of the inner variables by $p^{s-1}y$ and apply Cauchy to bound below the averaged first derivative bias by the square of the original bias. For $d\ge2$, apply $|\mathbb E g|\le \|g\|_{U^{d-1}}$ at each translation, followed by the power mean inequality. The $d$th derivative kills every lower degree, and insertion of $p^{s-1}y$ in the first slot reduces the rest exactly to the tensor bias over the field. Thus bias $\epsilon$ gives tensor bias at least $\epsilon^{2^d}$. Apply Milićević's theorem. For $d=1$ the whole linear character is constant by orthogonality and the reduced form is zero.

In this tensor choose $d$ argument maps corresponding to **all $b$ restricted increments and any $d-b$ full increments**. For a chosen coordinate $i$ change the start by $v$ and increment $i$ by $-v$. This changes only the vertices with bit $i$ zero, and changes their arguments by $v$. Pull back the multilinear form with one such map per slot. Each partition-rank term remains a product across its original partition. The surviving tensor is therefore, up to sign,
$$
            \Delta_{t_1}\cdots\Delta_{t_{a+b-d}}T_t ,                \tag{4}
$$
where the increments are the remaining **full** outer increments. Omitting any of the restricted coordinates here could make the pullback identically zero for a purely formal reason. Since $d\le k$, the number of differences in (4) is at least one. Forgetting the unused outer variables retains a positive fraction of successful cubes supported on the current set.

Apply §2 to (4). On a positive fraction of the full denominator, $T_t$ differs by bounded partition rank from one fixed tensor, which may be chosen at a retained index by doubling the bound. Pull out the corresponding fixed homogeneous polynomial phase at this prime and precision. On this piece the reduced homogeneous residual is a sum of boundedly many products of positive lower degrees by evaluation on the diagonal and division by $d!$. This is an identity of coefficients over the field since $d<p$. Lift each factor coefficientwise to $\mathbb Z/p^s$. After removing the resulting products, the remaining homogeneous coefficients are divisible by $p$. As in [phase descent (6)](../phase-descent.md), Fourier expansion in the values of the bounded list of lifted factors gives boundedly many terms of lower degree, leaving precision $s-1$ for degree $d$. At $d=1$ there are no products since the residual reduction is identically zero.

Remove this whole piece and repeat on the complement while its mixed norm exceeds the tolerance. Each removal costs a bounded number of terms and removes a fixed positive fraction of the original denominator. For the resulting finite list continue at precision $s-1$, restarting at $l$ whenever the degree drops. Iterate down to degree $b-1$ and proceed to the next prime. Each stage can make its total error arbitrarily small before distributing the remaining tolerance over its bounded list. At termination all private terms have degree less than $b$. This proves the claimed approximation and (1) on the free cover.

## 5. Descent to arbitrary primary summands

Pull back $f$ under $T\times\widetilde P\to T\times P$, with $\widetilde P$ the free cover at each primary precision using one generator per cyclic summand. The mixed norm is preserved by uniformity. We have correlation on the cover with one common polynomial and private lower-degree polynomials. To descend the common part run [phase descent §§2–4](../phase-descent.md) at degrees $d\ge b$ only, on one primary group at a time. At each step the private factors at that prime have degree less than $d$. Absorb terms already defined on the quotient into the test function, which is still invariant under all translations in the kernel of that prime. Freeze $t$ and the other primary coordinates at a slice with at least the current correlation in modulus to obtain the bias inequality (3) there. The resulting order-$d$ tensor with one restricted input is independent of the frozen data since the private terms have vanished after $d$ differences. Thus its bounded partition-rank expansion works on the **whole** average. Choose a Fourier term by the triangle inequality on this whole average, not just the frozen slice. This lowers the current precision while keeping all remaining degrees below $d$ private if necessary. Equivalently keep every new lower-degree term in the common polynomial until the degree has dropped below $b$.

The outstanding private phases now have degree at most $b-1$. After including the descended common part, a positive fraction of $t$ give a fixed positive correlation on the free cover. For each such $t$ descend the private phase individually by the same quotient argument (at degree zero no descent is needed). Choose its constant so the slicewise correlation is nonnegative real. Make the other correlations nonnegative too by choosing constant phases there. This gives (1). The energy increment on the original group now gives mixed-norm approximation there, since each phase after removal of its private constant has value order dividing $M$. For the arbitrary constant depending on $t$, bin its phase to a fixed fine mesh during the energy step. Products of such tests still have the required form.

The assertion does not make the private characters at $b=2$ independent of $t$. To use it for the simultaneous four-position problem at three pivots one must still control their interactions in the presence of the matched positions.

## 6. Consequence for the six central forms

Let $Z=T\times P$, where $T$ has bounded ternary exponent and $P$ has bounded exponent coprime to six. At a fixed projected cell consider the three ordinary forms $u,v,u-v$ on $Z^2$ and $j=2$ or $3$ extra forms from
$$
                         u+v,\quad u-2v,\quad v-2u .
$$
Allow fixed translations of all arguments. In a product of bounded unaries on these forms times a joint phase quadratic on the ternary part and of degree at most $j+1$ on the other part, distinguishing a unary $g$ on an extra form bounds the absolute mean by the mixed norm of $g$ with $a=3,b=j-1$.

Indeed take one direction in each ordinary kernel, with a full $Z$ parameter. The target changes by a unit since each corresponding determinant is $\pm1$ or $\pm2$. For the other $j-1$ extra kernels take directions with parameters in $P$ only. The target changes by $\pm3$ on $P$, still a unit there. Each direction kills its assigned forms. The joint phase disappears after these $j+2$ differences, giving the assertion by Cauchy–Schwarz. This works also after collapsing all occurrences on a single other form to one bounded unary.

Thus each extra indicator in a bounded expansion of single-cell supports such as [horizontal incidences §2](../horizontal-incidences.md) can be replaced there, to arbitrary fixed accuracy, by a conditional mean in $[0,1]$ given boundedly many of the following readings on its **own** argument $(t,z)$.

* For two extra forms use colours of $t$ and fixed cubic readings of $z$.
* For three extra forms use colours of $t$, fixed quartic readings of $z$ and characters $\gamma_t(z)$ private to $t$.

All partitions can be private to the projected cell. Refine simultaneously for each list of colour atoms, using (1) on an offending residual divided by two. Absorb the bounded expansion length into the tolerance. The conditional means still form a partition of unity. In a telescoping comparison, earlier replacements are just bounded unaries on the same other forms. This proves a **single-cell** reduction even when the ordinary unaries depend jointly and arbitrarily on both primary components. It does not assert preservation of the graph edge count after such replacements.

## 7. Checks

[Checker](check_mixed_differences.py), seed 11571162. At primes five and seven in precisions one to three it tested 810 scalar tensor pullbacks by exact finite differences with a free lower-degree phase at full precision. Missing one prescribed restricted bit made all the wrong pullbacks vanish, losing 562 nonzero tests. All 15 kernel determinants passed. These checks cover algebra alone.

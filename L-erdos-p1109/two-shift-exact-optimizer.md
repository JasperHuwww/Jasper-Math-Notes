# An exact integer energy optimizer with a two-shift bias at one prime

Local proof draft, 2026-12-27. The independent collaboration thread supplied the construction, restriction argument and witness. The parameter below uses the [optimized Gaussian tail](sharp-slicing-gaussian-tail.md), which is necessary for the interval lower bound. This strengthens the obstruction of [the weighted example](two-shift-obstruction.md) by imposing exact maximization, including the full four-linear inequality of the optimizer. It does not impose near-saturation in the size problem or half occupancy at every prime.

> See [the simultaneous band model](two-shift-prime-band.md) for the corresponding obstruction at a positive proportion of logarithmic primes.

> Under the additional nested near-size hypothesis, [the full-pair theorem](two-full-shifts.md) now gives the starting residue law given both complete integer shifts at almost every active prime.

## 1. Statement

For primes $p\to\infty$ put $q=p^2$, $u=\log p$ and use the notation of [the local tail estimate](sharp-slicing-gaussian-tail.md). Set
$$
 \beta=\frac{c_*}{2u+K-P(u)-u^{-1/10}},\qquad
 r=\frac4{3-\beta},\qquad \alpha=1/r,\qquad
 r'=\frac4{1+\beta}.
$$
There are finite sets $A$ of positive integers for which $A\bmod q$ is disjoint from its negative and **every** nonnegative energy maximizer $f$ on $A$ with $\sum f^r=1$ has the following properties. Use the actual parallelogram law
$$
 \Pr(x,h,k)=
 \mathcal C^{-1}f(x)f(x+h)f(x+k)f(x+h+k),\qquad
 \mathcal C=\mathcal E_{\mathbb Z}(f).
$$
The vertex distribution modulo $q$ is asymptotically Gaussian in a unit affine ordering at width $q/(4\sqrt{\log u})$. The single-prime conclusions of [the full-shift theorem](full-shift-tv.md) apply, including asymptotic mean conditional uniformity modulo $p$ given $h$. Nevertheless
$$
 \boxed{ \liminf \mathbb E_{h,k}
 \mathrm{TV}\big(\mathcal L(x\bmod p\mid h,k),\mathrm{Unif}(\mathbb Z/p)\big)
 \ge \tfrac12(2/\pi)^4>0. }\tag{1}
$$
Here total variation is half the $\ell^1$ distance. We do not require or assert asymptotic independence of the full shifts for this example. The weighted construction in the earlier note gives that separate property.

## 2. A restriction estimate on an auxiliary prime field

Take a prime $R$ with $\log R\sim u^3$, for instance between $e^{u^3}$ and $2e^{u^3}$. On $V=\mathbb Z/R$ put $\chi(t)=\operatorname{sign}(\cos(2\pi t))$ on the circle and
$$
 S_b=\{y\in V:\chi(y^2/R)=b\},\qquad b\in\{1,-1\},\qquad
 \delta_b=|S_b|/R .
$$
The definition is independent of the integer representative. We first use probability measure on $V$ and Fourier coefficients $\widehat F(j)=\mathbb E_y F(y)e^{-2\pi i j y/R}$. We have
$$
 \delta_b=1/2+O(R^{-1/2}\log R),\qquad
 \max_{j\ne0}|\widehat {1_{S_b}}(j)|\ll R^{-1/2}\log R.
$$
Indeed expand the interval condition on the square in additive characters. Its normalized coefficients have $\ell^1$ sum $O(\log R)$ by the geometric series bound $O(1/\min(a,R-a))$ for $a\ne0$. At each nonzero quadratic coefficient the normalized Gauss sum has absolute value $R^{-1/2}$ by squaring and summing over differences.

For $F\ge0$ supported on $S_b$ and $\|F\|_{L^r(V)}=1$,
$$
 \sum_j|\widehat F(j)|^4\le\delta_b^{1+\beta}+o(u^{-10}). \tag{2}
$$
Moreover if the left side is $\delta_b^{1+\beta}+o(1)$ then
$$
 \|F-\delta_b^{-1/r}1_{S_b}\|_{L^r(V)}=o(1). \tag{3}
$$
To prove (2), keep the frequencies with $|\widehat F|\ge R^{-1/32}$. By Hausdorff–Young from probability measure to counting measure, $\|\widehat F\|_{r'}\le1$. This follows also by interpolation between the elementary $L^1$ bound and Parseval. The retained set has size at most $R^{1/8}$. The dropped fourth-power mass is at most $R^{-(4-r')/32}=o(u^{-10})$ since $\beta\asymp1/u$.

If the set is nonempty dualize the retained $\ell^4$ norm against a vector $a_j$ supported there with $\sum|a_j|^{4/3}=1$. Put $B(y)=\sum_j a_j e^{2\pi i j y/R}$, conjugating in the pairing as appropriate. Hölder gives
$$
 |\mathbb E F\overline B|\le
  \delta_b^{1/r'-1/4}\|1_{S_b} B\|_4,\qquad
 \mathbb E1_{S_b}|B|^4\le
 \delta_b\mathbb E|B|^4+O(R^{-3/8}\log R).
$$
The error follows by expanding the four factors, using $\|a\|_1^4\le R^{1/8}$. Also $\mathbb E|B|^4\le1$ by Hausdorff–Young, giving (2) since $4/r'=1+\beta$.

Near equality forces $\mathbb E|B|^4\to1$. For $\eta(j)=|a_j|^{4/3}$, its counting-measure energy at exponent $3/4$ tends to one by the triangle inequality and Young. Its largest atom is bounded below, since otherwise the [prime-field sharp bound](sharp-slicing-inverse.md) on support $\le R^{1/8}$ would give at most $\kappa+o(1)$. In fact the largest mass tends to one. On the additive equation the four products of the masses omitting one slot at a time are probabilities. The integral of their geometric mean tends to one. Hölder on the square-root affinity of any pair and the remaining factors forces every pair to have total variation $o(1)$. Compare the two products omitting the first and third slots, conditioning on the second and fourth. This gives
$$
 \mathbb E_{y,z\sim\eta}\mathrm{TV}(\eta,\tau_{y-z}\eta)=o(1).
$$
If the largest mass stayed bounded away from one, some nonzero shift would have vanishing translation error. Iterating it a sufficiently large fixed number of times would give disjoint atoms of total mass greater than one, as in [the prime quotient argument](optimizer-small-primes.md). This proves concentration on one frequency.

The contribution of all other dual coefficients is $o(1)$ by Hölder since their $\ell^{4/3}$ norm vanishes and $\|\widehat F\|_4\le1$. Therefore $\widehat F(0)\ge\max_j|\widehat F(j)|\ge\delta_b^{1/r'}-o(1)$ by nonnegativity. On $S_b$ with normalized measure the variable $U=\delta_b^{1/r}F$ has $\mathbb E U^r=1$ and $\mathbb E U\to1$. The nonnegative gap $U^r-1-r(U-1)$ tends to zero in mean. Outside $|U-1|<\epsilon$ it dominates $c_\epsilon |U-1|^r$ uniformly for $4/3\le r\le3/2$, by compactness and growth at infinity. This gives (3).

Returning to counting norm one multiplies the energy bound by $R^{3-4/r}=R^\beta$. Write $D=R^\beta 2^{-1-\beta}$. In counting norm the normalized masks are $m_b=|S_b|^{-1/r}1_{S_b}$. The mixed energy of any four normalized masks, even with different signs, is $D(1+o(u^{-10}))$. In probability normalization the zero frequency gives $\prod\delta_{b_i}^{1/r'}$ and the remaining sum is $O(R^{-1}\log^2 R)$ by two maximal nonzero coefficients and Parseval for the other two. Thus $D$ is the sharp value to this precision.

## 3. Encoding and the carry in the top coordinate

Set $j_0=\lfloor q/4\rfloor$, $I=[1,2j_0-1]\cap\mathbb Z$, $J=[0,R-1]\cap\mathbb Z$. Fix signs $b(j)$ on $\mathbb Z/p$ to be specified later. Use the set
$$
 A=\{i+q(y+Rz): i\in I,\ 0\le y<R,\ y\bmod R\in S_{b(i\bmod p)},\ z\in J\}.
$$
All encodings are unique. Equality of sums forces literal equality in $i$ because the sum range has length below $q$. It then forces the $y$ equation modulo $R$ and an integer equation on the $z$ coordinates with carry $0,1$ or $-1$. The support modulo $q$ is disjoint from its negative.

Write $C_I,C_J$ for the maximal integer energies with unit counting $\ell^r$ norm on the indicated intervals. For **every** sign pattern,
$$
 \mathcal C=C_I C_J D(1+o(u^{-10})). \tag{4}
$$
For the upper bound put $a_{iy}=\|f(i,y,\cdot)\|_r$ on $J$, $A_i=\|a_{i,\cdot}\|_r$ and extend by zero off the masks. The mixed sum over four $z$ coordinates with a prescribed carry is bounded by $C_J\prod a_{iy}$ by Fourier Hölder, since the carry contributes a unit phase. For each compatible $i$ tuple use Fourier Hölder on $V$ and (2) for the four $y$ rows. The result is at most $D(1+o(u^{-10}))\prod A_i$. Finally $\sum A_i^r=1$.

For the lower bound we first show that a **single** nonnegative unit vector on $J$ attains at least $C_J-O(1)$ for each of the three carries. Take an optimizer and rearrange its values in decreasing order on nested integer intervals centred to within half a unit of the midpoint of $J$. For each four levels, with cardinalities $a\le b\le c\le d$, the original count at carry zero is at most the real centred interval integral plus $O(ab)$. Indeed embed in a prime field of size greater than $4R$ and use the error $2ab(h_a+h_b)$ just before the end of [the four-set proof](sharp-slicing.md), with singleton fibres. The rearranged count for any of the three carries equals that real integral up to $O(ab)$. Pair the intervals of sizes $(a,c)$ and $(b,d)$ after reflections as needed. Their convolution counts are samples of the real trapezoids of heights $a,b$ with the corresponding translated centres. The difference of the two centres, including the carry, is $O(1)$ since each side originally has two terms at the common midpoint. Shifting a trapezoid by a bounded amount costs $O(ab)$ in the product integral by its variation and the other height. The sum-to-integral error is also $O(ab)$ by the variation of the product. Empty levels are harmless.

The integrated error is bounded because $ab\le\sqrt{abcd}$ and the level count $n(t)$ satisfies $\int_0^1 n(t)^{1/2}\,dt\le\int_0^1 t^{-r/2}\,dt=O(1)$. Also $C_J\gg R^\beta$ by the constant test, so this absolute error is a relative $o(u^{-10})$. Use the product of the $I$ optimizer, the prescribed unit $y$ masks and the rearranged $J$ vector. The mixed mask computation gives the matching lower bound in (4).

## 4. The visible coordinate for every exact optimizer

The example of [the local tail proof, §3](sharp-slicing-gaussian-tail.md) is supported on exactly $I$ and has no wrap. Its log energy is
$$
 -c_*+\beta(2u+K-P(u))+O(u^{-3/2})
   =\beta u^{-1/10}+O(u^{-3/2})\gg u^{-11/10}.
$$
Thus $C_I\ge1+\Omega(u^{-11/10})$. A true optimizer on $A$ cannot have the $i$ coordinate constant, since the upper calculation in (4) would lose this factor. If $i$ is constant modulo $p$ on the positive support but nonconstant as an integer, its second-digit map preserves quadruples and is nonconstant modulo $p$ because the whole interval has length below $q$. Its largest atom tends to zero by [the optimizer dichotomy](optimizer-small-primes.md). Its support is at most $(p+1)/2$, so dropping at most one smallest atom would give the half-field energy bound $\kappa+o(1)$ at exponent $3/4$. The four-indicator bound and interpolation give at least $\sqrt\kappa-o(1)$, a contradiction.

Thus $i\bmod p$ is nonconstant with vanishing maximum mass. Its full image $\sigma$ on $I$ is the residue law of the optimizing vertex probability $\mu=f^r$, namely $\sigma(i)=A_i^r$. Its tilted energy is at least one. The local argument in [nested prime laws, §3](nested-prime-laws.md) gives
$$
 s\le(1+o(1))q/(4\sqrt{\log u}),\qquad
 \log s\ge c_*/\beta-\tfrac12\log(\pi e)-o(1).
$$
As $P(u)=\tfrac12\log\log u+o(1)$ these squeeze $s$ to the asserted width. The [arithmetic ordering](sharp-slicing-arithmetic.md) and [full-shift proof](full-shift-tv.md) for a single prime now apply directly. These steps require only the maximizing-law inequality and the checked projection properties. The $i$ quadruple law reduced modulo $p$ is also $o(1)$ in total variation from uniform on the compatible first-digit tuples. For this last assertion the projected four-slot law is close to the product of four Gaussian powers on the equation by [the projection estimate](sharp-slicing-inverse.md). In transformed coordinates, fixing three first digits gives three translated grids of mesh $p/s=o(1)$. On a fixed compact scaled box the fourth coordinate is determined without wrap, and the Riemann sums are uniform in the translations. Outside the box the total mass is small by the marginal tightness. This proves the total variation assertion by first taking the grid limit and then increasing the box.

## 5. Hidden rows of an exact optimizer

With the notation of §3 let $\mathcal B$ be the array on compatible $(i,y)$ tuples with entries $\prod a_{iy}$. The projected actual quadruple law is bounded entrywise by $(C_J/\mathcal C)\mathcal B$. By (4) this upper array has mass $1+o(1)$, so after normalization it is $o(1)$ in $\ell^1$ from the actual law. The further marginal on $i$ tuples is bounded by $(1+o(1))\prod A_i/C_I$ on the equation. This second upper array also has mass $1+o(1)$.

For an $i$ tuple of positive row norms the ratio of the actual mixed $y$ sum in $\mathcal B$ to $\prod A_i$ is the mixed energy of the normalized rows $a_{i,\cdot}/A_i$. Dividing it by $D$ gives a quantity bounded above by $1+o(1)$ and with mean tending to one under the normalized $\prod A_i$ array. Thus it tends to one in probability under either $i$ law. Fourier Hölder and the individual upper bound (2) force each row in such a typical tuple to have normalized energy $(1+o(1))D$. By (3) each of the four normalized rows is $o(1)$ in counting $\ell^r$ from its corresponding unit mask. Telescoping the product on the $y$ equation costs $o(D)$ in total absolute mass, since ordinary Young and $\|v\|_{4/3}\le R^{\beta/4}\|v\|_r$ give the bound $R^\beta$ times the product of the four norms, and $R^\beta/D$ is bounded. Consequently the joint law of $(i,y)$ tuples can be replaced to $o(1)$ in total variation by sampling the actual $i$ tuple followed by a uniform compatible $y$ tuple subject to the four masks.

## 6. A witness depending on the two full shifts

Use the order of the four vertices $x,x+h,x+k,x+h+k$. Their $i$ coordinates form an integer parallelogram. Let $j=x\bmod p$, $a=h\bmod p$, $e=k\bmod p$. The two integer shifts determine the differences $U,V$ of the hidden $y$ coordinates modulo $R$: the corresponding difference of two $i$ coordinates lies strictly between $-q/2$ and $q/2$ and is determined by the shift modulo $q$. Subtract that lift and divide by $q$, then reduce modulo $R$.

Use the test of absolute value at most one
$$
 b(j)b(j+a)b(j+e)b(j+a+e)\cos(2\pi\cdot 2UV/R). \tag{5}
$$
For independent uniform $y,U,V\bmod R$, the four phases $(y+t)^2/R$ for $t=0,U,V,U+V$ become equidistributed on the four-torus. Indeed each fixed nonzero integer combination gives a nonzero quadratic form modulo every sufficiently large prime $R$, as seen successively from the coefficients of $UV,yU,yV,y^2$. Diagonalize over the odd field and use the normalized quadratic Gauss bound to obtain $O(R^{-1/2})$ for its character average. Trigonometric approximation, with boundary sets of measure zero for the sign conditions, gives the assertion.

Conditioning the four independent limiting phases by the masks has probability $1/16$ for every sign pattern. The conditional first complex Fourier moment on the half-circle of sign $b$ is $2b/\pi$. The alternating sum of the four phases is exactly $2UV/R$ modulo one. Therefore the expectation of (5) tends to $(2/\pi)^4$ uniformly over the visible tuple's signs by §5.

Finally choose the signs $b$ so that
$$
 \max_{a,e:\,0,a,e,a+e\ {\rm distinct}}
 \left|p^{-1}\sum_j b(j)b(j+a)b(j+e)b(j+a+e)\right|=o(1).
$$
For independent fair signs, each summand is centred. For fixed $a,e$ it depends on four signs and overlaps with at most 16 of the other summands. In the eighth moment of the sum only index lists with no isolated occurrence in their overlap graph can contribute, since otherwise independence gives mean zero. Each such list has at most four connected components. Choose one free index per component, then traverse a spanning tree in each component with at most 16 choices per step. The moment is $O(p^4)$, uniformly. Markov at normalized threshold $p^{-1/8}$ and a union bound over $p^2$ choices give existence for large $p$.

The exceptional coincidences among $0,a,e,a+e$ have probability $o(1)$ by the uniform visible first-digit quadruple law in §4. If the starting first digit is replaced by a uniform independent value given the two actual shifts, (5) has expectation $o(1)$ by the chosen signs. The difference of the two expectations is at most twice the mean total variation in (1). This proves the lower bound.

The example isolates a missing input even with a true maximizing law. The auxiliary integer coordinates are large and engineered for one visible prime. The construction gives no obstruction to a bound requiring many simultaneously active primes of size comparable to the logarithm of the ambient interval, or requiring the full hypothesis of the original problem.
## 7. Transfer to true squarefree sums, with a large change of ambient size

The collaboration thread observed that for a single prescribed prime the visible configuration and its exact optimizing law can be retained even under the full squarefree-sum condition if no size relation to the ambient interval is required. Here is the full argument.

Take any finite $A$ supported on residues disjoint from their negatives modulo $p^2$. Choose $B>4|A+A|+p+4$ and $Q=\prod_{\ell\le B,\ \ell\ {\rm prime}}\ell^2$. By CRT choose positive $D,c$ with
$$
 D\equiv1,\quad c\equiv0\bmod p^2,\qquad
 D\equiv0,\quad c\equiv1\bmod\ell^2
  \quad(\ell\le B,\ \ell\ne p).
$$
For $1\le t\le T$ consider $A_t=DA+c+Qt$. Its sums have no square divisors at primes up to $B$, including $\ell=2$ where the sums are $2\bmod4$. At each larger prime $\ell$ and for each $s\in A+A$ there is exactly one excluded class of $t\bmod\ell^2$ since $2Q$ is invertible there. Only primes up to $O_{A,D,c,Q}(\sqrt T)$ can divide a sum to the second power for $T$ large. Thus the number of excluded $t$ is at most
$$
 |A+A|\left(T\sum_{n>B}n^{-2}+O_{A,D,c,Q}(\sqrt T)\right)<T
$$
for large $T$. Choose a survivor.

This is an affine Freiman isomorphism preserving every residue modulo $p^2$. Its shift pair is $(Dh,Dk)$, determining the old pair exactly. Pushing forward the weights bijects the optimizers at the **same** parameter $\beta$ and preserves the conditional discrepancy (1). Thus imposing true squarefree sums alone does not repair the probabilistic inference. But $Q$ is very large, and one may take the survivor arbitrarily far out. Neither a relation $p\asymp\log N$ nor a near-extremal cardinality follows for the embedded set. The optimizing parameter is tuned to the visible prime, not to the new ambient $N$.

## 8. Where the conditional second moment fails

For the initial residue $X=x\bmod p$ let $P_{h,k},P_h$ denote its conditional probabilities given both shifts and given just the first. With the convention $\|\lambda\|_2^2=\sum_j\lambda(j)^2$, the tower property gives
$$
 \mathbb E_{h,k}p\|P_{h,k}\|_2^2-1
 =\mathbb E_h(p\|P_h\|_2^2-1)+
     \mathbb E_{h,k}p\|P_{h,k}-P_h\|_2^2.
$$
The second term is at least $(2/\pi)^8-o(1)$ in this example. In the witness (5), replacing the starting residue by law $P_h$ given $h,k$ has expectation $o(1)$ since $P_h$ is close to uniform on average and the test is bounded. The difference of the expectations is $(2/\pi)^4+o(1)$. Apply Cauchy–Schwarz over residues with counting mass $1/p$, and then over shifts. The left side is precisely the excess over one in [the first-digit cube criterion](two-shift-obstruction.md). This quantifies the failure of the argument using only one shift and the optimizer inequality.

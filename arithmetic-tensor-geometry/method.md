# Arithmetic tensor geometry and its use in the ERH preprint: reading notes

All of this is [LIT] unless tagged otherwise. Original line references use build/main.tex at 25d68c071b48.
The December 27 corrections and §5 use the [updated sources](README.md). §1 uses bits, §§2–5 use natural logarithms.

## 1. The engine (382-1, "Arithmetic tensor geometry", lines 107-430)

Setting. A tensor has one finite-dimensional space at each point of a finite set S in an auxiliary Euclidean plane.
A *tensor restriction* applies a separate linear map at each point (all factors at one point may be mixed jointly).

Cost of a shared index. For I in S, Delta(I) = half the perimeter of conv(I) (length of the segment if |I| = 2).
The diagonal D_I(d) = sum_j tensor_{x in I} e_j "shares" a d-valued index among the points of I. Its cost is Delta(I) log2 d.
A *wire* is |I| = 2, and its cost is length times log d. For a unit-distance wire this is log rank.
Example: sharing one bit among the three vertices of a unit equilateral triangle costs 3/2, not 1.

Spectral functionals (Thm 1.1 = thm:geometric-cost, line 234). These come from Strassen's asymptotic spectrum, placed in the plane
([OGeometry, Thms 1.1, 5.3]). There are functionals H, of the form Delta(S) log phi_S, with:
- H(D_I(d)) = Delta(I) log d;
- $\varphi_S$ is monotone under restriction, multiplicative on tensor products and additive on direct sums with separate blocks at every point.
  Thus $H$ adds on products. For $\Delta=\Delta(S)>0$ the direct sum rule is
  $H(U\oplus V)=\Delta\log_2(2^{H(U)/\Delta}+2^{H(V)/\Delta})$.
- 0 on nonzero simple tensors, -inf on 0.
They are "log-rank that knows WHERE the indices sit": cut ranks (flattenings) miss what they see. Example: a little
Coppersmith-Winograd tensor has the same cut ranks as D_{xyz}(d). Its value is at most
$\log_2(d-1)+\tfrac32\log_2 3$ against $\tfrac32\log_2 d$ for the diagonal [ATG, lines 234–331](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L234-L331).

Two-error stability (the new part). Write Y^{tensor n} = Z_n + G_n + L_n, where
- Z_n is dyadic (entries in 2^{-b} Z) and a sum of 2^{o(n)} restrictions of wire products,
- G_n has entries divisible by 2^q (arbitrarily large in norm),
- L_n is small in relative Euclidean norm.
For $Y$ a fixed product of shared indices, require $b_n/q_n\to0$ and $\|L_n\|_F/\|Y\|_F^n\to0$.
The lower bound is on the pointwise supremum over compatible systems, $\liminf_n\mathcal P(Z_n)/n\ge w(Y)$.
The direct sum rule then gives some wire product of cost at least $nw(Y)-o(n)$ (Cor. cor:no-saving, line 279).
So neither a small error nor a highly 2-divisible error can let a cheap tensor imitate Y.

Why two errors: the field-trace argument (lines 336-410). This is the tensor version of Liouville/Thue: a nonzero integer
divisible by 2^q has |.| >= 2^q. Take an algebraic tensor T over a number field K that is very close to Y at one embedding.
Form Tr(xi T), choosing the multiplier xi to make the trace 2^q-divisible, keep the main place, and suppress the
other archimedean places except a selected set where T has cheap "polynomial certificates" (spectral bound <= w(Y) - g).
Then Y = (-A) + G - R. Here -A is approximated by a cheap dyadic Z, G is the divisible part and R is the small part, which contradicts
the two-error bound. Transfer theorems: archimedean (thm:archimedean-transfer, line 5931) and through a finite prime
(thm:A3, line 6207). Proof architecture: tile many copies in a lattice box and contract to the boundary (the errors shrink
with the number of tiles, while the boundary bits grow like the surface); then induction on the dimension of Euclidean "flats"
(adapted from [OGeometry, Sections 2-16]).

## 2. The tensor product formula (382-2, Thm A.1, summarized in ERH lines 959–1010)

The [trace step in 382-2](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1428-L1500) explains why the two errors from §1 recur.
Take an unnormalized field trace $U$. At the distinguished archimedean lifts one has $U=P+A_v+O(2^{-hn})$,
with $P$ the desired term. At the finite places use the Chinese remainder theorem on the coefficients
of the local approximations to produce one $V$ satisfying $U-V\in 2^{hn}\mathcal O_K$ entrywise.
Now $P=(U-V)+(V-A_v)+O(2^{-hn})$. Round the middle term to dyadic coefficients **after** fixing $U-V$.
Rounding affects the small error while preserving the divisibility already obtained.

Local functionals P at each place p, normalized so that P(a) = log|a|_p for scalars, detect CONGRUENCES BETWEEN ROWS, not only
common divisors. Example: U = [[1,1],[1,1+p]] has unit entries, but integral row and column operations give diag(1,p), so
P(U) = log(1 + 1/p) < H(U) = log 2.
For a nonzero integral tensor, 0 <= sum_p (H(U) - B_p(U)) <= log ||U||_2, where B_p is the sup of the allowed scale-one local functionals.
For a nonzero integer n we have equality at the upper end, sum_p v_p(n) log p = log|n|. The integral change of basis may differ at each prime, as
in the Vandermonde argument below; one tensor and ONE global H are used at all primes simultaneously.

## 3. How ERH uses it (384, intro lines 85-470, outline lines 530-1480)

Model: Stepanov's method as simplified by Bombieri (RH for curves): an auxiliary function vanishing to order r at all
F_Q-points with controlled pole order gives #points <= Q + O(sqrt Q). The analogue over Z:
- Counting identity: an integer n with p^r | n for all p <= M gives r sum_{p<=M} log p <= log|n|. The product formula
  plays the role of "degree of zeros = degree of poles".
- One determinant for all primes (lines 546-585): n = det(y_i^j) (Vandermonde, y_i distinct in [0,H]). At each prime p, replace
  column Y^j by Y^s (Y^p - Y)^k (j = kp + s), a unitriangular change of basis. By Fermat, p^k divides column j. Hence
  sum_{p<=M} sum_j floor(j/p) log p <= log|n| <= C(M+1,2) log H. Normalized, this is the Mertens upper bound
  sum (log p)/p <= log M + O(1) after setting H=M and controlling the rounding loss (see [insights §4](insights.md)).
- Target: a contradiction with a zero off the line. Fix a large auxiliary prime q. If RH fails, the explicit formula (with Gaussian
  log-smoothing and randomized rounding of interval translates) gives a union E of intervals of log-measure log q with a
  persistent excess S(X,s;E) = sum_{sp/X in E} d_p log p >= log q + m^{-1+xi} over a range of dilations s
  (d_p = (p-1)/p^2; lines 652-728). We need an upper bound precise enough to forbid this o(1) excess:
  multiplicity m (a power of q, about X^{1/2-delta}) at each prime p in the window, with height log H = (m+A) log q.
- Multiplicity versus nonvanishing (lines 236-470): raising n to the m-th power is useless (the degree scales too). Bombieri's two
  uses of Frobenius (vanishing at points and an r-th power for free) split over Z into two different primes:
  Fermat at the counted p (vanishing), and Frobenius at the auxiliary q (b^m = b mod q when m is a power of q).
  For y = q^m v with 0 <= v < q, the q rows through degree q-1 are independent over Q. Replacing y by its least
  residue modulo q^m makes them identical. Writing y = q^m (v - b^m) + (qb)^m leaves all q choices of v open
  if we reveal only (v - b^m) mod q. Revealing b as well fixes v. This is the [one-digit model](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L438-L496).
- Why tensors and the plane (lines 729-960): with labels as tensor indices, "copying" an output y adds an index. A
  rank-type measure must distinguish "summands w, z available together" from "available separately". Placing
  factors at different points of the plane does exactly that (planar spectral functionals).
- Two bounds for one quantity, the excess per output e(T) = (J(T+) - H(T) - B_low)/n (lines 1009-1060):
  * Upper bound (Part "Multiplicity and the product formula"): given the prime excess, e(T) <= o(1) for EVERY admissible T.
    Mechanism: at each p, z^p = z mod p corrects an exponential generating series (Dwork splitting). A degree-j coefficient
    gains valuation >= j d_p, which is the source of the weight d_p log p. "Pressure" = sup over degree groups of H plus a linear
    score; "momentum" P in the dual plane; "tags" certify a lowered score; a tag test (x.P > 3/4) is checkable
    combinatorially; the activation inequality (Thm r:activation) sums savings over primes. Binomial coefficients force only
    an e^{1-R} fraction of the degree onto the excess (line ~1205).
  * Lower bound (Parts "construction from independent digits", "reflection", "high digits"): ONE admissible family with
    e(T) >= c0 A - o(A), using only the interval geometry (lengths, gaps, covering), never the primes.
  * A -> infinity gives the contradiction. Appendix: a short-interval Chebotarev bound under ERH (sec:short, line 11479).
- General K: the same argument with adjoined roots. H is chosen over Q-bar from 382-2 Thm A.1. Artin/Hecke follow by Brauer
  induction (poles on the line are not excluded).

## 4. Which prime excess is ruled out? [LIT]

In the [analytic criterion](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L1565-L1612), a single measurable $E$ must work throughout an interval $I$ of dilations.
For $d=[K:\mathbb Q]$ the Frobenius weight is $\mathbf1_C/|C|$. The statistic is $\inf_{s\in I} S_C(X,s;E)$.
The [tensor construction](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L1619-L1706) uses more structure. The band $L$ represents multiplication by $q^{\mathbb Z}$,
its trimmed core $L^\circ$ loses at most $m^{-3}$ in log measure, and the intervals and gaps obey size bounds.
Failure of ERH supplies the excess $(\log q)/d+m^{-1+\xi}$ on the core for **every** $s$ in the dilation band.
This quantifier matters. A set chosen around the observed primes for one dilation can have arbitrarily small measure.

## 5. From a single price to simultaneous sections (2026-12-27)

**What has to stay fixed?** The [ERH inequality](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L980-L1006) fixes $H$ but takes a local supremum for each tensor.
The [earlier adelic comparison](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L386-L433) already has laws over a fixed totally imaginary field.
To pass to $\overline{\mathbb Q}$, SA [takes compatible limits](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L705-L765) along an exhaustion by such fields.
[SA, Theorem 1.3](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L255) fixes a probability law on $(v,P_1)$ for each prime. One draw evaluates a whole list at
$P_\lambda(T;x)=\lambda P_1(T;x/\lambda)$. For integral $T$,

$$
\sum_p\mathbb E[H(T)-P_\lambda(T)]\le\lambda h_\infty(T).
$$

[PROOF] The order of operations matters even for two functions on two outcomes. Let their value pairs be
$(1,0)$ and $(0,1)$. The two separate maxima sum to 2. At every common outcome the sum is 1.
In [Art, lines 839–861](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/build/main.tex#L839-L861), the pressure of a block and the reference pressure are evaluated with the same functional before averaging their difference.

**What replaces the plane?** [H, Theorem 3.5](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L9633-L9709) uses Euclidean pieces of arbitrarily high dimension
and a fixed positive average at each $(v,t)$, at scale $1/t$. Within a piece the direct sum width is
$w(S)=\sqrt{2\pi}\,\mathbb E\max_{x\in S}\langle G,x\rangle$ for standard Gaussian $G$.
In the plane this recovers the half-perimeter. The axes of a divisor in I index variables. They need no placement as the vertices of a plane polygon.

**Why keep tensor indices once lengths are available?** For one rational matrix acting on copies of $X$, image length is rank times $\ell(X)$.
A list of matrices can require the same operations on every member. Keep the list index as a tensor leg.
[I, rank criterion](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L23339-L23370) compares two scalar arrays $S,T$ with the same remaining indices.
Place each slice of $S$ in block position $(r,c)$ to form $M_j$, with $t_j$ the matching entry of $T$.
Take $W=M_{j_0}/t_{j_0}$ for one nonzero entry. Extending the scalar functional $p$ to arrays of arrows requires, for every allowed subobject $U$,

$$
\ell\left(\sum_j M_jU\right)-\ell\left(\sum_j(M_j-t_jW)U\right)
\le e^{p(S)-p(T)}\ell(X).
$$

The second sum imposes the relations needed for the outputs to be multiples of one map. The difference measures the remaining quotient.
Individual ranks lose precisely this information. Two lines in a plane each have rank one, yet their sum can have rank one or two.

**Where this enters I.** The [spectral degree calculation](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L17320-L17376) already gives a first system with sharp two-axis lengths.
To multiply sections one then needs control of sums under restriction to a diagonal. I extends one [Gaussian functional](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L25772-L25785)
to a countable list of pencils and their jet filtrations. A [rescaled limit of diagonal quotients](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L25934-L25964)
adds poles, allowing compatible operators on both factors. The [grid inequality](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L33607-L33627) controls intersections across axes.
Finally the [joint realization](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L35381-L35444) gives the length product on disjoint axes even after auxiliary variables have been eliminated.
The paper applies its conditional Riemann–Roch argument twice. The second application puts the formula and these extra compatibilities in the same category.
See [the four volumes](cohomology.md) for what the resulting maps measure.

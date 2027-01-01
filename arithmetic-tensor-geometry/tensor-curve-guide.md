# The arithmetic tensor curve, read through the measurements

[Guide, 30 December 2026](https://github.com/openai/math/blob/c2ab1aacf3956511db957253dc2a81f987ce529a/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/guide.pdf) · [TeX](https://github.com/openai/math/blob/c2ab1aacf3956511db957253dc2a81f987ce529a/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/guide.tex) · [39-paper index](https://github.com/openai/math/blob/c2ab1aacf3956511db957253dc2a81f987ce529a/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/README.md) · [Comparison with gln](tensor-curve-gln.md) · [Combined transfer to 1157](tensor-curve-1157.md)

**Scope.** [LIT] throughout unless indicated. I read the 36-page guide and checked selected passages in Papers I, IV and VII and selected Lean declarations. Pages below refer to the printed guide. Its pages 1–30 are the exposition, 31–32 the index, 33–36 the bibliography. The Roman numerals below belong to **this** series, including its lettered papers. For example IV here concerns spectral determinants. The [December 25 notebook](README.md) uses IV for synthetic cohomology of abelian varieties.

The source is [openai/math at c2ab1aacf395](https://github.com/openai/math/blob/c2ab1aacf3956511db957253dc2a81f987ce529a/README.md), family 389. The linked PDF at that revision has 671366 bytes and SHA-256 `4e03a23c246925a13d7eea46c098f607282eefc59ad1be32da501afff854cb45`. The repository describes a collection with varying verification status. Read the assertions below as statements of the manuscripts. I did not review the proofs of all 39 papers, run Lean or verify a Comparator receipt. The [formalization scope](https://github.com/openai/math/blob/c2ab1aacf3956511db957253dc2a81f987ce529a/lean/docs/389.md) lists eleven challenge links. A precise comparison of two of them with the headline theorems is in the companion note.

## 1. What the square buys us (pp. 1–2, I)

On a curve over a finite field, moving one coordinate by Frobenius and intersecting its graph with the diagonal counts fixed points. A closed point of degree $f$ contributes a circle of length $f\log q$. Over the integers the two projections of $\operatorname{Spec}\mathbb Z\times_{\mathbb Z}\operatorname{Spec}\mathbb Z$ coincide. The replacement needs both independent coordinates and a controlled way of putting them back together.

* Fix one admissible Euclidean tensor price across all fields. For a matrix whose two sites are distance $d$ apart it is $d\log\operatorname{rank}$. The rules include additivity under tensor products at fixed sites and monotonicity under separate linear maps. The guide singles out an admissibility test at 2.
* The quantitative input (I, Thm. 2.2) fixes sites, $0\ne T$ over $F$, a finite set $S$, and positive $\delta,a_v$. For arbitrarily large **common** $k$, allow separate approximants over $F$ to $T^{\otimes k}$ at the places $v\in S$, each with relative error at most $e^{-ka_v}$ and price saving at least $k\delta$. Then
  $$
  \sum_{v\in S}\frac{[F_v:\mathbb Q_{v|\mathbb Q}]}{[F:\mathbb Q]}a_v\le h(T).
  $$
  The height uses Euclidean norms at infinity and sup norms at finite places. Choosing a different subsequence for every place would change the hypothesis.
* An arithmetic bundle has no nonzero rank-zero subobject. Compatible evaluations of bundles permit commutative coordinate rings via a double commutant test with auxiliary factors. Pass over finite factor sets, invert reindexings and identify positions in the closure of the diagonal (I, §21.3–21.7 in the paper). The [alphabet and flag construction](https://github.com/openai/math/blob/c2ab1aacf3956511db957253dc2a81f987ce529a/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L2933-L2991) illustrates the accounting. A predicate of information rate $\alpha$ with indicator cost $\ell$ has rank $\alpha-\ell$. The equality between first and second score moments forces an indicator for scores in $[0,1]$.
* A common presheaf of positions $Y$ has commuting time flow and compact symmetry $K\twoheadrightarrow G_{\mathbb Q}$. Pull back $G_F$ to $K_F$. The curve is a quotient stack and its powers have separate factors,
  $$
  \mathcal C_F=[K_F\backslash Y],\qquad
  \mathcal C_F^n=[K_F^n\backslash Y^n],\qquad Z_F=\mathbb R\times K_F .
  $$
  Keeping the stabilizers retains information at a fixed position. Finite primes have marked period $\log q_v$, infinite places give fixed points. A local comparison with the stack discussed by Scholze remains open in the guide.

## 2. From a degree to a zero multiplicity (pp. 3–6, I–IV)

**The metric.** Use the auxiliary elliptic curve $M:y^2=x^3-x$. Synthetic points are exact functors out of $\operatorname{Vect}(M^n)$ with positive rank on the trivial line. Compatible levels on the division tower let rational complex marks be cleared of denominators. If the marked line bundle and trivial line give $B,B_0$, the height is $(\deg B-\deg B_0)/\operatorname{rk} B_0$. Polarize using independent placements, quotient the null space and complete. For a placement of height $q$ representing $h$, the difference between two independent placements has height $2(q-\|h\|^2)$. Averaging $N$ placements divides this excess by $N$ and preserves $h$. This produces a well-defined section in the completion. An antiunitary $J$ with $J^2=-1$ supplies the paired section in the isometry of II, Thm. 22.3.

**Counting.** Prescribe a bounded nonnegative Borel order profile $P(x,k)$ of bounded time support on a compact Lie quotient, with initial rank exceeding $\int P$. In the degree of the simultaneous kernel the quadratic terms are
$$
\frac{m_\rho(t)}2
 \left\|\int e^{(1/2+it)x}P(x,k)\rho(k)^{-1}\,dx\,dk\right\|_{\rm HS}^2
$$
in the negative normalized degree, up to the stated linear rank term. Independent copies supply the reverse dimension estimate. Nonnegativity on powers also constrains multiplicities. At nonzero frequency a putative $3/2$ would give $(3/2)(1/2)(-1/2)$ on three copies (p. 4). Positivity at one level alone would allow it.

**Time and traces.** The height pairing scales by $e^x$, so $e^{-x/2}\phi_x^*=\exp(ixD_1)$ is unitary on invariants. This explains the half shift. Identifying its spectral measure is another step. For smooth $h$ supported compactly in $x>0$ the averaged operator is trace class. With $L_h(z)=\int h(x)e^{zx}dx$, the trace relation is
$$
 \sum_v I_v(h)= L_h(-1/2)+L_h(1/2)-\sum_t m(t)L_h(it),
 \qquad I_v(h)=(\log q_v)\sum_{j\ge1} q_v^{-j/2}h(j\log q_v)
$$
where the second formula is for finite $v$. The fixed-point integrals at infinity and the discriminant term for tests meeting zero matter. Paper I invokes earlier Dedekind RH and Artin holomorphy in the finite Galois case (p. 5, references 61 and 58). II compares degrees to the explicit formula for unitary Hecke characters and states $\operatorname{ord}_{1/2+it}\Lambda_F(s,\chi)=\dim\ker(D_\chi-t)$.

**A return is an average.** The stabilizer over a finite place is $W_{F_v}\times SU(2)$, with just the Weil group at infinity. Decompose a unitary coefficient as $\bigoplus_k E_k\otimes\operatorname{Sym}^k\mathbb C^2$. At the $j$th return put $r=q_v^{-j/2}$. The Haar weight $\det(1-ru)^{-1}$ acts by $r^k/(k+1)$ on the $k$th type. Taking the trace cancels its dimension, leaving one endpoint of the block. The conductor sees the full block. In the arithmetic Frobenius convention,
$$
 L_v(V,s)=\prod_k\det(1-q_v^{-s-k/2}\Phi_v\mid E_k^{I_v})^{-1}.
$$
The rank-two warning on p. 6 is concrete. Traces $p^{-1/2},p^{-1}$ cannot be those of $B,B^2$ for $\det B=1$, since $\operatorname{tr}(B^2)=(\operatorname{tr} B)^2-2$.

**What is recovered.** IV, Thm. 1.1 uses $H_F^1(V^\vee)=(\mathcal H\otimes V^\vee)^{K_F}$ and states
$$
 \operatorname{ord}_s\Lambda(V,\cdot)=
 \dim H_F^1(V^\vee)_s-\dim H_F^0(V^\vee)_s-\dim H_F^2(V^\vee)_s .
$$
Here time acts by $e^{sx}$. Degrees 0 and 2 account for poles. The determinant formula also needs the conductor and the normalization by $2\pi$. The [short-time reconstruction](https://github.com/openai/math/blob/c2ab1aacf3956511db957253dc2a81f987ce529a/preprints/The-arithmetic-tensor-curve-December-30-2026/IV/paper.tex#L108-L120) in IV, Thm. 1.3 uses one suitable known profile, compact markings and cyclic intersection numbers of **all** lengths $n\ge2$ on $Y^n$. Short time gives no bound on the cycle length required.

## 3. Building one representation (pp. 7–12, V–VIII, X.A and X)

Fix the return $z_v=(\log q_v,h_v)$ from arithmetic Frobenius. The unramified matrix $V_\pi(z_v)$ lies in the Satake class. With the uniformizer sent to geometric Frobenius in local reciprocity, the parameter is $P_\pi=V_\pi^\vee$.

1. For a centered unitary cusp of rank $n\ge2$, use separate right translations $R_i$ on $Z_F^n$. [VII, Thm. 2.1](https://github.com/openai/math/blob/c2ab1aacf3956511db957253dc2a81f987ce529a/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex#L884-L894) requires one nonzero continuous $m$ with
   $$
   \sum_iR_i(z_v)m=\operatorname{tr}(A_v)m,\qquad
   \prod_i(1+uR_i(z_v))m=\det(1+uA_v)m.
   $$
   The first test runs over all conjugate placements at almost all degree-one places. One placement of one spherical finite place suffices for the polynomial test. For a known representation this is the determinant identity obtained by multiplying each row by $I+u\rho(z)$ and expanding in $u$. The construction must run in reverse.
2. VII.A constructs section maps together, VII.B compares their evaluations on a common source. Intersecting the modification cycle from a cusp form with its conjugate tends after normalization to its positive Petersson norm squared. This prevents a zero solution. [Recognition](https://github.com/openai/math/blob/c2ab1aacf3956511db957253dc2a81f987ce529a/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex#L937-L952) groups a type of dimension $d$ and a fixed time exponent in packets of $d$ arguments. The trace and one determinant then feed Rankin–Selberg positivity and the pole test for irreducibility.
3. [VII, Thms. 1.1–1.2](https://github.com/openai/math/blob/c2ab1aacf3956511db957253dc2a81f987ce529a/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex#L191-L208) and Thm. 11.1 concern completed standard and pair functions and temperedness. A rank-one norm character $|\cdot|^{ib}$ retains poles at $-ib,1-ib$. At a ramified place a plane with scalar ramified character $\chi$ can hide either trivial or standard $SU(2)$ action behind the same conductor and Euler polynomial 1. Untwisting by $\chi^{-1}$ gives degrees 2 and 1. Pair factors and a local converse theorem recover further data. The surjectivity argument also needs the correct conductor to compare Whittaker norms on matching slices.
4. VIII, Thms. 1.1–1.3 state the all-place unitary correspondence, transfers by representation operations, and base change. Irreducibility of the resulting parameter is the cuspidality test. Strong Artin is VIII, Cor. 16.4. The split extension over $W_F$ has a subtlety. For a fixed splitting the primes at which its lifts are conjugate to the first returns have density zero (X, Thm. 1.2).
5. V–VI and VIII, Thm. 18.1 separately treat algebraicity. With $\iota:\overline{\mathbb Q}_\ell\simeq\mathbb C$, irreducible geometric representations (unramified almost everywhere, de Rham above $\ell$) correspond to representations algebraic at infinity and to $L$-algebraic cusps. The guide specifies actual Weil–Deligne pairs before Frobenius semisimplification even above $\ell$. Companions for a finite list use a common number field. For smooth proper degree $i$ the stated center is $(1+i)/2$. The half-regular character of the Klein four group illustrates why tests on cyclic subgroups need a global integrality argument.

The comparison between different prices identifies motion groups over $W_F$ up to the stated conjugation. At finite $v$ conjugacy on each $\langle w\rangle\times SU(2)$ leaves simultaneous conjugacy for all $w$ open (pp. 7 and 29).

## 4. What a zero cannot tell us about a point (pp. 13–16, IX, XI–XV.B, XVIII)

For geometric $U$, set $U^!=U^\vee(1)$. With the guide's geometric Frobenius convention for the product over finite places, XIII, Thm. 1.1 states
$$
 \operatorname{ord}_{s=0} L(U^!,s)=
 \dim H_f^1(F,U)-\dim U^{G_F}.
$$
In pure geometric weight $-1$ the invariant term vanishes, and the guide identifies the order for $U$ with the dimension of stationary forms. XI proves the Selmer upper bound. XII gives the reverse for semisimple coefficients by comparing two columns of sections modulo split solutions. For $V_\ell A$, passing from Selmer dimension to Mordell–Weil rank uses the earlier finiteness of the Tate–Shafarevich group. The leading-term equality in XV explicitly uses the earlier BSD formula (guide p. 16, ref. 59).

In a Kummer extension the cocycle occupies an upper-right column. Good Frobenius polynomials discard the entire column. Where $1-\phi$ is invertible, a lift fixed by $\phi$ has coordinate $(1-\phi)^{-1}c(\phi)$. Changing the division data translates these coordinates together, so **differences** give a test of the extension. In IX and XIII the bundle records the graded object and a weight-lowering Higgs field records the extensions. Passing to cochains needs a primitive of the cup square to correct the connection. The tensor comparison is noncanonical.

Three distinct losses remain even when the order is known.

* The choice of identification must respect a metric. XIV normalizes by one positive height, with a common sign ambiguity, and gives $\|u_P\|_L^2=2\widehat h_L(P)$. Torsion requires keeping lifts. In the example $P_*=(25/4,75/8)$ and $(-4,6)$ have equal forms and different lifts at 2.
* In XVIII a small height-skew perturbation splits a multiple zero for a non-CM elliptic curve over $\mathbb Q$. In rank three the fractions are $\cos^2\varphi,\sin^2\varphi/2,\sin^2\varphi/2$. The axis can rotate with the same eigenvalues. The deformed functions leave the cuspidal class for small nonzero parameter.
* XV removes the stationary factors from the determinant and compares with a volume ratio. A leading coefficient $|c|^2$ loses the phases of two CM derivatives. XV.A–B use compatible integral determinant bases and signed values to recover individual factors.

## 5. Realization, transfer and multiplicity (pp. 17–23)

| Pages | Scope and the test that matters |
|---|---|
| 17, XVII | For irreducible geometric $U$ with Hodge–Tate weight set $\{0,1\}$ over all embeddings, the claimed source is a Tate module of an $F$-simple abelian variety up to isogeny, after scalar extension. The more general criterion for abelian type tests tensor generation factor by factor. The adelic open-image test uses the **integral** lattice generated by cocharacters and coroots. General Fontaine–Mazur remains open in this account. |
| 18, XVI | For codimension-two cycles on a smooth projective threefold the guide leaves full Abel–Jacobi surjectivity open. Test membership in its image $W$ by pairing a spanning list with a basis of the **whole** dual Selmer space. Appending a row preserves rank exactly for $x\in W$. Descent can lose a class, so retain a trivialization at one good fibre. |
| 19, XVI.A–D | Varying the source variety changes the question. In the stated category of algebraic pairs, let the least subobject modulo which an extension splits have lowest weight $-d$. The minimal higher Chow degree is $d-1$. Joining two prescribed neighboring extensions still leaves a choice under $\operatorname{Ext}^1(A,C)$. The example has minimal ranks 6, 8 or 10 depending on that choice. |
| 20, XIX–XX | Integral transfer kernels include boundary terms. For the exterior square one passes from four parameters to six products. The quartic point-count construction superimposes shifted spectral lines. Pairing with a centered candidate isolates the zero-frequency pole even after two ordinates have folded together. |
| 21, XXI–XXII | For other reductive groups cuspidality alone allows nontempered examples. The guide specifies the weak containment and central-character hypotheses for its spherical test by $q_v$ in the adjoint spectrum. Strict transfer compares a whole local homomorphism by one conjugator. The unconditional target range on this page is quasi-split of dual types A–D and $G_2$. |
| 22–23, XXII–XXIV, XXVI.A | The Arthur $SL_2$ and local Deligne factors have different roles. Discrete multiplicity is a sum of weighted character averages over global classes. In types A–D and $G_2$ the weights are one. Cuspidal multiplicity also tests the common kernel of constant terms. Two orientations in $SO_8$ can give two contributions with identical local classes. The general exceptional weights and two split-$E_8$ tests remain open. The guide states additional hypotheses for parts of the regular exceptional range. |

## 6. Integral operators and periods (pp. 24–30)

**Torsion and simultaneous tests (XXV–XXVIII).** On three points in characteristic three the cyclic permutation has $T=1+u$, $u^3=0$, and inverse $1-u+u^2$. Reading only eigenvalues erases the difference. A functional $B\to\mathcal O/\varpi^s$ lifts by $r$ levels exactly when it kills $B[\varpi^r]$ in the stated packet model. The global comparison retains the arrow from compact to ordinary cochains. Even multiplication by $p$ and by $p^2$ have different first Bocksteins. For an absolutely irreducible residual parameter with the stated signs, a joint eigencharacter of a commuting family already occurs in lowest degree $r_1\lfloor n^2/4\rfloor+r_2\binom n2$. The eigenvariety statement has extra hypotheses including geometricity for the dimension assertion.

The reconstruction in §6.4 uses one common good place for each finite list of vectors and inertia element. The criterion on a graph of available ranks requires connectivity after every finite initial truncation. For the Hilbert surface over $\mathbb Q(\sqrt5)$ the comparison at inert 3 sharply separates unique lifts of degree-zero endomorphisms from a coherent derived section. Products of classes in degree nine detect the obstruction.

**Changing the price (XXIX).** For the period field $\mathcal M$ of the systems over $\mathbb Q$ on one curve, the manuscript claims $\operatorname{trdeg}_{\mathcal M}\mathcal M(\gamma,\log(2\pi))=2$. Removing the factor at 3 changes the first normalized coefficient of the zeta germ by $\tfrac12\log 3$. The signed-value tests have different residual freedom at 2 and odd primes. These claims concern specified period structures.

For the pair $(\mathbb G_m,\{1,3\})$ the matrix has rows $(2\pi i,\log 3)$ and $(0,1)$. Moving the endpoint to 5 preserves Galois traces and changes the extension. To compare two prices, the **same rational** maps must satisfy $f_D P_{0,v}=P_{1,v}f_B$ at every place, with filtration and Galois constraints. The period dimension formula uses the Betti tensor group defined in XXIX. Its identification with the motivic Galois group is left unresolved. In a suitable exhaustion a missing extension enforces a relation on every occurrence of a word. The resulting drop in exponential growth detects a missing common system, even when the fractional loss in a different exhaustion could vanish. Equivalence of the curves and agreement on every system remain open.

## 7. A reading rule for reuse

Ask in order which space is shared, which tests vary, which norm guarantees a nonzero object, and what the tests erase. Three examples on pp. 9, 14 and 27 give three different answers. A common Hecke eigenfunction needs a positive norm, an extension needs an off-diagonal entry, and the Galois reconstruction needs one prime for a list. The [gln comparison](tensor-curve-gln.md) follows these quantifiers in source code. The [finite transfer](tensor-curve-1157.md) then uses only combinatorics and linear algebra.

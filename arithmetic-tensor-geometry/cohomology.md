# Synthetic arithmetic cohomology I–IV, read through arithmetic tensor geometry

2026-12-27 · [Source key and verification status](README.md) · [Tensor input](method.md) · [Applications](insights.md)

[LIT] throughout, except for the indicated local checks and interpretations. All logarithms are natural. Use unit length normalization in I.

**What is gained by keeping the maps?** In the ERH example two rows agree modulo a prime. In I a pair of evaluations can fail to be independently prescribable. The length of a quotient measures that failure. II keeps the arrows from global to local data, so it can ask which classes satisfy a local condition. III and IV use the same maps to compare volumes. A change of coordinates at every place can still miss a global cokernel (§4).

## 1. One axis and the first obstruction (I)

On a product of curves, project the graphs of two maps to the common source. Where the maps agree, two values of a section must agree. At a transverse meeting the evaluation cokernel has length one. I takes the **evaluations and restrictions** as starting data for the arithmetic construction. The product of compactified arithmetic curves over $\mathbb F_1$ is a motivating picture. [I, opening example](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L119-L214)

For a pole $B=A[\infty]-s[l]$ with $l$ prime and $s\ge0$, count integers of size at most $e^{NA}$ divisible by $l^{\lceil Ns/\log l\rceil}$. The normalized log count tends to $(A-s)_+$, where $x_+=\max(x,0)$. At $A=s=0$ the three integers $-1,0,1$ have limiting length zero. A carry in adding representatives of an interval takes only three values as well. In the counting construction the criterion for ignoring an error is the growth of its **range**. Its numerical magnitude can be large. [I, count](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L372-L388) · [counting category](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L9588-L9646)

Write $W(B)$ for the section object. I constructs a common category with faithful additive length,
$\ell W(B)=w(B)_+$ and $W(B)\cap W(B')=W(B\wedge B')$. Tensor products multiply lengths. Take disjoint effective increases $L,R$ that each make the width positive. The simplest complex, in degrees 0 and 1, is

$$
W(B+L)\oplus W(B+R)\xrightarrow{(x,y)\mapsto x-y}W(B+L+R).
$$

[PROOF, given the length and intersection laws] Put $w=w(B),\,u=w(L),\,v=w(R)$. Its kernel is the diagonal copy of $W(B)$. Its Euler characteristic is $(w+u)+(w+v)-(w+u+v)=w$. Thus $\ell H^1=w_+-w=(-w)_+$. For $w=-2,\ u=v=3$ the source has length 2, the target 4 and the cokernel 2. At width zero the map is an isomorphism. The next example shows why the same inference fails on two axes. [I, one-axis complex](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L4526-L4551)

## 2. A condition on a pair of axes (I)

At a finite Galois level use $G$ with uniform probability measure. A *seam* is a signed multiplicity profile on relative time and label $(t,g)=(t_1-t_2,g_1g_2^{-1})$. For vanishing of thickness $p\ge0$ the signed seam is **$-p$**. Start with a rectangle of widths $a,b$. The adjusted widths are

$$
w_1=a-\mu(p),\qquad w_2=b-\nu(p),\qquad
\mu(p)=\int p\,dt\,dg,\quad \nu(p)=\int e^t p\,dt\,dg.
$$

The unequal weights also appear in the tests for vanishing. On a cell pair lower the bounds by $X,Y$ of depths $s,r>0$. Whenever $s+e^{-t}r<p(t,g)$ with uniform margin, require membership in

$$
W(B_1-X)\otimes W(B_2)+W(B_1)\otimes W(B_2-Y).
$$

This sum is the kernel of the tensor of the two quotient maps. Intersect over tests and refinements. For compact effective seams this gives $H^0$. The sum allows a different axis to supply vanishing in each summand, as in $x^2+y^2$ at the origin. [I, definitions](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L658-L743)

### Where the zero sum comes from

For each unitary irreducible $\pi$, sum over zeros $1/2+i\gamma$ of the completed Artin function with multiplicity. Put

$$
M_{\pi,\gamma}(p)=\int e^{(1/2+i\gamma)t}p(t,g)\pi(g)^{-1}\,dt\,dg,\qquad
\mathcal E(p)=\tfrac12\sum_{\pi,\gamma}\|M_{\pi,\gamma}(p)\|_{\rm HS}^2 .
$$

Here $\|M\|_{\rm HS}^2=\operatorname{tr}(MM^*)$. There is no extra factor $\dim\pi$. The matrices together form the spectral data of the seam. For trivial $G$ the two masses are the transform at 0 and 1, and the sum samples that same transform at the zeta zeros. [I, energy](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L744-L785)

Two inputs keep this description from becoming circular.

1. **Analytic input.** [Art](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/build/main.tex#L142-L162) supplies critical-line location and holomorphy for nontrivial irreducibles **before** I uses a sum of squares. Its [interval argument](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/build/main.tex#L244-L283) treats signed orders. Recurrent translates reduce the error of the Weil form after normalization. Dedekind ERH alone leaves the sign of a possible order on the line unresolved.
2. **Arithmetic input.** For a nonnegative compact profile of bounded variation, the evaluation kernel $K_a(p)$ has rank $a-\mu(p)$ when $a>\mu(p)$. The [spectral degree theorem](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L17320-L17376) identifies its cost
   $-d(K_a(p))=(a-\mu(p))\nu(p)+\mathcal E(p)$.
   Restricting near the diagonal in two projection orders gives the affine dependence on $a$. Frobenius overlaps, convolution and the explicit formula identify the constant. At the endpoint the kernel vanishes. The **limit** of its cost from above survives as torsion length in a two-prime complex. [I, proof outline](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L15396-L15441)

To pass from zero-energy seams to general twists, [positive interpolation](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/build/main.tex#L164-L240) realizes the negative of a seam's Fourier data with a nonnegative correction supported on a prescribed half-line. At a zero of order $m$ the theorem can match derivatives through $m-1$. Apply this to $e^{t/2}p_{\rm signed}$ with opposite sign, then multiply the correction by $e^{-t/2}$. The enlarged seam has energy zero. Two disjoint enlargements recover the original sections by intersection at sufficiently large pole bounds. A finite Čech construction handles arbitrary twists.

### What Riemann–Roch determines

[I, main result](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L820-L866) gives $\chi(D)=w_1w_2-\mathcal E(p)$ on two axes. If $w_1w_2\le0$, only $H^1$ can contribute, so $\ell H^1=\mathcal E(p)-w_1w_2$. With $a=\mu(p)$, this is exactly $\mathcal E(p)$ for **every** $b$. Concentration in degree 0 or 2 requires both widths sufficiently positive or sufficiently negative, respectively. The sign of $\chi$ alone does not establish concentration.

For several axes take the graph of **positive energy** pairs. Null seams still enter the widths. For a forest the Euler characteristic is $\det M$ with $M_{ii}=w_i$ and $M_{ij}=\sqrt{\mathcal E_{ij}}$ for $i\ne j$. The [leaf recurrence](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L9200-L9268) keeps the original adjusted widths when deleting vertices.

[PROOF, determinant check] A contributing permutation on a forest has only fixed points and transpositions. For the path $1-2-3$ this gives $w_1w_2w_3-w_3\mathcal E_{12}-w_1\mathcal E_{23}$. Adding edge $13$ introduces two oriented three-cycles with combined determinant term $2\sqrt{\mathcal E_{12}\mathcal E_{23}\mathcal E_{13}}$. **This last term has no established cohomological interpretation in I.** The complexes exist for arbitrary graphs. I leaves even the triangle correction to the matching sum undetermined.

## 3. Reading one intersection in two ways (I)

[PROOF, expanding the two-axis formula] For disjoint smooth compact effective seams $p,q$, take the alternating difference at the four twists $D,D-p,D-q,D-p-q$. Expanding both products of widths and the quadratic energy gives

$$
\begin{aligned}
&\chi(D)-\chi(D-p)-\chi(D-q)+\chi(D-p-q)\\
&=\mu(p)\nu(q)+\mu(q)\nu(p)
-\big(\mathcal E(p+q)-\mathcal E(p)-\mathcal E(q)\big).
\end{aligned}
$$

[LIT] The [polarized explicit formula](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2443-L2475) identifies this number with $\sum_w I_w(p,q)$. A separate [double-slot result](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L8825-L8883) identifies it with a degree-zero length. When all four twists are sufficiently wide it is the length of

$$
\Gamma(D)\big/\big(\Gamma(D-p)+\Gamma(D-q)\big).
$$

This quotient tests whether a section splits as the sum of two sections each meeting one prescription. It is the arithmetic version of the evaluation cokernel in §1.

**One prime.** In the [bounded-variation example](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2245-L2262), take an unramified $w\mid l$, $0<L<\log l$, and profiles of heights $a,b$ on $(0,L)$ at label $g$ and $(\log l,\log l+L)$ at label $g'$. Only the displacement $\log l$ contributes at $w$. Its mass is $\log l$, and integrating $e^t$ on the overlap gives $e^L-1$. The contribution is
$\beta_w ab(\log l)(e^L-1)\mathbf1_{g'=g\phi_w}/|G|$, with $\beta_w$ the local degree divided by the global degree and $\phi_w$ arithmetic Frobenius. This computes a single local term. The full sum also includes infinity.

**One zero.** [I, recovery from translates](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L8984-L9079) uses a compact smooth kernel $k$ with everywhere positive Fourier transform $\theta$. It adds two seams of the form $p_{a,h}(t,g)=|G|e^{-t/2}k(t-a)\mathbf1_{g=h}$, one fixed at $(0,1)$, and sets one adjusted width to zero. The matrices are $\theta(u)e^{iua}\pi(h)^{-1}$. The cross term in the squared norm records the phase discarded by either individual norm. Let $h_n$ cycle through $G$, $a_n=2\pi(n+\sqrt2\,n^2)$ and $L_n=\ell H^1(D_n)$. With $\overline L$ their limiting mean, the claimed recovery is

$$
m_\pi(v)=\theta(v)^{-2}\lim_{N\to\infty}
\frac1N\sum_{n\le N}(L_n-\overline L)e^{-iva_n}\chi_\pi(h_n).
$$

Character orthogonality separates the labels. For $u\ne v$ at least one nonconstant coefficient of $(u-v)a_n/(2\pi)$ stays irrational on each fixed-label progression, so Weyl averaging separates the frequencies. A uniform time grid would alias them. This is an infinite determination statement. It supplies neither a finite error bound nor an independent proof of the critical-line input.

## 4. Which local data come from one global class? (II)

Fix a number field $k$. Take a finite set $S$ of rational places containing $2,\infty$, the ramified primes of $k$ and the prime divisors of the order of the finite continuous $G_{k,S}$-module $M$. For $A[p^m]$ include primes below bad reduction as well. II uses **ordinary** local cochains even at real places. The compact complex is the fiber of

$$
C^\bullet(G_{k,S},M)\xrightarrow{\rm loc}
\bigoplus_{w\mid S} C^\bullet(G_{k_w},M).
$$

On the section side the local arrow is Laurent expansion. Keeping a cocycle together with local primitives retains information lost by merely listing cohomology groups. [II, conventions](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L163-L197)

**Range of comparison.** Let $W_D(M)$ denote sections with coefficients in $M$ on the prescribed rectangle. Its [normalized length](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L7393-L7413) is $\log|M|$. With $r$ active axes and fixed coefficients the compact comparison $W_D H_c^j\to R_c^j$ is an isomorphism for $0\le j<r$ and injective at $j=r$, where it fails to be onto for $M\ne0$. With auxiliary finite coefficients, two axes and one finite cyclotomic layer per coefficient prime suffice to recover the full ordinary diagram up to **noncanonical derived isomorphism**. A third axis removes the need for the layers. For integral coefficients keep the reduction maps through all levels. [II, comparison](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L336-L400) · [integral passage](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L498-L529)

**Why two axes suffice for Selmer.** A tuple of local classes in degree one lifts exactly when its boundary in compact degree two vanishes. Injectivity there detects zero. For $U_w\subset H^1(k_w,M)$ choose cocycles for generators and encode them as the extension columns in
$0\to M\to E_w\to(\mathbb Z/e)^{d_w}\to0$ with $eM=0$ and trivial quotient action.
The connecting homomorphism has image $U_w$, hence

$$
U_w=\ker\big(H^1(k_w,M)\to H^1(k_w,E_w)\big).
$$

For $M=A[p^m]$ take $U_w$ to be the Kummer image of $A(k_w)/p^m A(k_w)$. Requiring a coboundary **after** this enlargement implements the local condition. Requiring it beforehand would discard valid nonzero Kummer classes. [II, Selmer comparison](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L409-L465)

### A second product formula and its defect

[II, cohomological product formula](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L3180-L3201) takes a map $F:C\to D$ of bounded cochain complexes of rationalized integral forms. If one local realization is a quasi-isomorphism, all are. With $(\operatorname{Cone}F)^j=D^j\oplus C^{j+1}$ and common integral models,

$$
\sum_v d_v(F)=\sum_j(-1)^j\ell H^j(\operatorname{Cone}F).
$$

Here $d_v$ measures logarithmic change of volume, and $\ell$ is counting length. The sum is absolutely convergent. A global quasi-isomorphism gives zero. Conversely a zero sum suffices if cone cohomology is concentrated in one parity. Opposite parities can cancel.

| Map in degree zero | Real log change | Sum over finite places | Total |
|---|---:|---:|---:|
| Multiplication by 2 on the ordinary rational line with lattice $\mathbb Z$ | $\log 2$ | $-\log 2$ | $0$ |
| $2-U$ on the reference lattice of II, with $U$ its rank limit of shifts | $\log 2$ | $0$ | $\log 2$ |

The [second example](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L590-L619) is invertible in every realization and modulo every integer. Its global cokernel has length $\log 2$. II even claims [examples of arbitrary nonnegative length](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L5018-L5032). [PROOF, numerical check only] The mean of $\log|2-e^{2\pi it}|$ on $[0,1]$ is $\log2$, since the absolutely convergent series for $\log(1-e^{2\pi it}/2)$ has zero mean. This checks the Mahler integral. Constructing the lattice endomorphism is the separate arithmetic step.

[INSTINCT] Compare [method §2](method.md). The tensor inequality bounds a sum of local losses by an archimedean norm. Here a signed sum **equals** a global obstruction. The distinction explains the need for a global inverse in IV.

## 5. Where the period and regulator meet (III)

For $A/\mathbb Q$ put $t_A=\#A(\mathbb Q)_{\rm tors}$. Write $\mathcal B(A/\mathbb Q)$ for the predicted leading Taylor coefficient, including all finite Euler factors and excluding gamma factors. The paper invokes [prior finiteness of the Tate–Shafarevich group](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/build/main.tex#L151-L178).

**Rank-one calculation.** For an elliptic curve take generators $P,Q$ modulo torsion on $E,E^\vee$, and $h=\langle P,Q\rangle$. A sufficiently divisible $mQ$ gives an extension by $\mathbb G_m$. A lift of $P$ with finite norms one puts $-mh$ in the real log coordinate. A loop and a path to twice the lift give

$$
P_G=\begin{pmatrix}\omega^+&u\\0&-2mh\end{pmatrix}.
$$

The same path produces compatible division points at each $\ell$, hence a Kummer cocycle. The loop gives a global coboundary, but the strict complex retains a primitive at infinity. Removing the coboundary leaves the loop there with negative sign. This is how both columns survive. [III, marked basis](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/build/main.tex#L326-L432)

[PROOF, using the index formula of III] Changing the path adds a multiple of the first column and leaves the determinant fixed. With $c_\infty=\#\pi_0(E(\mathbb R))$, multiply the area by the integral determinant correction and then the finite lattice adjustments:

$$
\underbrace{2m\omega^+|h|}_{\text{area}}\,
\underbrace{\frac{c_\infty}{2m}
\frac{\#\mathrm{Sha}(E/\mathbb Q)}{t_Et_{E^\vee}}}_{\text{strict index}}\,
\prod_p c_p(E)=\mathcal B(E/\mathbb Q).
$$

The arbitrary $m$ cancels and $c_\infty\omega^+$ counts the whole real group. In rank $r$ the extension has $r$ torus directions and $|\det P_G|=(2m)^r\Omega(A)R_A/c_{\infty,A}$.

**Scope of the relative result.** For two lists over $\mathbb Q$ with geometrically isogenous products and equal total rational rank, III compares the difference of the restored potentials in a common system. Its limit at $z=0$ is the log ratio of predicted coefficients **in planar density**. The fraction of a shrinking disk where the error exceeds any fixed tolerance tends to zero. Under the additional calibration hypotheses the expansion is
$P_A(z)=\log\mathcal B(A/\mathbb Q)+r\gamma_S(z)+d(A)+o(1)$.
Equal ranks remove the common rank term. Geometric isogeny removes the discrepancy in the difference, leaving its absolute normalization open. [III, relative central volume](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/build/main.tex#L272-L325)

## 6. From a potential to an actual leading coefficient (IV and companions)

Write $z=s-1$. Four steps connect the determinant to the Taylor coefficient.

**Identify the function.** Over $\mathbb Q$, $\Phi_{A,S}$ is an alternating sum of real logarithmic determinants. Multiplication by a complex scalar $z$ changes real area by $|z|^2$, which accounts for the half in
$P_A=\tfrac12\Phi_{A,S}-\log|D_{A,S}|$, where $D_{A,S}$ is the product of omitted Euler polynomials. For one additional good prime, [IV](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L452-L565) gives in local $L^1$

$$
\tfrac12(\Phi_{A,S\cup\{p\}}-\Phi_{A,S})=\log|D_{A,p}|.
$$

The two-term complex compares the identity with transport $p^{-z}F$ over a time interval of length $\log p$. For an elliptic curve $D_{E,p}=1-a_pp^{-1-z}+p^{-1-2z}$. At zero this is $\#E(\mathbb F_p)/p$, checking the sign of the correction.

The local formula leaves an $S$-independent harmonic difference from $\log|L^S_A(1+z)|$ far to the right. [E, harmonicity](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/build/main.tex#L426-L454) gives harmonic representatives away from a finite exceptional set in a chart. IV varies $S$ with disks $|z-T|<T/4$, proves integral decay faster than every fixed exponential there, and uses a growth bound and uniqueness. This gives $P_A=\log|L_A(1+z)|$ first for $\Re z>1/2$ for abelian varieties.

**Read the order.** In [IV's direct calculation](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L603-L647), the same $r$ torus directions that supplied the regulator rows in §5 contribute $r$ zeta factors. The marked half-potential is

$$
\tfrac12\Phi_{A,S}(z)+r\log|\zeta^S(1+z)|.
$$

It is harmonic on a punctured disk. The locally finite measure bound on its Laplacian leaves only a possible logarithmic singularity. A finite limit in planar density excludes that singularity. Since the zeta term contributes $-r\log|z|$, the first term must contribute $+r\log|z|$. This explains the rank term without calibrating it against a known elliptic leading coefficient.

**Fix the absolute scale.** IV initially allows a discrepancy per geometric isogeny class. The [descent theorem over the rationals](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L14004-L14062) supplies one arithmetic isomorphism
$J_P(G)\simeq W\otimes_{\mathbb Q}\operatorname{Lie}G$
on the quotient by $\operatorname{Fil}^0$, with an arithmetic inverse. It realizes the Betti coordinates at infinity and jet coordinates at finite places. The example $2-U$ in §4 explains why listing those local identifications would leave a gap. Applying the product formula around the resulting volume comparison and passing to $B=\operatorname{Res}_{K/\mathbb Q}A$ gives [IV, central calculation](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L18360-L18398)

$$
P_B(z)=r\log|z|+H(z),\qquad H(0)=\log\mathcal B(A/K)
$$

in local $L^1$, with $H$ harmonic and $r=\operatorname{rank}A(K)$. On a continued branch $L(A/K,1+z)=z^r u(z)$, this specifies **$|u(0)|$**. [IV, absolute comparison](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L301-L352)

**Fix the sign.** [B, Frobenius cancellation](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L527-L565) treats the first powers in the Euler logarithm. Higher powers converge absolutely for $\Re s>1$. The resulting nonvanishing gives a positive real branch for real $s>1$. Since the central unit is continuous and nonzero, its value at zero is positive. Only now does the [number-field conclusion](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L155-L171) read

$$
\frac{L^{(r)}(A/K,1)}{r!}
=\frac{\Omega_K(A)R_K(A)\,\#\mathrm{Sha}(A/K)}
{\#A(K)_{\rm tors}\,\#A^\vee(K)_{\rm tors}}\prod_{v\nmid\infty}c_v(A).
$$

Use [IV's period normalization](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L215-L245), including $|D_K|^{-\dim A/2}$ and the finite differential corrections. The positivity step concerns the untwisted function. The [family 387 Comparator scope](README.md) for arbitrary Artin twists records the order of vanishing only.

# From many local Dickson images to two rational images

2026-12-27. Local proof draft. The algebraic classification and the example are unconditional. The uniform small-prime inference in §3 assumes GRH for bounded-degree **Dedekind zeta functions**. The hypothesis here is stronger than the quadratic version in [the private-character argument](sidon-private-characters.md). No Lean or project assumption is being inferred.

## 1. Statement

Take a fixed $d=2^j$, $j\ge1$, and the equality family of [the sharp local bound](polynomial-sharp-cost.md),
$$
 f(X)=\lambda D_d(X-u,a),\qquad \lambda a\ne0,\qquad
 f_1(T)=\lambda D_d(T,a),\qquad f_2(T)=\lambda D_d(\sqrt2 T,a).
$$
All three polynomials are rational since $D_d$ is even. Assume the rational parameters have height at most $N^C$ for fixed $C$. This includes integral polynomials in the equality family chosen adaptively as in [the uniform result](polynomial-uniform-cost.md), after a translation. Indeed once the coefficients are bounded by a fixed power of $N$, the first three determine $\lambda,u,a$ by the expansion $D_d(T,a)=T^d-daT^{d-2}+\cdots$.

Put $\mathcal I=f_1(\mathbb Q)$ for $d=2,4$ and $\mathcal I=f_1(\mathbb Q)\cup f_2(\mathbb Q)$ for $d\ge8$. Let $\mathcal P$ consist of primes in $(Y/2,Y]$ for $Y=(\log(2N))^k$ with fixed $k>2$. Define $e(n)$ as the fraction of these primes at which $n$ fails to belong to the image of $f$ on $\mathbb F_p$. Any convention at primes dividing parameter denominators is harmless. Uniformly for $1\le n\le N$ excluding at most two critical candidate values $\pm2\lambda a^{d/2}$, under the stated GRH:
$$
 \begin{cases}
 e(n)=o(1),& n\in\mathcal I,\\
 e(n)\ge 1/d-o(1),& n\notin\mathcal I.
 \end{cases} \tag{1}
$$
For $d=8$ the second image really can be necessary even for integers with squarefree double, see §5. In (1) testing the image modulo $p^2$ gives the same conclusion. The errors depend only on $d,C,k$.

In particular, for any actual squarefree-sum set $A\subseteq[1,N]$, write $\bar e$ for the mean of $e(n)$ over $A$. With $\gamma_d=1/d$ we have
$$
 |A|\left(1-\frac{\bar e}{\gamma_d-o(1)}\right)
 \le 2+ 2N^{8/(11d)-c_{d,C}/\log\log N}. \tag{2}
$$
This is useful for $\bar e$ bounded strictly below $\gamma_d$. The right side follows by applying [the rational-input estimate](polynomial-rational-input.md) separately to the two images. Thus even average agreement with a single local comparison polynomial over a small band can imply an actual global restriction on the population. At polylogarithmic size (2) alone gives no contradiction, though the two-image description remains valid for the captured points.

## 2. A fixed point for each automorphism

Fix one nonexceptional $n$ and choose $z\ne0$ with $z^d+(a/z)^d=n/\lambda$. For $\zeta$ a primitive $d$-th root of unity the distinct roots of $f_1(T)-n$ are
$$
 x_i=\zeta^i z+\zeta^{-i}a/z,\qquad i\in\mathbb Z/d.
$$
Distinctness follows since equality for different indices would give $z^{2d}=a^d$, an excluded value. In particular $x_{i+d/2}=-x_i$. The field $\mathbb Q(z,\zeta)$ is Galois since it contains all roots $\zeta^i z,\zeta^i a/z$ of the quadratic in the $d$-th power. Each automorphism sends $\zeta$ to $\zeta^c$ and $z$ to $\zeta^b z$ or $\zeta^b a/z$. It acts on the indices by
$$
 i\longmapsto ui+t,\qquad (u,t)=(c,b)\ \text{or}\ (-c,-b).
$$
The image group $G_n$ has size at most $d\varphi(d)$.

Suppose **every** element fixes some index. There are no nonzero translations, so projection onto the multipliers is injective. In particular the group is abelian. If its multiplier subgroup is cyclic then a generator fixes a common index, giving an actual rational root. This covers $d=2,4$.

For $d\ge8$ the multiplier subgroup projects onto $(\mathbb Z/d)^\times/\{\pm1\}$, by surjectivity of restriction to the cyclotomic field. This quotient is cyclic of order $d/4$, since $5$ has order $d/4$ and generates the subgroup $1\bmod4$ (use $v_2(5^{2^s}-1)=s+2$ by induction). A proper subgroup surjecting to the quotient is cyclic, so only the full unit group remains. Change origin to an index fixed by the element with multiplier $-1$. Commuting with $i\mapsto-i$ gives $2t=0$ for every element. Now $t$ is either zero or $d/2$, and the choice defines a sign character of the unit group trivial on $-1$. If trivial it gives a common fixed index. Otherwise this is the unique nontrivial character of the cyclic quotient, equal to $+1$ on $\pm1\bmod 8$ and $-1$ on $\pm3\bmod 8$. On each field automorphism it is also the character of $\sqrt2=\zeta_8+\zeta_8^{-1}$ since $u=\pm c$. The root at the new origin therefore transforms in exactly the same way as $\sqrt2$. Its quotient by $\sqrt2$ belongs to $\mathbb Q$.

Conversely, an ordinary rational root suffices. For a root in $\sqrt2\,\mathbb Q$ and $d\ge8$, choose that root as the origin. An element acting by a minus sign on it has $t=d/2$ and $u\equiv\pm3\bmod8$. Thus $\gcd(1-u,d)\le4$ divides $d/2$, and $(1-u)i=t$ has a solution. All other elements fix the origin. This proves that the fixed-point condition is equivalent to membership in the indicated union for $d\ge8$, and to membership in the first image for $d=2,4$.

The proportion of elements with no fixed point, if nonzero, is at least $1/d$. Indeed if the translation subgroup has order $h\ge2$ then its $h-1$ nonidentity elements have no fixed point, among at most $h\varphi(d)$ group elements. Use $\varphi(d)=d/2$. For trivial translation subgroup one such element already gives at least $1/\varphi(d)$. For $d=2,4$ only $f_1(\mathbb Q)$ is used in (1). Membership in the second image alone need not imply local solubility in these degrees.

## 3. Uniform prime estimate under GRH

Here are details avoiding any assumption about zeros of higher-dimensional Artin functions. For a separable rational polynomial of fixed degree $d$ and coefficient heights $\le N^{O_{d,C}(1)}$, the proportion of primes of $\mathcal P$ at which it has no field root is
$$
 \frac{\#\{g\in G_n:\operatorname{fix}(g)=0\}}{|G_n|}
 +O_{d,C}\left(\frac{L\log Y}{\sqrt Y}\right),\qquad L=\log(2N), \tag{3}
$$
where $G_n$ here denotes the actual permutation Galois group. We assume GRH for the Dedekind zeta functions of the finitely many number fields used for each polynomial below. For uniformity over all candidates one can assume this for all number fields of degree at most $d!$.

Clear denominators and rescale the variable by the leading coefficient to make the polynomial monic integral, excluding primes dividing these scaling factors. The resulting algebraic integer roots have all conjugates of absolute value $N^{O_{d,C}(1)}$. If $r_p$ is the number of roots modulo $p$, interpolate $1_{r_p=0}$ by a polynomial of degree $d$ on $\{0,\ldots,d\}$. For each positive moment $s\le d$ consider the $G_n$-orbits of ordered $s$-tuples of roots with repetitions. For a representative tuple take its field of definition, of degree the orbit size and at most $d!$. A linear combination with bounded integer coefficients separates all distinct tuples in this orbit by the same finite-grid argument as [§4 of the uniform cost proof](polynomial-uniform-cost.md). The resulting primitive algebraic integer has monic minimal polynomial of height $N^{O_{d,C}(1)}$. Its nonzero discriminant is bounded by the same type of expression, so the field discriminant is also bounded by it.

Except at primes dividing the scaling factors or the finitely many polynomial discriminants (including that of the monic original), the number of field-rational tuples in each orbit equals the number of degree-one prime ideals above $p$ of the representative field. Indeed the roots stay distinct, Frobenius acts on their reductions, and the chosen linear combination identifies each orbit with the conjugates of the primitive integer compatibly with Frobenius. The discriminant exclusion ensures the order generated by that integer is maximal at $p$, so its simple roots there count the degree-one ideals. The exceptional primes have total logarithm $O_{d,C}(L)$.

Apply [Grenié–Molteni, Theorem 1.1](https://arxiv.org/pdf/1312.4463#page=2) with $T=\max(5,\sqrt x)$ to each field and $\mathbb Q$. At $x\asymp Y$ the prime ideal sum differs from the rational prime sum by $O_{d,C}(\sqrt Y L\log Y)$, using $\log Y\le L$ for large $N$. Terms of norm a higher rational prime power cost $O_d(\sqrt Y\log^2 Y)$. Removing exceptions and partial summation therefore give an average of $1+O_{d,C}(L\log Y/\sqrt Y)$ degree-one ideals per rational prime for each orbit. Summing proves that the $s$-th moment is the number of tuple orbits up to the stated error. By Burnside this main term is the group average of the $s$-th power of the fixed count. Interpolation gives (3). Since every nonexceptional root is simple, field and prime-square membership agree at all but the same negligible set of primes. Applying §2 now gives (1).

The $o(1)$ estimate in the first line of (1) does not need GRH. At good primes the Frobenius permutation belongs to the group in which every element has a fixed index. Only the second line requires the uniform lower bound for primes detecting the missing image.

## 4. A consequence at the sharp local cost

Suppose the comparison in [the entropy estimate (3)](polynomial-uniform-cost.md) attains $2\log_2(4/3)+o(1)$ for an actual set of unbounded cardinality at fixed degree on this band, with the **original single polynomial law** and no prime-dependent scaling. The gap there forces the Dickson family. For uniform vertex weights even finite relative entropy alone implies all occupied classes lie in the polynomial image modulo every tested $p^2$. Thus $\bar e=o(1)$ and, in fact, all but at most two outputs belong to $\mathcal I$ for large enough $N$, by (1). For a more robust statement put $\nu_p$ equal to the uniform vertex law reduced modulo $p^2$. The average mass it gives to the complement of the local image is at most the average total variation distance from *any* comparison laws supported there. Hence the same conclusion for all but $o(|A|)+2$ vertices holds whenever that average distance tends to zero. This last assertion needs one common bounded-height Dickson polynomial, but allows a different law inside its local image at each prime.

## 5. A squarefree diagonal where the second image is necessary

Let
$$
 f(X)=\tfrac12D_8(2X,1)=128X^8-256X^6+160X^4-32X^2+1,\qquad n=577.
$$
The integer $577$ is prime by trial division through $23$, so $2n$ is squarefree. Direct factorization gives
$$
 f(X)-577=32(X^2-2)(X^2+1)(4X^4-4X^2+9).
$$
There is no rational root, since the quartic is $(2X^2-1)^2+8$. Yet there is a root modulo every prime square. At $2$ the factor $32$ suffices. At odd $p$ with $2$ or $-1$ square, lift a simple square root. In the remaining case $-2$ is square, so take $h^2=-2\bmod p^2$ and $X=1+h/2$. Then $2X^2-1=2h$ and the quartic vanishes. The rational parameter of the second image is $T=2$, since $f(\sqrt2)=577$. This example concerns membership for one value and makes no large-set claim.
## 6. Only two low-degree zeta functions per missing candidate

The independent audit session supplied a more economical assumption for (1)–(2) than for the full formula (3). For each missing candidate let $M_0$ be the splitting field with the affine group $G_n$, and let $T$ be the translation subgroup. If $|T|\ge2$, take the nested normal subgroups $J=T$ and $J'=2T$. Both are cyclic, and the difference $J\setminus J'$ consists of fixed-point-free translations. The index of $J'$ in $G_n$ is at most $2\varphi(d)=d$. If $T$ is trivial, $G_n$ is abelian of order at most $\varphi(d)$. Choose an element $g$ fixing no point and use $J=\langle g\rangle$, $J'=\langle g^2\rangle$. These have index two in one another, and all odd powers of $g$ have exactly the same fixed set, since its order is a power of two.

In both cases the primes splitting completely in $M_0^J$ but not in $M_0^{J'}$ detect a missing image. Their density is at least $1/d$, by subtracting the reciprocals of the degrees. The same holds in the test interval up to $o(1)$ assuming GRH only for the two indicated Galois fields of degree at most $d$ per candidate (and one can use the ordinary prime number theorem for the main term). Indeed at unramified primes, for a Galois field, dividing the number of degree-one prime ideals by its degree gives the complete splitting indicator. Both logarithmic discriminants are $O_{d,C}(L)$ by the discriminant tower formula and the bounded-coefficient primitive element argument of §3 applied to the full root tuple. Thus the same prime ideal estimate proves the lower bound. This version does not assert (3) for arbitrary polynomials.

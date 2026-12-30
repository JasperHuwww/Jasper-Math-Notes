# Sharp local cost for every polynomial over the rationals

2026-12-27. Local research draft for the question in [the polynomial handoff](HANDOFF-Cpoly-open.md). The argument below addresses R1–R4 for the sharp upper constant and gives the equality cases. It does not give the proposed numerical second-best bound of 1.02. It makes no inference of independence between primes on a short interval.

## 1. Result

Fix $f\in\mathbb Z[X]$ of degree $d\ge1$. Write $c_p$ for the largest fraction of inputs modulo $p^2$ whose outputs belong to a set disjoint from its negative, and $b_p=-\log_2 c_p$. Take prime averages after omitting finitely many bad primes, including any with $c_p=0$. Such a zero already prevents a set satisfying all the local conditions. Then
$$
 \boxed{d\lim_{Y\to\infty}\frac1{\pi(Y)}\sum_{p\le Y}^{\rm good} b_p
       \ \ge\ 2\log_2(4/3).} \tag{1}
$$
Equality holds precisely for
$$
 f(X)=\lambda D_{2^j}(X-u,a),\qquad
 j\ge1,\quad \lambda,a\in\mathbb Q^\times,\quad u\in\mathbb Q,\tag{2}
$$
among the integral polynomials. Here $D_n(z+a/z,a)=z^n+(a/z)^n$. Thus the local constant $C^*_{\rm poly}$ of [P1–P12](sp-star-polyfamilies.md) is exactly $1/(2\log_2(4/3))$. Even over $\mathbb Q$ one must allow the parameter $a$ to vary. An arbitrary additive constant on the **output** is not a symmetry.

For a polynomial outside (2) we obtain the uniform strict inequality
$$
 d\,\lim \operatorname{avg}_p b_p\ \ge\ \frac{1.152}{2\log 2}
 >2\log_2(4/3).
 \tag{3}
$$
Here and below $\log$ without a subscript is natural. In fact $4\log(4/3)<1.152$, for example by truncating the alternating series for $\log(1+1/3)$ after its fifth term. The limiting process keeps $f$ fixed.

## 2. Passing from primes to permutations

Let $v$ be transcendental, $\Omega$ the splitting field of $(f(T)-v)(f(T)+v)$ over $\mathbb Q(v)$, $K$ its field of algebraic constants, $G$ its arithmetic Galois group and $G_0$ the geometric subgroup fixing $K$. Write $X,Y$ for the root sets of $f(T)=v,-v$ respectively. Both have size $d$. For $g\in G$ put $i(g)=|\operatorname{Fix}_X(g)|$ and $j(g)=|\operatorname{Fix}_Y(g)|$. For a coset $\sigma$ of $G_0$, let
$$
 m_\sigma=\mathbb E_{g\in\sigma}\min(i(g),j(g)),\qquad
 \phi(t)=-\log_2(1-t).
$$
The local law [P5](sp-star-polyfamilies.md) gives
$$
 \lim\operatorname{avg}_p b_p=\mathbb E_\sigma\phi(m_\sigma/2). \tag{4}
$$
Here is a derivation using only finitely many curve counts for each fixed polynomial.

* For a field value $w$, let $n(w)$ count the roots of $f(T)=w$ in $\mathbb F_p$. Away from $0$ and the at most $2(d-1)$ critical values of either sign, all roots lift uniquely to any given output lift. The optimal choice takes the larger side in each opposite pair. The exceptional field values account for only $O_d(1/p)$ of the inputs. Hence $1-c_p=(2p)^{-1}\sum_w\min(n(w),n(-w))+O_d(1/p)$.
* Interpolate $\min(s,t)$ as a polynomial on $\{0,\ldots,d\}^2$. For the monomial $s^a t^b$ use the cover over $v$ of ordered tuples of $a$ roots from $X$ and $b$ roots from $Y$, allowing repetitions. Off the branch points it is finite étale. Its geometric components correspond to $G_0$-orbits on $X^a\times Y^b$, by splitting the generic fibre and taking orbits. The action on these orbits factors through $\operatorname{Gal}(K/\mathbb Q)$. For good $p$, the normalized count $p^{-1}\sum_w n(w)^a n(-w)^b$ equals the number of these components fixed by $\sigma_p=\operatorname{Frob}_p$ plus $O_f(p^{-1/2})$.
* For details of this last count one may choose a rational linear combination of the tuple coordinates separating all geometric generic tuples, avoiding finitely many proper hyperplanes. Its distinct values give a monic polynomial over $\mathbb Q(v)$, with the tuple coordinates recovered by interpolation. Clear denominators and exclude zeros of the discriminant and denominators. This gives a plane model with one absolutely irreducible factor per geometric orbit. All identities and distinct factors persist outside finitely many primes. Absolute irreducibility persists by [Stacks, §37.27](https://stacks.math.columbia.edu/tag/0553), or by closedness of the reducible locus in the space of homogeneous forms of fixed degree. Frobenius permutes the factors by reduction of coefficients. Outside the excluded fibres, rational points lie on fixed components only. Each such factor has $p+O_f(\sqrt p)$ points by [Aubry–Perret, p. 468](https://www.i2m.univ-amu.fr/perso/yves.aubry/ManuscriptaMathematica1995.pdf#page=2), with boundedly many points at infinity and in excluded fibres. The constant monomial is immediate.
* On a stable $G_0$-orbit the average number of fixed tuples under a coset is one by transitivity, and on an unstable orbit it is zero. This proves the claimed approximation with $m_{\sigma_p}$ by interpolation. Since each individual action of $G_0$ is transitive, $0\le m_\sigma\le1$. Applying $\phi$ causes only a bounded factor in the error. The ordinary prime-density [Chebotarev theorem, Lagarias–Odlyzko, Theorem 1.3](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=5) for the fixed constant field now gives (4).

If there are at least two arithmetic orbits on $X\times Y$, then $\mathbb E_G\min(i,j)\ge\mathbb E_G ij/d\ge2/d$. Using $\phi(t)\ge t/\log 2$ gives (3). Henceforth suppose $G$ is transitive on $X\times Y$.

## 3. Rectangles of fixed points

Fix a pair $(x,y)$ and let $H=G_x\cap G_y$. The simultaneous action on the two root sets is faithful. By extending $v\mapsto-v$ to the splitting field and then using pair transitivity we can interchange $X$ and $Y$ while normalizing $H$. In particular $|\operatorname{Fix}_X(H)|=|\operatorname{Fix}_Y(H)|=:r$.

The set of pairs with stabilizer **equal** to $H$ is
$$
 \operatorname{Fix}_X(H)\times\operatorname{Fix}_Y(H).
$$
Indeed containment implies equality by transitivity. The corresponding rectangles for conjugate subgroups partition the Cartesian product. Cutting by any one row shows $r\mid d$. Moreover
$$
 d\,\mathbb E_{g\in G}\min(i(g),j(g))
 =\mathbb E_{h\in H}\frac{d}{\max(i(h),j(h))}. \tag{5}
$$
To see this, expand $ij$ by its fixed pairs and average $d/\max(i,j)$ against that weight, with product zero when $ij=0$. All $d^2$ pair stabilizers have the same size $|G|/d^2$ and the same distribution of fixed counts.

Suppose first $H\ne1$, so $r<d$ by faithfulness. Put $s=1-r/d$ and let $U,V$ be the fractions of the $d-r$ letters outside the respective common fixed sets moved by uniform $h\in H$. They have the same mean $\mu\ge1/2$. For any two letters the probability of being moved together is at least the product of their individual probabilities, since two stabilizer subgroups $J,J'$ satisfy $|J\cap J'|/|H|\ge |J||J'|/|H|^2$. Consequently $\mathbb E UV\ge\mu^2$. With $w=\min(U,V)$ the integrand in (5) is $1/(1-sw)$.

If $r\le d/3$, (5) is at least $1+(2/3)\mathbb E UV\ge 7/6$, proving (3). The only other possibility for a proper divisor is $r=d/2$.

## 4. The half-size case

Here is the quantitative estimate needed when $r=d/2$:
$$
 \mathbb E\frac{w}{2-w}\ge \frac{19}{125}=0.152 . \tag{6}
$$
Write $z=\max(U,V)$. Use the exact nonnegative remainder
$$
 \begin{aligned}
 R&=25\frac w{2-w}-19UV+U+V\\
  &=(1-z)\left(25\frac w{2-w}+w\right)
      +z\frac{2(3w-1)^2}{2-w}.
 \end{aligned}
$$
Thus $R\ge13UV(1-U)(1-V)$ and $R\ge z(3w-1)^2$. Also
$$
 25\mathbb E\frac{w}{2-w}\ge19\mu^2-2\mu+\mathbb E R.
$$
At $\mu=1/2$ the quadratic gives $15/4$. If $\mu\ge 1/2+1/300$, its increase is at least $17/300>1/20$, enough for (6).

In the remaining case consider the $H$-orbits outside the common fixed sets. On each side the fraction $g$ of these letters in two-element orbits is at least $0.98$, since larger orbits contribute movement probability at least $2/3$. Each orbit of size two uses a nontrivial homomorphism $\chi:H\to\{\pm1\}$. Combine equal characters, assigning weight $a_\chi$ equal to the fraction of all outside letters on the first side using this character. Write $b_\chi$ on the other side. Thus each weight sum is $g$ and the sums of squares agree by the interchange symmetry. Put $D=g^2-\sum a_\chi^2$.

For two independent uniform outside letters on the first side, the probability of different movement indicators for fixed $h$ is $2U(1-U)$. Restricting to letters with different nontrivial characters gives
$$
 2U(1-U)\ge\sum_{\chi\ne\psi}a_\chi a_\psi\,1_{\chi\psi(h)=-1},
$$
where $\chi\psi(h)$ denotes $(\chi\psi)(h)$. The analogous statement holds on the other side. Two nontrivial sign characters are simultaneously negative with probability at least $1/4$, even if identical. Multiplication and averaging yield
$$
 \mathbb E R\ge 13\,D^2/16 .
$$
If $\mathbb E R<1/20$ this forces $D<1/4$. Hence on each side some character has weight at least $(g^2-D)/g>0.70$. With probability at least $1/4$ both of these characters are negative. Then $z\ge w>0.70$ so $\mathbb E R\ge 0.70(3\cdot0.70-1)^2/4>1/20$, a contradiction. This proves (6). Inserting (6) in (5) and using (4) proves (3) whenever the pair stabilizer is nontrivial.

## 5. The regular action at infinity

It remains to consider $H=1$. Then $|G|=d^2$, and the identity is the only element fixing a pair. The case $d=1$ has $m_\sigma=1$ and satisfies (3). Suppose $d\ge2$.

Write $c$ for the leading coefficient. Use a formal parameter $t$ with $v=ct^{-d}$. There is a unique Laurent series $L(t)=t^{-1}+O(1)$ over $\mathbb Q$ with $f(L(t))=ct^{-d}$, by solving for $tL(t)$ at the simple root $1$. For a primitive $2d$-th root $\zeta$, the roots are $L(\zeta^i t)$, with even exponents for $X$ and odd for $Y$. The automorphisms $t\mapsto\zeta^2t$ fixing the coefficients and $\zeta\mapsto\zeta^u$ fixing $t$ induce in $G$ the simultaneous translations by $2$ and the multipliers by $u\in(\mathbb Z/2d)^\times$. These operations preserve the generated splitting field and are faithful on the displayed roots.

If $d=2^j m$ with $m>1$ odd, choose $u\equiv1\bmod 2^{j+1}$ and $u\equiv-1\bmod m$. This nonidentity multiplier fixes exponents $0,m$, a forbidden pair. Thus $d$ is a power of two. There are exactly $d$ multipliers and they exhaust the stabilizer of the letter with exponent zero, which has order $d$. In particular $G$ is a 2-group.

For an element fixing a letter on one side, conjugate to the multiplier picture there (interchange the actions if needed). On that side the number fixed is $\gcd(u-1,d)$, either $d$ or at most $d/2$. In the former case the order of the element is at most two, since $u=1$ or $1+d$ modulo $2d$. On the opposite side **all cycles have the full order** of this element, since a smaller power fixing a letter there would also fix the original letter.

## 6. The finite branch points

Use complex branch permutations for the same two polynomials. They generate $G_0$, and the product of the finite branch permutations is the inverse of the one at infinity for compatible choices of loops. These are the standard monodromy facts for a Galois cover of the sphere, see [Zieve, Theorem 1.2](https://websites.umich.edu/~zieve/seminar.pdf#page=1). Passing to complex constants gives the geometric group. The cycle lengths at a finite value are the multiplicities of its preimages, by the local power map in a complex coordinate. On the first side the sum of the indices (degree minus number of cycles) at finite points is $d-1$, by counting zeros of $f'$. The index on the second side at $b$ equals the first-side index at $-b$.

At any finite branch point in the joint cover, one side has no fixed letter by regularity. Its index is at least $d/2$. Consequently there is at most one value $b$ on the first side with index at least $d/2$, and the entire finite joint branch locus is contained in $\{b,-b\}$. There is at least one such value since $d\ge2$. If $b=0$, there is just one finite branch point and $G_0$ is cyclic of order $d$, generated by the inertia at infinity.

Otherwise at $b$ the second side has index at most $d/2-1$ and hence a fixed letter. Let $m$ be the order of the inertia generator. By §5 the first side has index $d-d/m$, so the second side has index at most $d/m-1$. If $m\ge4$ this index is less than $d/4$, forcing more than $d/2$ fixed letters on that side. By §5 this would imply $m\le2$. Thus $m=2$, since all orders are powers of two. The same holds at $-b$. The geometric group is generated by two involutions whose product has order $d$, hence has order $2d$ (the normal cyclic subgroup generated by the product has index two, also when $d=2$).

In this regular case the only coset contributing to (4) is $G_0$ itself. Its probability is $|G_0|/d^2$ and $m_{G_0}=d/|G_0|$. For $|G_0|=d$ the left side of (1) is one. For $|G_0|=2d$ it is $2\log_2(4/3)$ as required.

## 7. Equality and the Dickson parameter

In the two-involution case one fibre of $f$ above $\{b,-b\}$ consists of $d/2$ double roots and the other has two simple roots $\alpha,\beta$ and $(d-2)/2$ doubles. These account for all critical points. Comparing roots and leading terms gives
$$
 (X-\alpha)(X-\beta)f'(X)^2=d^2(f(X)^2-b^2).
$$
The pair $\{\alpha,\beta\}$ is Galois invariant by its description, so $u=(\alpha+\beta)/2$ and $a=(\alpha-\beta)^2/16$ are rational and $a\ne0$. Differentiate, cancel $2f'$, and put $F(T)=f(T+u)$. Then
$$
 (T^2-4a)F''(T)+T F'(T)=d^2 F(T).
$$
The unique monic polynomial solution of degree $d$ is $D_d(T,a)$. Indeed the substitution $T=z+a/z$ changes the operator on the left into $(z\,d/dz)^2$, and the recurrence $D_0=2,D_1=T,D_{k+1}=TD_k-aD_{k-1}$ gives the required Laurent identity. Uniqueness follows by looking at the leading term of a nonzero difference of degree less than $d$. This proves necessity in (2).

Conversely take (2). Translation and nonzero scaling may be removed by changing coordinates and the parameter $v$. With $v=z^d+(a/z)^d$ the two root lists are
$$
 \zeta^i z+\zeta^{-i}a/z,\qquad i\bmod 2d,
$$
again distinguished by parity. The field $\mathbb Q(\zeta,z)$ has degree $2d\varphi(2d)=2d^2$ over $\mathbb Q(v)$, by the degree of the rational function and independence of the constant field. The nontrivial involution $(\zeta,z)\mapsto(\zeta^{-1},a/z)$ fixes all roots. Hence $|G|\le d^2$. The translations and multipliers in §5 are transitive on pairs since every odd difference is a unit modulo $2d$. Thus $|G|=d^2$. Over algebraically closed constants the roots with exponents $0,1$ together recover $z,a/z$ by an invertible linear system. Therefore $|G_0|=2d$. The regular computation yields equality.

## 8. Scope

For a fixed polynomial this determines the optimal average local loss even when the allowed sides can be selected separately at every prime. It covers decomposable polynomials and degenerate joint splitting fields. Neither (4) nor (1) controls an arbitrary selection of integer indices in an interval beyond the level of exact CRT counting. In particular the statement does not classify general sparse sets, and the number of admissible values need not be the product of the local densities times the interval length. The [uniform polynomial image bound](polynomial-three-prime.md) is a different result with direct control of true sets and uniformity in varying coefficients.

## 9. Inputs and finite checks

One can dispense with general number-field Chebotarev in §2. The Laurent series at the start of §5 embeds the constant field in $\mathbb Q(\zeta_{2d})$ without a transitivity assumption, so the fixed-modulus prime number theorem suffices as in [the uniform version](polynomial-uniform-cost.md). A separate Codex session also pointed this out in its review of rows 291–295. [PolynomialSharpCost.lean](PolynomialSharpCost.lean) checks four inequalities or identities of §§3–4 under the stated numerical inputs. [The finite tests](code/check_polynomial_sharp.py) include generated groups in degrees 2–4 and the two-orbit movement estimate. Neither verifies the whole argument.

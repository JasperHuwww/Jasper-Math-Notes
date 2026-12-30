# Quartic sampling in a bounded primary group

[PROOF mod LIT, provisional.] This is a separate restriction lemma. It does not use a three-direction inverse theorem. Fix $p\ge5$, $n=p^a$ with $a$ fixed and $R=\mathbb Z/n$. All groups below are finite abelian groups killed by $n$, made into $R$-modules, with no freeness assumption. For use below, normalize circle polynomials of degree at most four by subtracting a constant and identify their values with $R$ by division by $n$. As in [phase descent §2](phase-descent.md), their homogeneous parts are diagonals of multiadditive maps. Thus they compose with affine maps and satisfy the ordinary degree bounds on differences.

The statement of [quartic sampling §1](quartic-sampling.md) holds with these groups replacing the field spaces. Formal primitive steps continue to be measured modulo $p$. Coefficients and auxiliary matrices use $R$. The proof has two additional requirements, a sampler with extremely few bad translates and a uniform bound for the size of polynomial supports containing a typical point.

## 1. Sampling on extensions

For any $C,\epsilon>0$, any $g:Y\to[0,1]$ fixed before sampling, and $T:R^r\to Y$ given by $r$ independent uniform columns, with probability tending to one uniformly in $Y,g$,
$$
     \Pr_{t\in Y}\left\{\left|\mathbb E_b g(t+Tb)-\mathbb E g\right|
                                          >\epsilon\right\}
                         \le p^{-Cr}.                              \tag{1}
$$
The field case is [quartic sampling §2](quartic-sampling.md). Induct on $a$. Split the columns into two lists of lengths $\lfloor r/2\rfloor,\lceil r/2\rceil$. Use in the first list only coefficients divisible by $p^{a-1}$, so the resulting random map $T_0$ has independent uniform columns in $H=p^{a-1}Y$. Use the other columns unrestricted as $T_1$. Put $B=Y/H$ and $g_0=\mathbb E(g\mid B)$.

By the field assertion at tolerance $\epsilon/10$ and exponent $10(C+1)$, with probability tending to one in $T_0$, the fraction of bad cosets in $B$ tends to zero. Here a coset is bad if more than fraction $p^{-3(C+1)r}$ of its offsets fail to approximate its coset mean at that tolerance using $T_0$. This follows by averaging the uniform field failure bound over cosets and applying Markov. Fix this $T_0$. The projection of $T_1$ to $B$ uses independent uniform columns. Apply induction to both $g_0$ and the indicator of the bad cosets at tolerance $\epsilon/10$ and exponent $10(C+1)$. The domain can be reduced modulo $p^{a-1}$ on that quotient. Outside a fraction $2p^{-3(C+1)r}$ of starting cosets, the averaged coset mean is correct up to $\epsilon/10$ and the sampled fraction of bad cosets is at most $2\epsilon/10$.

For any $T_1$, the mean over the full starting offset $t$ of the probability of landing on an exceptional offset **of a good coset** after $T_1$ is at most $p^{-3(C+1)r}$ by translation. Markov makes this probability at most $\epsilon/10$ except on at most fraction $(10/\epsilon)p^{-3(C+1)r}$. Thus averaging with the restricted first list and the unrestricted second has error at most $\epsilon/2$ apart from the combined exceptional set. Finally average over all translates of this smaller coefficient subgroup inside the full domain. By translation and Markov the fraction of offsets with error above $\epsilon$ is at most $2(2+10/\epsilon)p^{-3(C+1)r}/\epsilon$, proving (1). The induction does not require independence of the errors on different cosets.

The $U^3$ version of the third bullet of quartic sampling §2 follows with the same four-block proof. A uniform coefficient vector in $R^l$ is primitive except with probability $p^{-l}$, and a primitive list takes a uniform linear combination of independent uniform columns. Use independent blocks for the three increments and (1) on the remaining block. As before the required input norm is independent of $C$.

## 2. Supports through a root

In coordinates on $R^r$, any list of $b$ polynomial equations of degree $\le d\le 4$ modulo $n$ has an indicator which is an $\mathbb F_p$ polynomial of degree at most
$$
                         b\,a(p-1)d p^{a-1}                         \tag{2}
$$
in the digits of its inputs. To see this, substitute base-$p$ digits in each polynomial. Lift coefficients to nonnegative integers. Each resulting integer polynomial $P$ is a sum of monomials of degree at most $d$ with nonnegative integer coefficients. Its $j$th output digit is $\binom{P}{p^j}\bmod p$ by the binomial theorem in characteristic $p$. Expand by the binomial sum rule across all monomial copies, repeating coefficients. For a monomial $M$ and $h>0$ the expression $\binom M h\bmod p$ on digit inputs depends on at most $d$ digits, so has degree at most $d(p-1)$. A sharper bound $dh$ follows by using the falling factorial for $h<p$ and the preceding variable bound otherwise. Thus the digit has degree at most $dp^j$. The zero tests of all digits give (2). The bound is additive over a list of equations of different degrees. A nonempty solution set has density at least $p^{-D}$ for a digit degree bound $D$, by the leading coefficient argument of quartic sampling §5.

For $A\subset R^r$ and fixed $b,d,\zeta>0$, all but $\zeta |R|^r$ roots in $A$ have the property that **every** such system satisfied there has solutions in $A$ of density at least some $\gamma>0$ in $R^r$. Use the isolation proof in quartic sampling §2, now restricting to an affine map from $R^h$ and testing only the $p^h$ input points with digits in $\{0,\ldots,p-1\}$ and all higher digits zero. Each pair of these input points has primitive difference, hence pairwise independent uniform images using an independent uniform offset. The pulled-back equations are still ordinary degree-at-most-$d$ polynomials modulo $n$. On the tested points their indicators have dimension at most $\binom{h+D}{D}$ over the field by (2). Choose $h$ with this below $\zeta p^h/2$ and $\gamma=1/(2p^h)$. This proves the claimed property. It is the root assertion for **systems over $R$**, so it is preserved by translating $A$ even though a digit polynomial need not keep its ordinary digit degree under an arbitrary digit recoding.

## 3. Implementation on a chart

Here are all changes to [quartic sampling §§3–6](quartic-sampling.md).

* Coefficient columns are uniform in $R^l$. A list independent modulo $p$ has a unit minor, hence maps $Y^l$ onto the desired power of $Y$ for every $R$-module $Y$. This applies to both $W$ and $K$. Rank error bounds using $p$ are unchanged. The number of equations in (3) there is at most $R_0=Nb n^{2l+2k_0}$. These are polynomial equations of difference degree at most three in the tuple $y$. Take the root property of §2 on the sample at $b=R_0,d=2$. This applies after subtracting their seed values, since their dependence on the sample variable then has degree at most two.
* For (2) there use [phase descent](phase-descent.md) at $k=2$ or [Candela, González-Sánchez and Szegedy, Theorem 1.9](https://arxiv.org/pdf/2311.13899#page=4). The factor readings are quadratics with values in $R$. In the sampler target for the uniform residual use $\tau n^{-q_s}$ in place of $\tau p^{-q_s}$. This accounts for the coarse weight's absolute Fourier sum. Equations equal to zero modulo $n$ still have absolute character cost one each. The uniformity norm and samples are on $R^r$.
* The copying trick uses eight matrices over $R$, evaluated at the same nonempty subset sums. The degree-eight bound as a **difference** polynomial of these matrices follows by substituting the linear and bilinear corrections into each multiadditive term. The eight toggles and vanishing eighth difference of the first difference are valid, including when $p\le8$. The bounded list of coarse readings is enforced for every $K^l$ translation on the seed.
* At the offset step impose the extra constraints (8) of quartic sampling. Testing them on the $l k_0$ module generators suffices. The polynomial equalities of translated coarse readings along the sample still cost one quadratic and $r$ linear constraints per reading. Thus the density lower bound in (7) there may be replaced by
$$
          p^{-a(p-1)p^{a-1}[3R_0+Nq_*(r+2+lk_0)]}.
$$
Indeed on presenting $W^l$ by any free $R$-module the equations pull back to ordinary polynomials of the indicated degrees and have a common root. Apply (2) and uniformity of the quotient map. Choose $C$ in (1) to beat this exponent with margin $r$ for all large $r$. This choice still comes after quadratic regularization.
* The offset law augmented by the polar constraints remains $K^l$-invariant. The root property applies to all surviving $D_t$ because their equations are quadratic in the sample variable over $R$. All $U^3$ and mean errors and the extra count transfer use the same estimates as in the field case, with §1 supplying the exceptional fractions. The rank error for extra counts is charged before applying the fixed domination bound.

This proves the restriction lemma. In particular no freeness of the new submodule is needed in later passes. The large constants in the proof depend on the fixed precision $a$.

## 4. Arithmetic checks

The [checker](code/check_codex_phase_descent.py) tested 8,880 binomial digit identities, 3,026 low-digit pairs with the required primitive differences for distinct points and twelve image laws on modules with two different cyclic lengths. These checks do not prove the uniform sampling estimates.

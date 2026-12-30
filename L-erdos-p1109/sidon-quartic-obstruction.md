# A diagonal-preserving obstruction with private factors on every pair

2026-12-27. Local unconditional construction for testing Stage IV. The polynomial is the fourth Dickson polynomial with varying parameter. The use of a splitting family is related to [the old power barriers](barriers.md) and [the polynomial notes](sp-star-polyfamilies.md). Here the construction keeps squarefree doubles, four additional simultaneous conditions, and an arbitrarily large population relative to powers of the logarithm. It is **not** a counterexample to Erdős #1109.

## 1. Statement

For all sufficiently large $N$ there exists $B\subseteq [1,N]$ with $|B|\ge\exp(c\sqrt{\log N\log\log N})$ for an absolute $c>0$, satisfying:

1. $B$ is Sidon and every $2b$ is squarefree.
2. At every prime $p$, its occupation modulo $p^2$ is at most half.
3. For every odd $p\equiv3,5\bmod8$, **no** sum of two elements of $B$ is even divisible by $p$. At $p=2$ every sum has valuation one.
4. Every unordered off-diagonal sum has a private odd prime of exponent one on **all of $B$** in the sense of [the private-prime note](sidon-private-primes.md). These primes can be taken larger than $X^6$, with $X\asymp |B|\log |B|$ as below.
5. For each fixed $\xi>0$, the construction can be chosen so that no prime $p>X^{2+\xi}$ has $p^2$ dividing any pair sum.
6. For every fixed $k>1$ and any fixed number of adjacent dyadic bands at $y=(\log N)^k$, the endpoint cap (1) of [the sampling note](sidon-distinct-endpoints.md) holds with $a=0$ and some fixed $c_0>0$ throughout the bands. One may also take a Sidon subpopulation of size $\lceil y^2\rceil$ retaining that cap for these bands and all previous exclusions (with the original thresholds in 4–5).

No assertion of general off-diagonal squarefreeness is made for the odd primes $p\equiv1,7\bmod8$ below the cutoff in 5. Their absence from item 3 is essential to this test.

## 2. Polynomial identities and the common parameter

Take an integer $T=\lfloor\sqrt{N/10}\rfloor$, $X=\exp(\sqrt{\log T\log\log T}/100)$, $Z=X^6$, and let $\mathcal X$ be the primes $x\in[X/2,X]$ with $x\equiv1\bmod8$. For an integer $T\le a\le2T$ set
$$
 F_a(x)=x^4-4ax^2+2a^2=(x^2-2a)^2-2a^2=2(a-x^2)^2-x^4.
$$
All values are positive, at most $N$, odd, and congruent modulo 4 for fixed $a$. They are distinct since for $x\ne y$
$$
 F_a(x)-F_a(y)=(x^2-y^2)(x^2+y^2-4a).
$$
For any $x,y$ including $x=y$,
$$
 P_{x,y}(a)=F_a(x)+F_a(y)=(2a-x^2-y^2)^2-2x^2y^2 . \tag{1}
$$
An odd prime dividing (1) must divide $xy$ or have 2 as a quadratic residue. All prime factors of $xy$ are $1\bmod8$, proving item 3 by the supplementary law for 2. At $p=2$ use the common odd class modulo 4. For odd $p$, all $F_a(x)$ lie in the translate $u-2a^2$ of the squares modulo $p^2$. There are $1+p(p-1)/2\le(p^2-1)/2$ such squares. This proves item 2.

There are $\asymp X/\log X$ input primes by the prime number theorem in a fixed progression. For each fixed $x$, a positive proportion of $a$ give squarefree $F_a(x)$ uniformly. Indeed a prime square divisor has prime at most $3T$, and the prime 2 is excluded. For odd $p\ne x$ the polynomial in $a$ has at most two roots modulo $p^2$ by (1) at $y=x$ and the unit square-root bound. At $p=x$ only $a\equiv0\bmod x$ can contribute. A union bound costs at most
$$
 2(T+1)\sum_{n\ge3}n^{-2}+O(\pi(3T)+T/x+1)
$$
parameters. The leading coefficient is less than one, and the error is $o(T)$. Thus the expected number of squarefree values over uniform $a$ is $\gg|\mathcal X|$. We next remove $o(T)$ parameters to obtain the properties needed on every pair simultaneously. Such deletions cost $o(|\mathcal X|)$ in this expectation.

## 3. Large prime squares for all the pairs

It suffices to take $0<\xi\le1$ and put $Y=X^{2+\xi}$. Fix $x,y\in\mathcal X$. For $Y<p\le T^{2/3}$ there are at most two roots modulo $p^2$ as above. Thus the proportion of parameters with an offending prime in this range is $O(Y^{-1}+T^{-1/3})$.

For $p>T^{2/3}$ with $p^2\mid P_{x,y}(a)$, put $D=P_{x,y}(a)/p^2\ll T^{2/3}$ and $z=2a-x^2-y^2$. Then
$$
 z^2-Dp^2=2x^2y^2=:h,\qquad 0<z\le4T .
$$
For any fixed $D\ge1$ there are $O(h^2\log T)$ positive integer solutions $(z,v)$ of $z^2-Dv^2=h$ in this range. Indeed group by $(z,v)$ modulo $h$. In one group, the ratio of two distinct values $z+v\sqrt D$ in decreasing order is $u+w\sqrt D$ with integer coefficients, by multiplying by the conjugate of the smaller value and dividing by $h$. Its conjugate is its inverse. The ratio exceeds one and its arithmetic mean with its inverse is an integer greater than one, so the ratio exceeds two. All values lie between 1 and $8T$. This geometric spacing also works when $D$ is a square.

Summing over $D$ costs $O(T^{2/3} X^8\log T)$ parameters per pair in the last range. Since there are fewer than $X^2$ pairs, the total exceptional fraction in both ranges is
$$
 O(X^{-\xi}+X^{10}T^{-1/3}\log T)=o(1).
$$
Consequently all remaining parameters satisfy item 5 for every pair, including doubles.

## 4. Ensuring a large factor simultaneously

For each fixed pair, if all prime factors of $P_{x,y}(a)$ are at most $Z$, then $P_{x,y}(a)/2$ is odd, $\gg T^2$ and has an odd divisor
$$
 T^{1/4}\le d\le T^{1/4} Z
$$
all of whose prime factors are at most $Z$. Multiply the factors one by one up to the first crossing of $T^{1/4}$. For each such odd $d$, the number of roots of (1) modulo $d$ is at most $xy\,2^{\omega(d)}$. At a prime power $\ell^e$ put $j=v_\ell(xy)$. If $e\le2j$ the root must vanish to order $\lceil e/2\rceil$ in the variable $2a-x^2-y^2$, costing at most $\ell^j$ possibilities. Otherwise divide by $\ell^{2j}$ and use the at most two unit roots with at most $\ell^j$ lifts each. Multiply by CRT.

The fraction of such parameters for a fixed pair is therefore bounded by
$$
 \ll X^2\sum_{\substack{d\ge T^{1/4}\\ P^+(d)\le Z}}{2^{\omega(d)}\over d}
 \ll X^2 \exp\left(-{\alpha\log T\over4}+ O((\log T)^{1/4}\log\log Z)\right).
$$
The interval count uses $d<T$, and the final bound is Rankin's trick with $\alpha=(\log\log T)/(4\log Z)$, as suggested by the independent audit session. Indeed the Euler product for the enlarged sum is
$\prod_{p\le Z}(1+2/(p^{1-\alpha}-1))$.
Its logarithm is $O((\log T)^{1/4}\log\log Z)$ by $p^\alpha\le (\log T)^{1/4}$, $\alpha<1/2$ and $\sum_{p\le Z}1/p\ll\log\log Z$. This last elementary bound follows also by partial summation from the prime number theorem.

The union over all pairs costs $o(1)$ since $\alpha\log T/4=(10000/96)\log X$ while the Euler product has logarithm $o(\log X)$. For each remaining $a$ every pair sum has some prime divisor $p>Z$, to exponent one by §3. Choose such an $a$ also yielding $\gg |\mathcal X|$ squarefree values by §2. Keep precisely the corresponding inputs and let $B$ be the set of their values. All doubles are now squarefree.

## 5. Why each large factor is private

Write $s=x^2+y^2,\ v=xy$, and use $s',v'$ for another unordered pair, permitting a double. If $p>Z$ divides both sums, the unit $v$ gives a square root of 2 modulo $p$ and the same root up to sign occurs in the second relation. Therefore
$$
 p\mid(s-s')^2-2(v\pm v')^2
$$
for one choice of sign. The integer on the right has absolute value $\le12X^4<p$. If it vanishes then $s=s'$ and $v=v'$ by irrationality of $\sqrt2$ and positivity, so the unordered pairs coincide. If instead $p$ divides $F_a(u)-F_a(w)$ for distinct inputs, we have $4a\equiv u^2+w^2\bmod p$ by the difference identity. Substitution would imply
$$
 p\mid (u^2+w^2-2s)^2-8v^2,
$$
again a nonzero integer of size $O(X^4)<p$. This proves privacy. Two equal sums from distinct unordered pairs are excluded, so $B$ is Sidon. In fact the large factors of the doubles also furnish private factors. The same choice of parameter works for the entire retained population.

## 6. Checking the endpoint cap

Use [the Siegel–Walfisz theorem, for example Shao, Theorem 5.6](https://www.ms.uky.edu/~xsh228/MA761_FA18/riemann-zeta.pdf#page=34). All moduli $8p^2$ in the stated bands are bounded by a fixed power of $\log X$, since $\log X\asymp\sqrt{\log N\log\log N}$. Removing prime powers and applying partial summation gives an upper bound $O(X/(p^2\log X))$ per input residue class modulo $p^2$ for the primes under consideration. This is stable under our deletions, with $|B|\gg X/\log X$.

Except for inputs $x^2\equiv2a\bmod p$, the derivative $4x(x^2-2a)$ does not vanish modulo $p$ since the input primes exceed $p$. The exceptional inputs number $O(|B|/p)$ by the progression count. At most four remaining input classes modulo $p^2$ give any one output, by the degree over the field and uniqueness of nonsingular lifting. Thus outside an exceptional mass $O(1/p)$, every output class receives at most $C |B|/y^2$ elements for a fixed constant depending on the band endpoints. Capping the cells at $\lceil |B|/y^2\rceil$ keeps a positive fraction uniformly, proving (1) of the sampling note at $a=0$ (using its notation).

For a subpopulation of size $m=\lceil y^2\rceil$ sample without replacement. At each prime the expected number of distinct classes hit by regular inputs is $\gg m$. To see this, if a class has $n$ regular inputs, its hit probability is at least $1-\exp(-mn/|B|)\gg mn/|B|$, since $mn/|B|$ is bounded. The hit indicators of disjoint classes have nonpositive covariance, as conditioning on missing one increases the chance of hitting the other. The variance of the count is therefore $O(m)$. Chebyshev and a union bound over $O(y)$ primes give a choice attaining $\gg m$ classes simultaneously. This gives the claimed cap for the smaller sample.

## 7. What the example tests

For the subbands $p\equiv3,5\bmod8$ every sample from $B$ has **all** of $B$ among its common survivors, despite the uncompressed residue counts on these bands. This also holds with the extra private-prime structure required by the preceding note. Even the smaller sample has superpolylogarithmically many surviving candidates in the original population. With GRH the character tests in [the companion note](sidon-private-characters.md) hold on these examples as well: their proofs used the private factors and distinct squarefree vertices. The examples distinguish those conclusions from the full exclusion. Any contradiction must add information, for instance on the complementary primes where 2 is a square. None of these examples has been shown to satisfy the original unrestricted hypothesis.


## 8. Adding small primes and a polynomial-size variant

The same construction can avoid **all** primes up to $c_1\sqrt{\log N\log\log N}\log\log N$ with a smaller absolute $c_1>0$, keeping the superpolylogarithmic population and items 1–5. For each odd prime up to this cutoff, all retained residues are nonzero modulo $p^2$ since each double is squarefree. Choose one side of each antipodal pair independently. Each element survives with probability $2^{-\#\{\text{tested odd primes}\}}$. The prime number theorem and the size in §1 give a choice retaining at least $\exp(c_2\sqrt{\log N\log\log N})$ elements. The upper threshold in item 5 still uses the original $X$. This thinning need not preserve the cap in item 6.

If privacy on **every** pair is dropped, the same method gives polynomial size with the full small-prime condition through $c_3\log N\log\log N$. For example set $X=T^{1/40}$ and retain the same input primes. The average squarefree count in §2 and the large-prime estimate in §3 still work, since $X^{10}T^{-1/3}\log T=o(1)$. Sidon now follows directly: equality of two values of (1) with different $s=x^2+y^2$ implies $4a(s-s')=s^2-(s')^2-2(v^2-(v')^2)$, impossible by $a\ge T$ and $X^4=o(T)$. Equality with the same $s$ forces $v=v'$ and the same pair. The initial size is $N^{1/80-o(1)}$, so the same antipodal thinning retains $N^{c_4}$ elements for sufficiently small absolute $c_3,c_4>0$. These elements satisfy the true squarefree double condition and avoid **every** prime in the two nonsplitting residue classes, regardless of size, as well as every prime above $X^{2+\xi}$.

## 9. Diagnostics

[The finite regression](code/check_sidon_quartic.py) verifies the polynomial identities, nonsplitting restriction, diagonal check, congruence certificates for privacy, bad prime-power root bounds and geometric spacing for a selection of norm equations. Toy examples include actual violations at split primes. The large-factor ubiquity assertion is asymptotic and is not inferred from these tests.


[SidonQuartic.lean](SidonQuartic.lean) checks both polynomial rearrangements, the difference and norm identities, the nonsplitting obstruction for units in $\mathbb Z/p\mathbb Z$, and the two algebraic identities behind the privacy certificates. Local Lean 4.36.0 reports only propext, Classical.choice and Quot.sound among the dependencies. It does not formalize the counting argument or the full existence result. In an earlier local draft the translate-of-squares expression was misprinted: the correct expression is $(x^2-2a)^2-2a^2$. Both equivalent rearrangements are now checked.


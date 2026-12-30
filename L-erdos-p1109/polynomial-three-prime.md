# Uniform upper bounds inside polynomial images

2026-12-27. Local proof draft extending [Remark P7](sp-star-polyfamilies.md) via the [three-prime amplifier](upper-eight-eleven.md). The coefficient uniformity below includes a polynomial chosen after seeing the set. This is relevant to [the varying quartic parameter](sidon-quartic-obstruction.md). No classification of monodromy groups is needed.

## 1. Statement

Let $f\in\mathbb Z[X]$ have degree $d\ge1$ and let $A\subseteq f(\mathbb Z)\cap[1,N]$ have all sums including doubles squarefree. For each fixed $d$,
$$
 |A|\ll_d N^{8/(11d)}(\log(2N))^{36/11}.
 \tag{1}
$$
With the recursive slicing argument of [Cinna Davis, §§1–2](https://itsdavis.com/solved-conjectures/results/erdos-1109-squarefree-sumsets/slicing/), adapted below to a smaller local deficit, we have
$$
 \boxed{|A|\le N^{8/(11d)-c_d/\log\log N}}
 \tag{2}
$$
for sufficiently large $N$ and some $c_d>0$ depending only on the degree. In particular for the quartic family the leading exponent is $2/11$. The result concerns a **true** squarefree-sum subset of the image. The construction imposing only some of the prime conditions is not subject to (2).

There is also a growing-degree version of (1). For each fixed $\epsilon>0$, uniformly when $d\le(\log N)^{1-\epsilon}$, put $H=\lceil 2N^{1/d}+2\rceil$ and $D=2^{v_2(d)}$. Then
$$
 |A|\ll_\epsilon d^4 H^{8/11}(D\log H)^{36/11}.
 \tag{3}
$$
In this range (3) gives $|A|\le N^{(8/11+o(1))/d}$. No uniform $c_d$ is asserted in (2) as $d$ grows.

## 2. A uniformly good family of primes

Write $c$ for the leading coefficient of $f$. Let $p>2d$ be a prime, $p\nmid c$, and $p\equiv1\bmod 2D$. The equation $u^d=-1$ has a solution modulo $p$ since the multiplicative group is cyclic and $v_2(p-1)>v_2(d)$. Consider the projective closure of $f(x)+f(y)=0$ modulo $p$. At infinity the equation is $c(X^d+Y^d)=0$. The point $[u:1:0]$ is smooth since the derivative with respect to $X$ is nonzero. Thus exactly one geometric irreducible component passes through it, and that component is fixed by Frobenius. It is an absolutely irreducible projective plane curve over $\mathbb F_p$ of degree $e\le d$, and is not the line at infinity.

The singular plane curve version of the Weil bound, as stated by [Aubry and Perret, Coverings of Singular Curves over Finite Fields, p. 468](https://www.i2m.univ-amu.fr/perso/yves.aubry/ManuscriptaMathematica1995.pdf#page=2), uses the arithmetic genus $(e-1)(e-2)/2$. The component therefore has at least $p+1-(e-1)(e-2)\sqrt p$ rational points. Remove at most $d$ points at infinity and at most $2(d-1)d$ affine solutions with $f'(x)f'(y)=0$ (for each derivative root there are at most $d$ possibilities at the other coordinate). For $p\ge C d^4$ with an absolute sufficiently large $C$, there are at least $p/2$ surviving field points.

Each such point gives exactly $p$ solutions modulo $p^2$, because either coordinate lift determines the other uniquely. In the resulting directed graph on $\mathbb Z/p^2\mathbb Z$, every in- and out-degree is at most $d$ by nonsingular lifting. There are at least $p^2/2$ edges. If $J$ is any set of integer preimages of members of $A$, then $J\bmod p^2$ misses at least $p^2/(4d)$ vertices: every edge must have at least one endpoint outside the occupied set, and an omitted vertex costs at most $2d$ edges. This includes loops. Hence
$$
 |J\bmod p^2|\le(1-1/(4d))p^2 . \tag{4}
$$
The assertion is unchanged on translating the index interval. Only the leading coefficient needs to be a unit here. There is no coefficient-dependent list of further primes of bad reduction to exclude.

## 3. Uniform choice of index intervals and the main band

We may assume $|A|\ge d+1$. Choose one integer preimage per output. By interpolating at $d+1$ such distinct integers, $|c|\le(d+1)N$: the $d+1$ summands for the leading coefficient have denominator a nonzero product of integer differences, and numerator of absolute value at most $N$. Also every chosen integer lies within $N^{1/d}$ of the real part of some complex root of $f$, by the product formula for $f$ and $|c|\ge1$. Thus at most $d$ intervals, each of $H$ consecutive integers, cover the chosen preimages, regardless of the positions of those intervals.

In one interval let $S$ be the set of occupied indices translated to $[1,H]$. Let
$$
 Q=\left\lfloor (H/(D\log H))^{1/11}\right\rfloor .
$$
For $d\le(\log N)^{1-\epsilon}$, $\log H\gg(\log N)^\epsilon$. Thus $2D$ is bounded by a fixed power of $\log Q$, and the [Siegel–Walfisz theorem, e.g. Theorem 5.6 here](https://www.ms.uky.edu/~xsh228/MA761_FA18/riemann-zeta.pdf#page=34) gives $\gg_\epsilon Q/(D\log Q)$ primes $p\in(Q/2,Q]$ in the required class, since $\varphi(2D)=D$. The primes dividing $c$ cost $O(\log((d+1)N)/\log Q)$, negligible in comparison. Also $Q/2>C d^4$ eventually. Use the resulting $P\gg_\epsilon Q/(D\log Q)$ primes in (4).

For each such prime put $\lambda_p=|S\bmod p^2|/p^2$. If $S$ is nonempty, use the test $(1_{S\bmod p^2}-\lambda_p)/(1-\lambda_p)$, equal to one on $S$, with squared Fourier mass $\lambda_p/(1-\lambda_p)\le4d$. Normalize by $\sqrt{4d}$. In the [three-prime proof](upper-eight-eleven.md) these normalized tests have mass at most one, and their triple sum is $\binom P3/(4d)^{3/2}$ on $S$. This gives
$$
 |S|\ll d^3(H/P^3+Q^{12}/P^4)
 \ll_\epsilon d^3 H^{8/11}(D\log H)^{36/11}.
$$
Summing over the $d$ intervals proves (3) and hence (1). If $|A|\le d$, the asserted bounds are immediate for large $N$ in the respective ranges.

## 4. Energy saving at fixed degree

Here $d$ is fixed. For clarity write $m=|S|$, $\rho=E(S)/m^3$ for a nonempty interval population. At every large enough scale $H^{1/12}\le Q\le H^{1/10}$ the band count and (4) hold at $\gg_d Q/\log H$ primes. Apply [the energy alternative](three-prime-energy.md), (3), to the normalized tests of §3. Only the value on $S$ changes, by a constant depending on $d$. It gives
$$
 m\ll_d H/P^3\qquad\text{or}\qquad
 m\ll_d {\rho Q^{36}\over H^2P^6}.
$$
For $m\ge H^{7/10}\log^4 H$, use $Q=\lceil C_d(H/m)^{1/3}\log H\rceil$ with $C_d$ large. This is in the asserted range by (1)'s interval proof for the lower endpoint, and by the assumed lower bound on $m$ for the upper endpoint. The first alternative is impossible for this choice. Thus
$$
 m^{11}\ll_d \rho H^8\log^{36} H . \tag{5}
$$

To save in $\rho$, the only change needed in Davis's [finite gap and adaptive slicing](https://itsdavis.com/solved-conjectures/results/erdos-1109-squarefree-sumsets/slicing/) is the smaller support deficit $\delta=1/(4d)$ and the sparser prime supply. Here are details of the change. Choose $Y=C'_d\log H$. In $(Y,2Y]$ there are $\gg Y/(D\log Y)$ primes $1\bmod 2D$, and at most $O_d(\log H/\log Y)$ dividing $c$ since $\log N\ll_d\log H$. Take $C'_d$ sufficiently large. For every $U\subseteq S$ of size at least two, some remaining prime has no mod-$p$ class carrying more than $3/4$ of the probability: average the collision probability over the band, paying $1/|U|$ for the diagonal and at most $\log H/\log Y$ primes per nonzero difference. Make the resulting upper bound less than $(3/4)^2$. The same $U$ has support fraction at most $1-\delta$ modulo $p^2$.

Let $\mu$ be the resulting probability on $\mathbb Z/p^2\mathbb Z$. The sum of $(\mu(a)\mu(b)\mu(c)\mu(d'))^{3/4}$ over $a+b=c+d'$ is at most $1-\eta$ for $\eta=\delta^2/20000$. Indeed the AM–GM estimate in Davis §1 bounds the sum by the average Hellinger affinity of $\mu$ and its translates by $b-d'$ for independent samples $b,d'$. If the sum exceeds $1-\eta$, the average total variation distance is below $\sqrt{2\eta}=\delta/100$. Some translate of the symmetric set of shifts with distance at most $\delta/10$ carries mass greater than $9/10$. Call this shift set $T$. Every translate of that high-mass set by a member of $4T$ intersects it by the triangle inequality. Hence $4T\subseteq2T$, so $2T$ is a subgroup. A proper subgroup contradicts the mod-$p$ cap. If the subgroup is full, averaging over shifts gives distance at most $\delta/5$ to uniform, contradicting the support deficit.

Finally, induct on $|U|$, using the common exponent $\beta=\eta/(6\log(2Y))$. Hölder on the four exponential sums for compatible fibres bounds their contribution by the geometric mean of the four fibre energies. The fibres are strictly smaller. Interpolating the finite gap with the count $p^6$ of compatible residue quadruples gives the multiplier $(1-\eta)^{1-\beta/3}p^{2\beta}\le1$ as in Davis §2. Thus $E(U)\le |U|^{3-\beta}$ (the empty and singleton cases are immediate). Inserting this at $U=S$ in (5) gives $m\ll_d H^{8/(11+\beta)}(\log H)^{36/(11+\beta)}$, with the smaller size range covered trivially. Summing over the fixed number of intervals and absorbing logarithms proves (2).

## 5. Uniform energy saving for moderately growing degrees

The separate audit session pointed out the following linear dependence on the support deficit. In §4 take $\eta=\delta/20000$. If the finite inequality fails, the same Hellinger estimate now gives mean total variation less than $1/100$. Use the fixed threshold $1/10$ for $T$. A translate of $T$ has mass above $9/10$, and its translates by $4T$ differ in measure by at most $4/10$, so the subgroup argument is unchanged. The mod-$p$ cap forces $2T$ to be the full group. Every translate of $\mu$ then has total variation distance at most $1/5$ from $\mu$.

Write $A(h)$ for the Hellinger affinity at shift $h$ and $\lambda(h)=\sum_x\mu(x)\mu(x-h)$ for the difference law. Thus $A(h)\ge4/5$ for every $h$, whence $\lambda(h)\ge A(h)^2/p^2\ge16/(25p^2)$ by Cauchy–Schwarz. For $S_0=\operatorname{supp}\mu$,
$$
 1-A(h)\ge 1-\sqrt{1-\mu(S_0^c+h)}\ge\mu(S_0^c+h)/2.
$$
Averaging with $\lambda$ gives at least $8\delta/25$ for the mean affinity loss, contradicting the assumed failure. Hence the linear $\eta$ is valid.

Consequently, uniformly for $1\le d\le (\log N)^{1-\epsilon}$ at sufficiently large $N$,
$$
 \log|A|\ \le\ \frac{8\log N}{11d}-
   \frac{c\log N}{d^2\log\log N}+O_\epsilon(\log\log N) \tag{6}
$$
for nonempty $A$ and some absolute $c>0$. In particular the second term saves more than the positive logarithmic error whenever $d=o(\sqrt{\log N}/\log\log N)$.

Here are the changes of scale. If there are at most $d$ values the result is immediate, so the leading coefficient bound of §3 applies. For the slicing primes take a power of two $q\in[(\log N)^7,2(\log N)^7)$. In each residue class modulo $q$ lying over $1\bmod 2D$, use the least prime. All the classes are reduced, and [Linnik's theorem, for example Xylouris](https://arxiv.org/abs/0906.2749) gives an absolute $C$ such that these distinct primes are at most $Y=(\log N)^C$. Their number $q/(2D)\gg(\log N)^6$ allows us to discard all primes below the threshold of §2 and the divisors of the leading coefficient. There remain far more than $\log H$ choices. The collision argument of §4 applies since each nonzero difference contributes to at most $\log H/\log 2$ of them. Use the same recursive argument with the upper limit $Y$ and the new linear gap. This gives
$$
 \rho\le m^{-\beta},\qquad \beta\gg 1/(d\log\log N).
$$

For the main band we may assume $m\ge H^{7/10}(\log N)^{12}$, since otherwise the desired bound follows after summing the intervals, decreasing $c$ as necessary. Use
$$
 Q=\lceil C_\epsilon dD (H/m)^{1/3}\log H\rceil.
$$
Then $H^{1/12}\le Q\le H^{1/10}$ by (3) and the threshold on $m$. The prime count in §3 gives $P\gg_\epsilon Q/(D\log H)$. Retaining the normalization factors in §4 gives the alternatives
$$
 m\ll d^3H/P^3\qquad\text{or}\qquad
 m\ll d^6 \rho Q^{36}/(H^2 P^6).
$$
For sufficiently large $C_\epsilon$ the second is required, so $m^{11+\beta}\ll_\epsilon (dD\log H)^{36}H^8$. Taking logarithms and using $\log H=(\log N)/d+O(1)$ proves (6) after summing over at most $d$ intervals. The constants for the saving are absolute. The dependence of the main-band prime estimates on $\epsilon$ enters only the error and the sufficiently large threshold.


# A dense polynomial for the shifted-square laws

Local research draft, 2026-12-27. The dual is [width §7](orientation-width.md), and the negative results for restricted scores are in [asymmetric shifts](asymmetric-shifts.md). All results here are unreviewed. This paper distinguishes averaging over specific laws from bounding the maximum over orientations.

## 1. Statement

Write $L=\log N$, $l=\log L$, $k\ge3$ fixed, $y=L^k$. Use only the odd primes $P$ with $y/l^2<p\le y$, $m=|P|=L^{k+o(1)}$. The elementary lower bound from [width §1](orientation-width.md) suffices since the discarded interval contains at most $y/l^2$ primes. Let $W$ be the squarefree integers $1\le i\le N$ congruent to 1 modulo 4. For a nonzero residue $a$ modulo $p^2$, $u_p(a)$ is the sign indicating preference for $a$ over $-a$, so $u_p(-a)=-u_p(a)$. Let $s_{ip}=u_p(i)$ and let $E_i$ require agreement at every tested prime, including the ones discarded from our score.

Write
$$
b_p(a,C)=\tfrac12\big(\chi_p(a-C)-\chi_p(-a-C)\big)
$$
using the Legendre symbol, zero at a root. The following laws will be called shifted laws. Fix one $1\le C_*\le N$ and **arbitrary** $\lambda_p\in[-1,1]$. The vectors at different primes are independent, with
$$
\mathbb E u_p(a)=\lambda_p b_p(a,C_*)\qquad (p\in P). \tag{1}
$$
Within a prime the dependence may be arbitrary. We allow changes bounded by 2 to the means at $a\equiv\pm C_*\pmod p$, subject to being valid signs with antisymmetric means. This covers the rule favouring a unique nonzero square, the fair law, the calibrated laws and the prime masks. Mixtures over the parameters are allowed. There is no assumption on unused primes. In [width §9](orientation-width.md) the **unconditioned** tie coins are included, whereas fixing an outcome of the tie coins and then adding noise may fall outside this class.

**Theorem D.** There are explicit polynomials $Q_i$ with $Q_i\ge[E_i]$ at every orientation and degree at most
$$
(24/(k-1)+o(1))L/l
$$
such that for every shifted law
$$
\mathbb E\sum_{i\in W}Q_i(u)\le N^{4/k+o(1)}. \tag{2}
$$
For $k>8$ this is strictly below the square-root obstruction for all fixed-group polynomials, which holds in expectation under a common mixture of these laws. We give an explicit failure on other laws in §5. In particular (2) is **not** an estimate of the objective of the unrestricted dual. The degree constant is larger than the independent-hash transition constant.

## 2. A local projection retaining the identity of the prime

For each $r=1,\ldots,(p-1)/2$ use the average of all lifts
$$
U_{pr}=p^{-1}\sum_{a\bmod p^2,\ a\equiv r\bmod p}u_p(a).
$$
For each candidate $1\le C\le N$ let
$$
R_{pC}={4\over p}\sum_{r=1}^{(p-1)/2} b_p(r,C) U_{pr}.
$$
It is linear in ambient signs with $|R_{pC}|\le2$. We use the exact Gram identity
$$
{4\over p}\sum_{r=1}^{(p-1)/2} b_p(r,C)b_p(r,C')
 =[C=C'\bmod p]-\chi_p(-1)[C=-C'\bmod p]+{\chi_p(-1)-1\over p}. \tag{3}
$$
Indeed the product is even in $r$ and zero at zero. Sum over all $r$ and expand. The correlation of $\chi_p(r-C)$ and $\chi_p(r-C')$ sums to $p[C=C']-1$, by summing the character of their ratio off the pole for $C\ne C'$. Replacing $r$ by $-r$ in one slot gives the reflected correlation multiplied by $\chi_p(-1)$. The constants contribute $-2/p$ when $p\equiv3\bmod4$, and zero otherwise. The correction was identified by a finite regression at $p=3$. It fits the $O(1/p)$ error below. This argument includes shifts zero modulo $p$.

Define two linear statistics
$$
M_i={1\over m}\sum_p s_{ip},\qquad
Y_{iC}={1\over m}\sum_p b_p(i,C) R_{pC}.
$$
For a shifted law, (3) gives $\mathbb E R_{pC}$ as $\lambda_p$ times the right side with $C'=C_*$, up to $O(1/p)$ from changed means. If $C\ne C_*$ the support of the two indicators lies among prime divisors of $C^2-C_*^2$. If $C=C_*$ the second indicator requires $p\mid C_*$. The possible mean errors of $s_{ip}$ for $i\ne C_*$ need only be counted at $p\mid i^2-C_*^2$. Thus, uniformly,
$$
|\mathbb E Y_{iC}|\ll L/m+l^2/y\quad(C\ne C_*),\qquad
|\mathbb E (M_i-Y_{iC_*})|\ll L/m+l^2/y\quad(i\ne C_*). \tag{4}
$$
Keeping $b_p(i,C)$ **inside** this average allows arbitrary prime-dependent modulations. The product of two separate averages would fail to reproduce the mean when the modulations are correlated with $b_p(i,C)$.

## 3. Enforcing the full-agreement endpoint and summing over unknown shifts

Call $C$ usable for $i$ if $C\ne i$ and the set
$$
J_{iC}=\{p\in P:b_p(i,C)=0\}
$$
has at least $m/10$ elements. For such pairs put
$$
T_{iC}=|J_{iC}|^{-1}\sum_{p\in J_{iC}}s_{ip},\qquad
X_{iC}=Y_{iC}(1-T_{iC}).
$$
At a usable true shift $\mathbb E T_{iC_*}=0$, since neither character can vanish when they agree unless both vanish, in which case $i\equiv0\bmod p$ and the unique-square rule also ties. With the allowed modifications at roots, the bound is $O(L/m)$ by discarding divisors of $i^2-C_*^2$. On $E_i$ all $X_{iC}$ vanish, regardless of statistical assumptions. Always $|X_{iC}|\le4$.

Set
$$
A=\left\lceil{4L\over(k-1)l}\right\rceil,\quad
d=A+\left\lceil{2L\over(k-1)l}\right\rceil,\qquad
H(M,X)=\sum_{a=A}^d\binom da X^a(M-X)^{d-a}.
$$
Use the single score
$$
F_i=M_i^d-\sum_{C\ {\rm usable\ for}\ i} H(M_i,X_{iC}),\qquad Q_i=F_i^2. \tag{5}
$$
It has degree at most $4d$, is nonnegative, and equals 1 on $E_i$. The omitted lower tail of the binomial identity is essential. Subtraction of all terms with $a\ge1$ could accumulate $N$ errors of order $|X|$.

Put $\Delta=K\sqrt{L/m}=L^{-(k-1)/2+o(1)}$ for a large fixed constant $K$. With probability at least $1-N^{-10}$ all of $M,Y,T$ are within $\Delta$ of their means simultaneously. Indeed each is an average of at least $m/10$ independent variables of absolute value at most 2. For a centred such summand the exponential moment at $|s|\le1$ is at most $\exp(O(s^2))$ by Taylor expansion. Apply the exponential Markov bound with $s$ a sufficiently small fixed multiple of $\Delta$ and sum over at most $3N^2$ statistics. This proof works conditionally on the parameters in any mixture.

On this event (4) bounds $|X_{iC}|$ by $O(\Delta)$ at every wrong shift. For a usable true shift it bounds $|M_i-X_{iC_*}|$ by $O(\Delta)$ because $|Y|\le2$. Consequently
$$
\sum_{C\ne C_*,\ {\rm usable}} |H(M_i,X_{iC})|
 \le N\exp(O(d))\Delta^A\le N^{-1+o(1)}.
$$
For a usable true shift,
$$
|M_i^d-H(M_i,X_{iC_*})|
 \le\exp(O(d))\Delta^{d-A+1}\le N^{-1+o(1)}.
$$
For an unusable true shift simply use $|M_i|\le1$. On the failure event the deterministic bound $|F_i|\le 1+N9^d$ suffices. Thus the expected sum is at most
$$
(1+o(1))\,\#\{i\in W:C_*\text{ unusable for }i\}+N^{-1+o(1)}. \tag{6}
$$
The corresponding high-probability bound follows at the same time. To finish we bound the exceptional set by an arithmetic argument.


## 4. Counting exceptions by an amplified sieve and a binary quadratic equation

A signed squarefree integer here can include $1$ and $-1$. For any fixed $\delta>0$ the number of such $D$ with $1\le |D|\le N^2$ and
$$
\left|\sum_{p\in P}\chi_p(D)\right|\ge\delta m
$$
is at most $N^{4/k+o(1)}$.

To see this take $r=\lfloor 4L/(kl)\rfloor$. For $1\le n\le N^4$, let $a_n$ count ordered $r$-tuples in $P^r$ of product $n$, so $\sum a_n=m^r$ and $\sum a_n^2\le r!m^r$ by unique factorization. Let $\xi_D(n)$ be the Jacobi symbol $(D/n)$ for positive odd $n$, extended by zero on even $n$. Then
$$
\sum_n a_n\xi_D(n)=\left(\sum_{p\in P}\chi_p(D)\right)^r .
$$
By quadratic reciprocity and the supplements for $-1$ and $2$, $\xi_D$ is the product of a function modulo 8 and the factors $(n/p)$ for odd $p\mid D$. Every nonzero Fourier coefficient of this periodic function has reduced denominator of odd part exactly $\prod_{p\mid D,\,p>2}p$, by CRT and the zero means of the odd factors. The squared coefficient sum is at most 1 by Parseval. The reduced denominators are at most $8N^2$, with any one frequency occurring for at most four signed squarefree $D$.

For clarity, the needed additive sieve follows directly by duality. The distinct frequencies in $\mathbb R/\mathbb Z$ are spaced by at least $1/(64N^4)$. The Gram matrix of their exponential vectors on $1\le n\le N^4$ has diagonal $\le N^4$ and off-diagonal entries $O(1/\|\alpha-\beta\|)$ by geometric summation, with the norm denoting circular distance. Ordering neighbours to each side gives absolute row sums $O(N^4\log N)$, bounding the operator norm by symmetry. Thus the sum of squared Fourier sums of $(a_n)$ over these frequencies is at most $O(N^4\log N)\sum a_n^2$. Apply Cauchy–Schwarz to the Fourier expansion for each $D$ and use the overlap bound. The count is at most
$$
O(N^4\log N)\,r!m^r/(\delta m)^{2r}
\le N^{4-(4/k)(k-1)+o(1)} .
$$

For $i\ne C_*$ outside $J_{iC_*}$ the symbols at $i-C_*$ and $-i-C_*$ have opposite signs except at primes dividing $C_*^2-i^2$. The latter number has at most $O(L)$ prime divisors. Hence if $C_*$ is unusable, writing
$$
C_*^2-i^2=D x^2,\qquad x\ge1,\quad D\text{ signed squarefree},
$$
we have $\sum_{p\in P}\chi_p(D)\le(-4/5+o(1))m$. Removing the square only changes $O(L)$ summands. We may use $\delta=1/2$ above. The vertex $i=C_*$ costs at most one.

**Multiplicity.** For a fixed $D\ne0$, $i^2+D x^2=C_*^2$ with $1\le i,x\le N$ has $N^{o(1)}$ solutions uniformly. Divide out $g=\gcd(i,x)\mid C_*$, giving $u^2+Dv^2=h=(C_*/g)^2$ with coprime $u,v$. The number of possible $g$ is $N^{o(1)}$ by the elementary divisor bound. For each prime power $p^e\parallel h$, $v$ is a unit and $u/v$ is a root of $-D$ modulo $p^e$. If $p\mid D$, squarefreeness and $e\ge2$ preclude roots. Otherwise there are at most two roots for odd $p$, at most four at 2 by factoring the difference of two odd squares (one of the two factors has valuation exactly 1 when $e\ge3$). There are therefore $N^{o(1)}$ possible classes modulo $h$, including the trivial class for $h=1$.

Fix $(u,v)$ in one class. For each $(u',v')$ there put
$$
w=(uv'-vu')/h\in\mathbb Z,\qquad t=(uu'+Dvv')/h.
$$
The identity $t^2+D w^2=1$ implies $t\in\mathbb Z$ since it is rational with integral square. This map is injective by the two linear equations. If $D>0$ there are at most four possibilities. Otherwise set $B=-D>0$. For $B=1$ factor $t^2-w^2=1$. For $B>1$ the absolute values of $t+w\sqrt B$ and its inverse are polynomially bounded in $N$. The ratio of any two distinct such absolute values, larger divided by smaller, is $T+U\sqrt B$ with integral $T,U$ and norm 1. Its sum with its reciprocal is $2T>2$, hence $T\ge2$. The ratios are thus bounded away from 1, giving $O(\log N)$ values, with at most two choices of sign each. This proves the claimed multiplicity. Together with (6) it proves Theorem D. $\square$

The exceptional-set argument only needs that one signed character be strongly negative. For instance, under the explicit input $\sum_{p\in P}\chi_p(D)>-0.7m$ for all such $D$, the same scores have expected total at most $1+o(1)$. No such uniform input was used in (2).


### 4.1. Improvement to $2/k$ by the quadratic large sieve

The standard quadratic large sieve improves (2) to $N^{2/k+o(1)}$, strictly below the square-root obstruction for $k>4$. We use Heath-Brown's inequality in the primitive-character formulation stated and proved with explicit constants in [Z. Liu, Explicit quadratic large sieve inequality, (2) and §5.1](https://arxiv.org/pdf/2505.09637). For any $\epsilon>0$ the sum of $|\sum_{n\le H}a_n\chi(n)|^2$ over primitive quadratic characters of conductor at most $Q$ is
$$
\ll_\epsilon (QH)^\epsilon(Q+H)
   \sum_{\substack{n_1,n_2\le H\\ n_1n_2\ {\rm square}}}|a_{n_1}a_{n_2}|.
$$
Use $H=N^2$, $Q=4N^2$, $r=\lfloor 2L/(kl)\rfloor$. Each signed squarefree $D\ne1$ gives the primitive character of fundamental discriminant $D$ if $D\equiv1\bmod4$, and $4D$ otherwise. These are distinct and agree with $\xi_D$ on the odd arguments in this sum. The square-pair sum for the tuple coefficients counts $2r$-tuples in which every prime occurs an even number of times. Pair the positions and assign primes to pairs, giving at most $(2r-1)!!\,m^r$. This step matters because the coefficients include repeated prime factors. Divide by $(\delta m)^{2r}$ and let $\epsilon$ decrease to zero, obtaining the exponent $2-(2/k)(k-1)=2/k$. The multiplicity proof is unchanged.

## 5. A counterexample to the worst-case estimate and its repair

There is a law under which the score (5) has sum at least $N^{1/2-o(1)}$ with probability tending to one. Use the same independent prime experiment with shift $C_*=1/2$ interpreted modulo each odd prime and $\lambda_p=\chi_p(2)$, with no root changes. For every integer candidate $1\le C\le N$ the first estimate in (4) holds, since $4C^2-1\ne0$. Thus all subtraction terms combined at each $i$ are at most $N^{-1+o(1)}$ in absolute value, with probability tending to one.

For odd $1\le z\le\sqrt N$ put $i=(1+z^2)/2$. These numbers are $1\bmod4$, and $\gg\sqrt N$ are squarefree. Indeed each odd $p$ excludes at most two roots per period $p^2$ on the odd progression, by simple lifting. With $Z$ odd arguments the cost is at most $2Z\sum_{n\ge3}n^{-2}+O(\pi(\sqrt N))< (1-c)Z$ for some $c>0$ and all large $N$. The elementary prime estimate in [width §6](orientation-width.md) suffices. For these vertices
$$
\mathbb E s_{ip}=\tfrac12\left(1-[p\mid z]-\chi_p(-z^2-2)\right).
$$
Averaged over $z\bmod p$ this is $1/2+O(1/p)$ by the conic count. Over the actual odd progression the normalized average of these means over primes has variance $O(1/m+y^2/Z)=o(1)$ by pairwise CRT. Thus all but $o(Z)$ arguments have $\mathbb E M_i>0.4$, and simultaneous concentration gives $M_i>0.3$ at $\gg\sqrt N$ squarefree vertices. Their $|F_i|$ are at least $0.3^d-N^{-1+o(1)}=N^{-o(1)}$, proving the claim. This is a failure of the bound on scores, without any conclusion about the size of the set agreeing everywhere.

**Repair.** Include all positive reduced rationals $C=a/b$ with $1\le a\le B N$ and $1\le b\le B$ for any fixed $B\ge2$ (so that $1/2$ occurs). For large $N$ no denominator vanishes at a prime used. The number of candidates is still $O_B(N)$, and each pair of distinct candidates has nonzero difference of squares with numerator $O_B(N^2)$. The proof of (4) and all concentration estimates survive. The exception equation now reads
$$
(bi)^2+D x^2=a^2
$$
with $|D|\ll_B N^2$. The same sieve and multiplicity arguments apply. This repaired certificate gives the improved exponent $2/k$ simultaneously for mixtures from this larger dictionary, including the preceding counterexample. One can even take $B=L^{O(1)}$ by excluding primes dividing a denominator in the affected statistics, setting $b_p(\cdot,C)=0$ there and excluding those primes from $J_{iC}$. At most $O(\log L)$ primes are lost per fraction. In the definition of unusability also exclude $C=i$ as before. Use the trivial bound for the mean contribution from missing primes. No uniformity over unbounded-height fractions follows.


## 6. A cubic obstruction surviving every repair in §5

Adding arbitrary bounded-height rational shifts addresses the indexing error. Here is a different law that simultaneously has negligible projections on **all** quadratic shifts. For every fixed choice of $B$ or $B=L^{O(1)}$ in §5, the repaired score (5) has worst-case sum at least
$$ N^{1/3-o(1)}. \tag{7} $$
In particular its restricted estimate $N^{2/k+o(1)}$ cannot extend to the maximum when $k>6$.

For $p>3$ write $F(z)=z^3+z$ and $r_p(a)=\#\{z\bmod p:F(z)=a\}$. For a fixed integer $C$ choose independent prime vectors of orientations with means
$$
m_p(a;C)={r_p(a-C)-r_p(-a-C)\over3} .
$$
They are bounded by one and antisymmetric, so these laws exist. The mean is defined on residues modulo $p$ and applied to every lift. For every possible shift $D\bmod p$,
$$
\mathbb E R_{pD}
={2\over3p}\sum_{z\bmod p}
   \big(\chi_p(F(z)+C-D)-\chi_p(-F(z)-C-D)\big)
 \ll p^{-1/2}.
$$
The equality follows by expanding the sum over all residues and using oddness of the difference of the two characters. For simple roots use the [multiplicative Weil bound, Lemma 3.1](https://arxiv.org/pdf/1404.1677#page=12). When a cubic has a repeated root it is rational over the field (a unique repeated root) and removing a square leaves a linear polynomial, with at most one point of correction. The estimate is uniform in $C,D$. Thus all $\mathbb E Y_{iD}=O(l/\sqrt y)=o(\Delta)$, even for the repaired list with missing denominators treated as in §5. By concentration, all subtraction terms together at any vertex have absolute sum at most $N^{-1+o(1)}$ with probability tending to one.

To find many vertices with large $\mathbb E M_i$, independently vary $C$ over the integers in $[N/8,N/4]$ and $z$ over $1,\ldots,\lfloor N^{1/3}/2\rfloor$. The vertex $i=C+F(z)$ lies in $[1,N]$. At a single prime the desired mean (defined by the residue formula even before restricting to $W$) is
$$
m_p(C+F(z);C)={r_p(F(z))-r_p(-2C-F(z))\over3}.
$$
Over complete $(C,z)\bmod p$ its average is $1/3+O(1/p)$. The second term inside the numerator averages to 1. The first term counts collisions $F(z)=F(w)$ divided by $p$. There are $p$ diagonal points and $p+O(1)$ points on $z^2+zw+w^2+1=0$ by the discriminant sum $\sum_z\chi_p(-3z^2-4)=-\chi_p(-3)$. The overlap has at most two points.

By pairwise CRT the variance of the prime average over the actual box is $O(1/m+y^2/N^{1/3})=o(1)$. Indeed a uniform interval induces residue probabilities with total variation error $O(q/\text{length})$ for modulus $q$, and the two intervals are independent. Hence a $1-o(1)$ fraction of the box has mean above $1/4$. For each $z$ a positive fraction of $C$ give $i\in W$ by removing square divisors in one progression modulo 4 in an interval of length $\gg N$. There is therefore a fixed $C$ giving $\gg N^{1/3}$ distinct vertices in $W$ with $\mathbb E M_i>1/4$. Concentrate the prime vectors at this fixed shift. With probability tending to one each of these vertices has $M_i>1/5$ while all corrections are negligible. Squaring proves (7).

The same proof defeats any polynomial-size list of local quadratic shifts, even different shifts modulo every prime, provided the cutoff $A$ in (5) is increased so the small terms still sum to $o(N^{-1/2})$ and $d=O(L/l)$. It does not exclude adding genuinely cubic information. This obstruction, like the half-shift one, uses partial agreement only.


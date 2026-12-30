# A three-prime amplifier for squarefree sumsets

2026-12-27. Local proof draft for Erdős #1109. See [audit and independent AI read](audit-eight-eleven.md) and [energy extension](three-prime-energy.md). This argument uses elementary Fourier orthogonality and the usual lower bound for primes in a dyadic interval. It does not assume any estimate on four-fraction clusters or any other local manuscript. The logarithm is natural.

**Claim.** If $A\subseteq\{1,\ldots,N\}$ and all sums $a+a'$ with $a,a'\in A$, including $a=a'$, are squarefree, then
$$
 |A|\ll N^{8/11}(\log(2N))^{36/11}.
$$
In fact the proof only requires that for every prime $p\in(Q/2,Q]$ the number of residues occupied by $A$ modulo $p^2$ is at most $p^2/2$, with $Q=\lfloor (N/\log N)^{1/11}\rfloor$ and $N$ sufficiently large. This is a fixed power improvement relative to $11/15$ if the proof is correct, since $11/15-8/11=1/165$. It does not give a subpower upper bound.

## 1. Local functions

Write $e(t)=\exp(2\pi i t)$, $\|t\|$ for the distance to the nearest integer, $\mathcal P=\{p\text{ prime}:Q/2<p\le Q\}$ and $P=|\mathcal P|$. We may take $Q$ sufficiently large and $Q^{11}\le N$. We have $P\asymp Q/\log Q$ by the prime number theorem.

The occupied residues $R_p$ are disjoint from $-R_p$, since otherwise a forbidden pair occurs. Write $\lambda_p=|R_p|/p^2\le1/2$. For the occupancy-only version just assume this inequality. Define a periodic function
$$
 \phi_p(n)=\frac{1_{R_p}(n\bmod p^2)-\lambda_p}{1-\lambda_p}
          =\sum_{a=1}^{p^2-1} c_p(a)e(an/p^2).
$$
It is real, has mean zero, equals 1 on $A$, and has absolute value at most one everywhere. With the usual normalized Fourier coefficients,
$$
 c_p(-a)=\overline{c_p(a)},\qquad
 \sum_{a=1}^{p^2-1}|c_p(a)|^2=\frac{\lambda_p}{1-\lambda_p}\le1 .
 \tag{1}
$$
In particular $\sum_a|c_p(a)|^3\le1$.

Take the sum over unordered triples of distinct primes
$$
 G(n)=\sum_{p<q<r\text{ in }\mathcal P}\phi_p(n)\phi_q(n)\phi_r(n).
$$
On every $n\in A$ this is exactly $\binom P3$. The expansion is indexed by labelled triples $T=((p,a),(q,b),(r,c))$ with increasing prime bases and nonzero numerators, with frequency $\theta_T=a/p^2+b/q^2+c/r^2\bmod1$ and coefficient $z_T=c_p(a)c_q(b)c_r(c)$.

## 2. A positive majorant

The continuous periodic function $K(t)=(1-2N\|t\|)_+$ has an absolutely convergent Fourier series with nonnegative coefficients
$$
 \widehat K(n)=\frac1{2N}
       \left(\frac{\sin(\pi n/(2N))}{\pi n/(2N)}\right)^2 .
$$
At $n=0$ take the limiting value. This follows by convolving the indicator of the circle interval $[-1/(4N),1/(4N)]$ with itself and multiplying by $2N$. For $1\le n\le N$ the coefficients are at least $2/(\pi^2 N)$. Therefore
$$
 \frac{2|A|}{\pi^2 N}\binom P3^2
 \le \sum_{n\in\mathbb Z}\widehat K(n)|G(n)|^2
 =\sum_{T,U}z_T\overline{z_U}K(\theta_T-\theta_U)
 \le\sum_{\|\theta_T-\theta_U\|\le1/(2N)} |z_Tz_U|. \tag{2}
$$
All frequency sums are finite. The triangular kernel includes comparisons across the endpoint of the unit interval.

## 3. What an off-diagonal term requires

Each local numerator is nonzero modulo its prime square. The reduced denominator of the sum has exactly the three given prime divisors, even if a numerator is divisible by its prime. To see this, multiply by $(pqr)^2$ and reduce at each prime square. The corresponding numerator is multiplied by a unit and the other terms vanish. Also, for a given triple of primes the frequency determines all three numerators by the same calculation. Thus equality of frequencies means $T=U$, and (1) gives a total diagonal contribution at most $\binom P3$.

If $T,U$ share a prime, the denominator of their difference divides a product of at most five prime squares and is at most $Q^{10}$. A nonzero difference modulo one then has distance at least $Q^{-10}>1/(2N)$. If any numerator in either triple is divisible by its prime, the two reduced denominators have product at most $Q^{11}$ (bound the shortened local denominator by $Q$ and each of the five others by $Q^2$). Again a nonzero difference has distance at least $Q^{-11}>1/(2N)$.

Thus every off-diagonal contribution has six distinct primes and all numerators are units. Write them in order as $p_1,\ldots,p_6$ and use the residues $a_i$ of the first triple and the **negatives** of the residues of the second, represented in $[1,p_i^2-1]$. This preserves absolute coefficients by (1). Put $L=\prod_{i=1}^6 p_i^2$ and
$$
 \Delta=L\left(\sum_{i=1}^6 a_i/p_i^2
       -\operatorname{nint}\left(\sum_{i=1}^6 a_i/p_i^2\right)\right).
$$
It is a nonzero integer satisfying
$$
 0<|\Delta|\le Q^{12}/(2N),\qquad
 \Delta\equiv a_i\prod_{j\ne i} p_j^2\bmod p_i^2
                 \quad(1\le i\le6). \tag{3}
$$

## 4. Two labels and the integer determine boundedly many completions

Fix two distinct **positions** $i,j$ and their full labels $(p_i,a_i),(p_j,a_j)$, and fix $\Delta$. The product $m$ of the four remaining primes satisfies
$$
 m^2\equiv\Delta(a_i p_j^2)^{-1}\pmod{p_i^2},\qquad
 m^2\equiv\Delta(a_j p_i^2)^{-1}\pmod{p_j^2}.
$$
If a solution exists, these right sides are units, because all six primes are distinct. A unit has at most two square roots modulo an odd prime square. Indeed for any roots $b,c$ the prime cannot divide both $b-c$ and $b+c$, and the square divides their product. CRT therefore puts $m$ in at most four residue classes modulo $p_i^2p_j^2>Q^4/16$. Since $1\le m\le Q^4$, there are at most $4\cdot17$ integer choices. For each, unique factorization gives at most $4!$ ways to fill the four ordered prime positions. At each of these primes (3) then determines its numerator uniquely, since the multiplier is a unit.

This bound is uniform over the chosen pair of positions, including a pair on opposite sides of the comparison. There are at most $Q^{12}/N$ possible nonzero signed integers $\Delta$. The full number of completions of any fixed two labels to off-diagonal terms is thus $O(Q^{12}/N)$.

## 5. Paying for the labels

For a contributing six-tuple write $w_i=|c_{p_i}(a_i)|$. By the arithmetic-geometric mean inequality applied to the fifteen pairs,
$$
 \prod_{i=1}^6 w_i\le \frac1{15}\sum_{i<j} w_i^3 w_j^3 . \tag{4}
$$
Each index occurs five times, with exponent three each time, so the geometric mean is exactly the left side. Equivalently one can use just the three disjoint pairs $(1,2),(3,4),(5,6)$.

For each summand of (4), fix the two indicated labels and use §4 to count the remaining four. Summing the two paid weights costs at most $(\sum_p\sum_a |c_p(a)|^3)^2\le P^2$. No factor counting the unweighted numerators is left. The off-diagonal part of (2) is therefore $O(P^2 Q^{12}/N)$. Since $\binom P3\asymp P^3$ for large $Q$, we obtain
$$
 |A|\ll N/P^3+Q^{12}/P^4
       \ll \frac{N(\log Q)^3}{Q^3}+Q^8(\log Q)^4.
$$
With $Q=\lfloor (N/\log N)^{1/11}\rfloor$ both terms are $O(N^{8/11}(\log N)^{36/11})$. The finitely many smaller $N$ are covered by increasing the constant. $\square$

## 6. Scope and provenance

The proof started from the marked products in [the simultaneous-splitting investigation](spectrum-many-primes.md). None of the auxiliary estimates in that note are needed for the argument above. In particular it uses neither the elliptic-curve estimate nor a global additive-energy bound. The only required arithmetic inputs in §§1–5 beyond elementary manipulations are the prime count, unique factorization and CRT. The proof makes no claim of priority. It is an upper bound for genuine sets with the stated residue occupancy, and does not settle the polylogarithmic question.

